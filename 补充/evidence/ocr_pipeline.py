"""Run English Tesseract on the 167 source images. Requires Python 3.10+ and Pillow."""
import os
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
SLIDES = HERE.parents[1] / '_src' / 'slides'
RAW = HERE / 'raw'
TESS = os.getenv('TESSERACT') or shutil.which('tesseract') or 'D:/Program Files/Tesseract-OCR/tesseract.exe'


def sources():
    return sorted(p for p in (SLIDES / 'media').iterdir()
                  if re.fullmatch(r'L\d{2}__image\d+\.(png|jpg|gif)', p.name))


def recognize(source, variant='', modes=(11, 6), edge=3000, crop=None):
    RAW.mkdir(exist_ok=True)
    with Image.open(source) as original:
        im = original.convert('RGB')  # First frame only for GIFs.
        if not variant and 'A' in original.getbands():
            im = Image.new('RGB', original.size, 'white')
            im.paste(original, mask=original.getchannel('A'))
    if crop:
        im = im.crop(crop)
    if variant == 'gray':
        im = ImageOps.autocontrast(im.convert('L'))
    scale = edge / max(im.size)
    big = im.resize(tuple(round(d * scale) for d in im.size), Image.Resampling.LANCZOS)
    with tempfile.TemporaryDirectory() as tmp:
        big.save(Path(tmp) / 'page.png', compress_level=1)
        for psm in modes:
            stem = f'{source.stem}__{variant + "_" if variant else ""}psm{psm}'
            run = subprocess.run([TESS, 'page.png', 'result', '-l', 'eng', '--psm', str(psm), 'txt', 'tsv'],
                                 cwd=tmp, env={**os.environ, 'OMP_THREAD_LIMIT': '1'},
                                 capture_output=True, check=True)
            for ext in ('.txt', '.tsv'):
                shutil.move(Path(tmp) / ('result' + ext), RAW / (stem + ext))
            (RAW / (stem + '.stderr')).write_bytes(run.stderr)


if __name__ == '__main__':
    files = sources()
    with ThreadPoolExecutor(max_workers=min(10, os.cpu_count() or 1)) as pool:
        for n, _ in enumerate(pool.map(recognize, files), 1):
            if n % 10 == 0 or n == len(files):
                print(f'OCR {n}/{len(files)}', flush=True)
