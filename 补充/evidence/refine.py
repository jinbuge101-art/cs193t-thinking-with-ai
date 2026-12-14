"""Repeat the three gray checks and the two L01 crops (original-pixel coordinates)."""
from ocr_pipeline import SLIDES, recognize

GRAY = ('L06__image33', 'L08__image6', 'L09__image14')
CROPS = {'input': (16, 269, 180, 402), 'outputs': (1290, 80, 1430, 590)}

if __name__ == '__main__':
    for name in GRAY:
        recognize(SLIDES / 'media' / (name + '.png'), 'gray', (11, 6, 4), 3600)
    for variant, box in CROPS.items():
        edge = max(box[2] - box[0], box[3] - box[1])
        recognize(SLIDES / 'media' / 'L01__image34.png', variant, (11,),
                  edge * (2 if variant == 'outputs' else 1), box)
