"""Build the evidence manifest and verify the existing, manually annotated report."""
import hashlib
import json
import posixpath
import re
import subprocess
from collections import defaultdict
from pathlib import PurePosixPath
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from ocr_pipeline import HERE, RAW, SLIDES, TESS, sources
from refine import CROPS, GRAY

REPORT = HERE.parent / 'PPT图像信息.md'
DRAWING = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'


def map_deck(deck):
    """Follow only actual image embeds and their slide → layout → master chains."""
    refs = defaultdict(list)
    with ZipFile(deck) as archive:
        cache = {}

        def read_part(part):
            if part not in cache:
                path = PurePosixPath(part)
                rels = ET.fromstring(archive.read(str(path.parent / '_rels' / (path.name + '.rels'))))
                targets = {r.get('Id'): (r.get('Type').split('/')[-1], posixpath.normpath(
                    posixpath.join(str(path.parent), r.get('Target'))).lstrip('/'))
                    for r in rels if r.get('TargetMode') != 'External'}
                tree = ET.fromstring(archive.read(part))
                embeds = {b.get(REL + 'embed') for b in tree.iter(DRAWING + 'blip')}
                cache[part] = targets, sorted(embeds - {None})
            return cache[part]

        for slide in sorted(archive.namelist()):
            match = re.fullmatch(r'ppt/slides/slide(\d+)\.xml', slide)
            if not match:
                continue
            page = int(match[1])
            chain = [slide]
            for parent in ('slideLayout', 'slideMaster', None):
                rels, embeds = read_part(chain[-1])
                for rid in embeds:
                    kind, target = rels[rid]
                    if kind != 'image':
                        continue
                    filename = deck.stem + '__' + posixpath.basename(target)
                    refs[filename].append(dict(slide=page, chain=chain.copy(), rid=rid, target=target))
                next_part = next((target for kind, target in rels.values() if kind == parent), None)
                if not next_part:
                    break
                chain.append(next_part)
        for name, entries in refs.items():
            if not (SLIDES / 'media' / name).is_file():
                continue
            if archive.read(entries[0]['target']) != (SLIDES / 'media' / name).read_bytes():
                raise ValueError(f'Source differs from embedded image: {name}')
    return refs


def report_pages(md):
    pages = {}
    for ppt, nums, name in re.findall(r'(L\d+\.pptx) / slide ([\d, ]+) / (L\d+__image\d+\.\w+)', md):
        pages[name] = (ppt, list(map(int, nums.split(','))))
    for name, ppt, nums in re.findall(r'^\| (L\d+__image\d+\.\w+) \| (L\d+\.pptx) \| ([\d, ]+)', md, re.M):
        pages[name] = (ppt, list(map(int, nums.split(','))))
    return pages



def read_run(stem, excerpts):
    txt = RAW / (stem + '.txt')
    tsv = txt.with_suffix('.tsv')
    log = txt.with_suffix('.stderr')
    rows = tsv.read_text('utf-8').splitlines()
    if not rows or not rows[0].endswith('\tconf\ttext') or not log.is_file():
        raise ValueError(stem)
    scores = [float(row.split('\t', 11)[10]) for row in rows if row.startswith('5\t')]
    text = txt.read_text('utf-8')
    variant, mode = stem.split('__', 2)[2].rsplit('psm', 1)
    variant = variant.rstrip('_') or 'rgb'
    run = dict(variant=variant, psm=int(mode), text=text, word_count=len(scores),
               confidence=round(sum(scores)/len(scores), 4) if scores else None,
               txt='raw/'+txt.name, tsv='raw/'+tsv.name, stderr='raw/'+log.name)
    if variant in CROPS:
        run['crop_xyxy'] = CROPS[variant]
    if txt.name in excerpts:
        run['matches_report'] = text.strip() == excerpts[txt.name].strip()
        if not run['matches_report']:
            run['original_excerpt'] = excerpts[txt.name]
    return run


def main():
    md = REPORT.read_text('utf-8')
    pages = report_pages(md)
    excerpts = dict(re.findall(r'raw/([^/\n]+?\.txt)\)\n\n```text\n(.*?)\n```', md, re.S))
    records = []
    for deck in sorted(SLIDES.glob('L??.pptx')):
        refs = map_deck(deck)
        for src in sources():
            if not src.name.startswith(deck.stem + '__'):
                continue
            entries = sorted(refs[src.name], key=lambda r: r['slide'])
            slides = sorted({r['slide'] for r in entries})
            ppt, reported = pages[src.name]
            if not slides or ppt != deck.name or (slides != reported and
                    (slides != [1] or any(len(r['chain']) == 1 for r in entries))):
                raise ValueError(f'Mapping mismatch: {src.name}, {slides}, {reported}')
            modes = ['psm11', 'psm6']
            if src.stem in GRAY:
                modes.extend(['gray_psm11', 'gray_psm6', 'gray_psm4'])
            if src.stem == 'L01__image34':
                modes.extend(['input_psm11', 'outputs_psm11'])
            records.append(dict(filename=src.name, ppt=ppt, slides=slides, report_slides=reported,
                                sha256=hashlib.sha256(src.read_bytes()).hexdigest(), references=entries,
                                ocr=[read_run(src.stem+'__'+m, excerpts) for m in modes]))
    runs = [r for item in records for r in item['ocr']]
    links = re.findall(r'\]\(([^)\n]+)\)', md)
    if len(records) != 167 or len(runs) != 345 or len(excerpts) != 73 or len(links) != 381:
        raise ValueError('Unexpected report or OCR counts')
    if {'evidence/'+r['txt'] for r in runs} != {l for l in links if l.endswith('.txt')}:
        raise ValueError('OCR links do not match the manifest')
    result = dict(engine=subprocess.check_output([TESS, '--version']).decode().splitlines()[0],
                  language='eng', confidence='Mean TSV word confidence (0–100), null when no words',
                  slides_note='slides follows active slide/layout/master embeds. report_slides preserves the original table.',
                  images=records)
    manifest = HERE / 'manifest.json'
    manifest.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    json.loads(manifest.read_text('utf-8'))
    broken = [l for l in links if not (REPORT.parent / l).exists()]
    print(f'Links={len(links)}, broken={len(broken)}, images={len(records)}, OCR runs={len(runs)}')
    print('Different excerpts:', [r['txt'] for r in runs if r.get('matches_report') is False])
    if broken or '../out3/' in md:
        raise ValueError(broken)


if __name__ == '__main__':
    main()
