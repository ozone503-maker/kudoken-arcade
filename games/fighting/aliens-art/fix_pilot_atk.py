import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter/aliens-art')
session = new_session('u2net')

def bg_color(im):
    w, h = im.size
    patches = []
    for box in [(0,0,24,24),(w-24,0,w,24),(0,h-24,24,h),(w-24,h-24,w,h)]:
        patches.append(np.asarray(im.crop(box).convert('RGB'), dtype=np.float32).reshape(-1,3))
    return np.median(np.concatenate(patches), axis=0)

def union_cutout(name, target_h=480):
    src = Image.open(os.path.join(BASE, f'{name}.png')).convert('RGBA')
    rem = remove(src, session=session)
    a_rem = np.asarray(rem.split()[3], dtype=np.float32) / 255.0
    rgb = np.asarray(src.convert('RGB'), dtype=np.float32)
    bg = bg_color(src)
    dist = np.sqrt(((rgb - bg) ** 2).sum(axis=2))
    a_key = np.clip((dist - 26.0) / 55.0, 0.0, 1.0)
    a = np.maximum(a_rem, a_key)
    out = src.copy()
    out.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    w, h = out.size
    nw = max(1, round(w * target_h / h))
    out = out.resize((nw, target_h), Image.LANCZOS)
    out.save(os.path.join(BASE, f'{name}-cutout.png'), optimize=True)
    print(name, 'union-cut:', out.size, os.path.getsize(os.path.join(BASE, f'{name}-cutout.png')) // 1024, 'KB')

union_cutout('pilot-atk')

# rebuild QC strip
NAMES = ['pilot-hero', 'pilot-atk', 'mantis-hero', 'mantis-atk']
LABELS = {'pilot-hero': 'PILOT HERO', 'pilot-atk': 'PILOT ATK',
          'mantis-hero': 'MANTIS HERO', 'mantis-atk': 'MANTIS ATK'}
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
print('cutout-check rebuilt:', strip.size)
