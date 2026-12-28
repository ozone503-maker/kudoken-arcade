import os
import numpy as np
from PIL import Image
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter/redraw-v1')
session = new_session('u2net')

def bg_color(im):
    w, h = im.size
    patches = []
    for box in [(0,0,24,24),(w-24,0,w,24),(0,h-24,24,h),(w-24,h-24,w,h)]:
        patches.append(np.asarray(im.crop(box).convert('RGB'), dtype=np.float32).reshape(-1,3))
    return np.median(np.concatenate(patches), axis=0)

def union_cutout(name, target_h=480):
    src = Image.open(os.path.join(BASE, f'{name}-atk.webp')).convert('RGBA')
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
    out.save(os.path.join(BASE, f'{name}-atk-cutout.png'), optimize=True)
    print(name, 'atk union-cut:', out.size)

for n in ['shockbot', 'tank', 'erv', 'nonna']:
    union_cutout(n)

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
