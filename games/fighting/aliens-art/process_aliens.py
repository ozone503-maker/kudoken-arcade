import os
from PIL import Image, ImageDraw, ImageFont
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter/aliens-art')
NAMES = ['pilot-hero', 'pilot-atk', 'mantis-hero', 'mantis-atk']
LABELS = {'pilot-hero': 'PILOT HERO', 'pilot-atk': 'PILOT ATK',
          'mantis-hero': 'MANTIS HERO', 'mantis-atk': 'MANTIS ATK'}

session = new_session('u2net')

def cutout(src_path, out_path, target_h=480):
    im = Image.open(src_path).convert('RGBA')
    out = remove(im, session=session)
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    w, h = out.size
    nw = max(1, round(w * target_h / h))
    out = out.resize((nw, target_h), Image.LANCZOS)
    out.save(out_path, optimize=True)
    return out.size, os.path.getsize(out_path)

for n in NAMES:
    src = os.path.join(BASE, f'{n}.png')
    outp = os.path.join(BASE, f'{n}-cutout.png')
    size, b = cutout(src, outp)
    print(f'{n}-cutout: {size} {b//1024}KB')

# QC strip: all 4 cutouts on mid-grey (edge check), labeled
CELL_H = 500
LABEL_H = 40
cells = []
for n in NAMES:
    im = Image.open(os.path.join(BASE, f'{n}-cutout.png')).convert('RGBA')
    scale = CELL_H / im.height
    im = im.resize((max(1, round(im.width * scale)), CELL_H), Image.LANCZOS)
    cells.append((n, im))
W = sum(im.width for _, im in cells) + 20 * (len(cells) + 1)
strip = Image.new('RGB', (W, CELL_H + LABEL_H + 20), (96, 96, 104))
d = ImageDraw.Draw(strip)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
except Exception:
    font = ImageFont.load_default()
x = 20
for n, im in cells:
    strip.paste(im, (x, 10), im)
    label = LABELS[n]
    tw = d.textlength(label, font=font)
    d.text((x + (im.width - tw) / 2, CELL_H + 16), label, fill=(240, 240, 240), font=font)
    x += im.width + 20
strip.save(os.path.join(BASE, 'cutout-check.jpg'), quality=88, optimize=True)
print('cutout-check:', strip.size)
