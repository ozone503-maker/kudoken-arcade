import os
from PIL import Image
from rembg import remove, new_session

F = os.path.expanduser('~/workspace/your_files/brobots-fighter')
OUT = os.path.join(F, 'poster', 'work', 'cutouts')
os.makedirs(OUT, exist_ok=True)

SRC = {
    # robots (redraw-v1 hero webp sources)
    'tank':     F + '/redraw-v1/tank-hero.webp',
    'nonna':    F + '/redraw-v1/nonna-hero.webp',
    'buff':     F + '/redraw-v1/buff-hero.webp',
    'shockbot': F + '/redraw-v1/shockbot-hero.webp',
    'erv':      F + '/redraw-v1/erv-hero.webp',
    'monkey':   F + '/redraw-v1/monkey-hero.webp',
    # ipo — romper version from redraw-v3
    'ipo':      F + '/redraw-v3/ipo-hero.png',
    # aliens
    'pilot':    F + '/aliens-art/pilot-hero.png',
    'mantis':   F + '/aliens-art/mantis-hero.png',
    # humans
    'ozone':  F + '/humans-art/ozone-hero.png',
    'ryan':   F + '/humans-art/ryan-hero.png',
    'rich':   F + '/humans-art/rich-hero.png',
    'gavin':  F + '/humans-art/gavin-hero.png',
    'jay':    F + '/humans-art/jay-hero.png',
    'jeff':   F + '/humans-art/jeff-hero.png',
    'waze':   F + '/humans-art/4waze-hero.png',
    'dia':    F + '/humans-art/dia-hero.png',
    'vidu':   F + '/humans-art/vidu-hero.png',
    'gabe':   F + '/humans-art/gabe-hero.png',
}
assert len(SRC) == 19, len(SRC)

session = new_session('u2net')
MAXH = 1500
for name, src in SRC.items():
    outp = os.path.join(OUT, name + '.png')
    if os.path.exists(outp):
        print('skip', name); continue
    im = Image.open(src).convert('RGBA')
    out = remove(im, session=session)
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    if out.height > MAXH:
        nw = round(out.width * MAXH / out.height)
        out = out.resize((nw, MAXH), Image.LANCZOS)
    out.save(outp, optimize=True)
    print(name, out.size, os.path.getsize(outp)//1024, 'KB')
print('DONE')
