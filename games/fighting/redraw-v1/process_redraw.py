import glob, os, shutil
from PIL import Image, ImageDraw, ImageFont
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter/redraw-v1')
RAW = os.path.join(BASE, 'raw')
NAMES = ['shockbot', 'tank', 'ipo', 'erv', 'nonna', 'monkey', 'buff']
LABELS = {'shockbot': 'SHOCKBOT', 'tank': 'TANK', 'ipo': 'IPO', 'erv': 'ERV',
          'nonna': 'NONNA', 'monkey': 'MONKEY JOCKEY', 'buff': 'BUFF BRO BOT'}

def find(stem):
    g = sorted(glob.glob(os.path.join(RAW, f'media-generation-{stem}-0-*.webp')))
    return g[0] if g else None

# 1. clean-named copies of the raws
for n in NAMES:
    for kind in ['hero', 'atk']:
        src = find(f'{n}-{kind}')
        assert src, f'missing {n}-{kind}'
        shutil.copy(src, os.path.join(BASE, f'{n}-{kind}.webp'))
        print('copied', n, kind)

# 2. transparent cutouts, pipeline convention: u2net, bbox crop, 480px tall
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
    for kind in ['hero', 'atk']:
        src = os.path.join(BASE, f'{n}-{kind}.webp')
        outp = os.path.join(BASE, f'{n}-{kind}-cutout.png')
        size, b = cutout(src, outp)
        print(f'{n}-{kind}-cutout: {size} {b//1024}KB')

# 3. contact sheet: the 7 hero CUTOUTS on dark charcoal, labeled
CELL_H = 500
LABEL_H = 46
BG = (24, 24, 28)
cells = []
for n in NAMES:
    im = Image.open(os.path.join(BASE, f'{n}-hero-cutout.png')).convert('RGBA')
    scale = CELL_H / im.height
    im = im.resize((max(1, round(im.width * scale)), CELL_H), Image.LANCZOS)
    cells.append((n, im))
W = sum(im.width for _, im in cells) + 20 * (len(cells) + 1)
sheet = Image.new('RGB', (W, CELL_H + LABEL_H + 20), BG)
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
except Exception:
    font = ImageFont.load_default()
x = 20
for n, im in cells:
    sheet.paste(im, (x, 10), im)
    label = LABELS[n]
    tw = d.textlength(label, font=font)
    d.text((x + (im.width - tw) / 2, CELL_H + 18), label, fill=(240, 240, 240), font=font)
    x += im.width + 20
sheet.save(os.path.join(BASE, 'contact-sheet.jpg'), quality=88, optimize=True)
print('contact-sheet:', sheet.size, os.path.getsize(os.path.join(BASE, 'contact-sheet.jpg')) // 1024, 'KB')

# 4. QC strip of attack cutouts (checker-free dark strip, for edge check)
cells = []
for n in NAMES:
    im = Image.open(os.path.join(BASE, f'{n}-atk-cutout.png')).convert('RGBA')
    scale = CELL_H / im.height
    im = im.resize((max(1, round(im.width * scale)), CELL_H), Image.LANCZOS)
    cells.append((n, im))
W = sum(im.width for _, im in cells) + 20 * (len(cells) + 1)
strip = Image.new('RGB', (W, CELL_H + 20), (60, 60, 66))
x = 20
for n, im in cells:
    strip.paste(im, (x, 10), im)
    x += im.width + 20
strip.save(os.path.join(BASE, 'cutout-check-atk.jpg'), quality=88, optimize=True)
print('atk check strip:', strip.size)
