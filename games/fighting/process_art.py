import glob, os, sys
from PIL import Image
from rembg import remove, new_session

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter')
RAW = os.path.join(BASE, 'art-raw')
ART = os.path.join(BASE, 'art')
os.makedirs(ART, exist_ok=True)

def find(stem):
    g = sorted(glob.glob(os.path.join(RAW, f'media-generation-{stem}-0-*.webp')))
    return g[0] if g else None

IDS = ['ipo', 'erv', 'monkey', 'shockbot', 'nonna', 'buff', 'bull', 'tank']
session = new_session('u2net')

def cutout(src_path, out_path, target_h=480):
    im = Image.open(src_path).convert('RGBA')
    out = remove(im, session=session)
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    # resize to target height
    w, h = out.size
    nw = max(1, round(w * target_h / h))
    out = out.resize((nw, target_h), Image.LANCZOS)
    out.save(out_path, optimize=True)
    return out.size, os.path.getsize(out_path)

total = 0
for fid in IDS:
    for suffix, tag in [('', ''), ('-atk', '-atk')]:
        src = find('gen-' + fid + suffix)
        if not src:
            print('MISSING', fid, suffix); continue
        outp = os.path.join(ART, f'{fid}{tag}.png')
        size, b = cutout(src, outp)
        total += b
        print(f'{fid}{tag}: {size} {b//1024}KB')

# stages: center-crop to 16:9, resize 1280x720, JPEG
for fid in IDS:
    src = find('gen-stage-' + fid)
    if not src:
        print('MISSING STAGE', fid); continue
    im = Image.open(src).convert('RGB')
    w, h = im.size
    target = 16 / 9
    if w / h > target:
        nw = int(h * target); x0 = (w - nw) // 2; box = (x0, 0, x0 + nw, h)
    else:
        nh = int(w / target); y0 = (h - nh) // 2; box = (0, y0, w, y0 + nh)
    im = im.crop(box).resize((1280, 720), Image.LANCZOS)
    outp = os.path.join(ART, f'stage-{fid}.jpg')
    im.save(outp, quality=80, optimize=True)
    b = os.path.getsize(outp); total += b
    print(f'stage-{fid}: {im.size} {b//1024}KB')

print(f'TOTAL art bytes: {total} ({total/1048576:.2f} MB), base64 ~{total*4/3/1048576:.2f} MB')
