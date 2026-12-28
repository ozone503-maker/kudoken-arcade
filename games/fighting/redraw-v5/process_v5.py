import glob, os, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter/redraw-v5')
RAW = os.path.join(BASE, 'raw')

PIECES = ['tank-hero', 'tank-atk', 'shockbot-hero', 'shockbot-atk',
          'erv-hero', 'erv-atk', 'ryan-hero', 'ryan-atk', 'jeff-hero']
LABELS = {'tank-hero': 'TANK HERO', 'tank-atk': 'TANK ATK',
          'shockbot-hero': 'SHOCKBOT HERO', 'shockbot-atk': 'SHOCKBOT ATK',
          'erv-hero': 'ERV HERO', 'erv-atk': 'ERV ATK',
          'ryan-hero': 'RYAN HERO', 'ryan-atk': 'RYAN ATK',
          'jeff-hero': 'JEFF HERO'}

# 1. clean-named copies of the raws (full art on charcoal)
for name in PIECES:
    g = sorted(glob.glob(os.path.join(RAW, f'media-generation-{name}-0-*.png')))
    assert g, f'missing raw {name}'
    shutil.copy(g[0], os.path.join(BASE, f'{name}.png'))
    print('copied', name)

session = new_session('u2net')

def finish(out, out_path, target_h=480):
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    w, h = out.size
    nw = max(1, round(w * target_h / h))
    out = out.resize((nw, target_h), Image.LANCZOS)
    out.save(out_path, optimize=True)
    return out.size, os.path.getsize(out_path)

def plain_cutout(name):
    src = Image.open(os.path.join(BASE, f'{name}.png')).convert('RGBA')
    out = remove(src, session=session)
    size, b = finish(out, os.path.join(BASE, f'{name}-cutout.png'))
    print(f'{name}-cutout (rembg): {size} {b//1024}KB')

def bg_color(im):
    w, h = im.size
    patches = []
    for box in [(0, 0, 24, 24), (w - 24, 0, w, 24), (0, h - 24, 24, h), (w - 24, h - 24, w, h)]:
        patches.append(np.asarray(im.crop(box).convert('RGB'), dtype=np.float32).reshape(-1, 3))
    return np.median(np.concatenate(patches), axis=0)

def union_cutout(name):
    # rembg union background-color-distance key: keeps detached FX
    # (Tank's debris/burst, Ryan's thin fishing rod + line, ShockBot's burst)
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
    size, b = finish(out, os.path.join(BASE, f'{name}-cutout.png'))
    print(f'{name}-cutout (union): {size} {b//1024}KB')

for name in PIECES:
    if name.endswith('-atk'):
        union_cutout(name)
    else:
        plain_cutout(name)

# 2. contact sheet: all cutouts on dark charcoal, labeled, two rows
CELL_H = 420
LABEL_H = 40
BG = (24, 24, 28)
rows = [PIECES[:5], PIECES[5:]]
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
except Exception:
    font = ImageFont.load_default()

def render_row(names):
    cells = []
    for n in names:
        im = Image.open(os.path.join(BASE, f'{n}-cutout.png')).convert('RGBA')
        s = CELL_H / im.height
        cells.append((n, im.resize((max(1, round(im.width * s)), CELL_H), Image.LANCZOS)))
    W = sum(im.width for _, im in cells) + 20 * (len(cells) + 1)
    row = Image.new('RGB', (W, CELL_H + LABEL_H + 16), BG)
    d = ImageDraw.Draw(row)
    x = 20
    for n, im in cells:
        row.paste(im, (x, 8), im)
        tw = d.textlength(LABELS[n], font=font)
        d.text((x + (im.width - tw) / 2, CELL_H + 14), LABELS[n], fill=(240, 240, 240), font=font)
        x += im.width + 20
    return row

r1, r2 = render_row(rows[0]), render_row(rows[1])
W = max(r1.width, r2.width)
sheet = Image.new('RGB', (W, r1.height + r2.height + 10), BG)
sheet.paste(r1, (0, 0))
sheet.paste(r2, (0, r1.height + 10))
sheet.save(os.path.join(BASE, 'contact-sheet.jpg'), quality=88, optimize=True)
print('contact-sheet:', sheet.size, os.path.getsize(os.path.join(BASE, 'contact-sheet.jpg')) // 1024, 'KB')
