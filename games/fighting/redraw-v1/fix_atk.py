import os
from PIL import Image, ImageDraw, ImageFont
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter/redraw-v1')
session = new_session('u2net')

def cutout_matted(src_path, out_path, target_h=480):
    im = Image.open(src_path).convert('RGBA')
    out = remove(im, session=session, alpha_matting=True,
                 alpha_matting_foreground_threshold=240,
                 alpha_matting_background_threshold=30,
                 alpha_matting_erode_size=12)
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    w, h = out.size
    nw = max(1, round(w * target_h / h))
    out = out.resize((nw, target_h), Image.LANCZOS)
    out.save(out_path, optimize=True)
    return out.size

for n in ['shockbot', 'tank', 'erv', 'nonna']:
    size = cutout_matted(os.path.join(BASE, f'{n}-atk.webp'),
                         os.path.join(BASE, f'{n}-atk-cutout.png'))
    print(n, 'atk re-cut (matted):', size)

# rebuild atk check strip
NAMES = ['shockbot', 'tank', 'ipo', 'erv', 'nonna', 'monkey', 'buff']
CELL_H = 500
cells = []
for n in NAMES:
    im = Image.open(os.path.join(BASE, f'{n}-atk-cutout.png')).convert('RGBA')
    s = CELL_H / im.height
    cells.append(im.resize((max(1, round(im.width * s)), CELL_H), Image.LANCZOS))
W = sum(c.width for c in cells) + 20 * (len(cells) + 1)
strip = Image.new('RGB', (W, CELL_H + 20), (60, 60, 66))
x = 20
for im in cells:
    strip.paste(im, (x, 10), im); x += im.width + 20
strip.save(os.path.join(BASE, 'cutout-check-atk.jpg'), quality=88, optimize=True)
print('strip rebuilt', strip.size)
