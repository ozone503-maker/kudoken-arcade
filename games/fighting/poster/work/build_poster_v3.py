import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

F = os.path.expanduser('~/workspace/your_files/brobots-fighter')
CUT = F + '/poster/work/cutouts'
W, H = 1200, 1800

# ---------- BACKDROP: Rooster Island dusk yard (the keeper) ----------
stage = Image.open(F + '/stages-art/stage-roosterisland-dusk-3.jpg').convert('RGB')
s = H / stage.height                                    # 2.5 -> 3200x1800
stage_r = stage.resize((round(stage.width * s), H), Image.LANCZOS)
canvas = stage_r.crop((950, 0, 950 + W, H)).convert('RGBA')   # source x 380-860: mauna window + dirt
# light top scrim so the title lockup pops off the bright sky
scrim = Image.new('RGBA', (W, H), (0, 0, 0, 0))
sa = np.zeros((H, W, 4), dtype=np.uint8)
for y in range(0, 430):
    sa[y, :, :] = (10, 6, 8, int(72 * (1 - y / 430)))
scrim = Image.fromarray(sa, 'RGBA').filter(ImageFilter.GaussianBlur(30))
canvas = Image.alpha_composite(canvas, scrim)
# warm glow seat behind the duel center
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([140, 520, 1060, 1500], fill=(255, 140, 50, 30))
glow = glow.filter(ImageFilter.GaussianBlur(110))
canvas = Image.alpha_composite(canvas, glow)

# ---------- HELPERS ----------
def load_trim(path):
    im = Image.open(path).convert('RGBA')
    a = im.getchannel('A')
    bb = a.point(lambda v: 255 if v > 20 else 0).getbbox()
    im = im.crop(bb)
    r, g, b, al = im.split()
    al = al.point(lambda v: 0 if v < 12 else v)
    return Image.merge('RGBA', (r, g, b, al))

def prep(im, sat=1.15, con=1.03):
    rgb = im.convert('RGB')
    rgb = ImageEnhance.Color(rgb).enhance(sat)
    rgb = ImageEnhance.Contrast(rgb).enhance(con)
    rgb.putalpha(im.getchannel('A'))
    return rgb

def shadow(canvas, cx, base, fig_w, strength=120, h=34):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    rw = fig_w * 0.46
    sd.ellipse([cx - rw, base - h // 2, cx + rw, base + h // 2], fill=(0, 0, 0, strength))
    sh = sh.filter(ImageFilter.GaussianBlur(13))
    return Image.alpha_composite(canvas, sh)

def place(canvas, im, cx, base, h, shadow_strength=120, shadow_h=34):
    w = round(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    canvas = shadow(canvas, cx, base, w, shadow_strength, shadow_h)
    canvas.alpha_composite(im, (round(cx - w / 2), base - h))
    return canvas, w

def ImageChops_sub(x, y):
    return Image.fromarray(np.clip(np.array(x).astype(int) - np.array(y).astype(int), 0, 255).astype(np.uint8))

def silhouette(im):
    """Near-black figure with an orange dusk rim, from the fighter's own cutout."""
    a = im.getchannel('A')
    dil = a.filter(ImageFilter.MaxFilter(15))
    rim_a = ImageChops_sub(dil, a)
    body = Image.new('RGBA', im.size, (26, 16, 20, 255))
    body.putalpha(a)
    rim = Image.new('RGBA', im.size, (255, 138, 46, 255))
    rim.putalpha(rim_a)
    glow = Image.new('RGBA', im.size, (255, 110, 30, 255))
    glow.putalpha(rim_a.point(lambda v: int(v * 0.55)))
    glow = glow.filter(ImageFilter.GaussianBlur(7))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.alpha_composite(glow)
    out.alpha_composite(rim)
    out.alpha_composite(body)
    return out.filter(ImageFilter.GaussianBlur(0.7))

CUTD = lambda n: os.path.join(CUT, n + '.png')

# ---------- CROWD: 11 silhouettes ringing the yard ----------
crowd = [  # name, cx, base, h
    ('shockbot', 75, 1360, 480), ('dia', 250, 1380, 440),          # left rocks
    ('gavin', 170, 1460, 500), ('nonna', 320, 1470, 540),          # back arc
    ('ryan', 455, 1455, 480), ('rich', 625, 1470, 520),
    ('buff', 720, 1480, 560), ('jay', 830, 1465, 470), ('jeff', 935, 1475, 480),
    ('vidu', 960, 1345, 500), ('gabe', 1030, 1360, 440),           # right rocks
]
for name, cx, base, h in crowd:
    sil = silhouette(load_trim(CUTD(name)))
    canvas, _ = place(canvas, sil, cx, base, h, shadow_strength=80, shadow_h=26)

# steam haze drifting over the crowd's lower half
haze = Image.new('RGBA', (W, H), (0, 0, 0, 0))
hz = np.zeros((H, W, 4), dtype=np.uint8)
for y in range(1120, 1600):
    t = (y - 1120) / (1600 - 1120)
    alpha = int(48 * np.sin(np.pi * min(max(t, 0), 1)) ** 1.5)
    hz[y, :, :] = (255, 178, 118, alpha)
haze = Image.fromarray(hz, 'RGBA').filter(ImageFilter.GaussianBlur(46))
canvas = Image.alpha_composite(canvas, haze)

# ---------- PRINCIPALS (back to front) ----------
mantis = prep(load_trim(CUTD('mantis')))
canvas, _ = place(canvas, mantis, 1000, 1520, 960, 105, 30)

tank = prep(load_trim(CUTD('tank')))
canvas, _ = place(canvas, tank, 745, 1540, 920, 135, 46)

waze = prep(load_trim(CUTD('waze')))
canvas, _ = place(canvas, waze, 420, 1660, 860, 125, 38)

pilot = prep(load_trim(CUTD('pilot')))
canvas, _ = place(canvas, pilot, 975, 1560, 730, 110, 30)

ozone = prep(load_trim(CUTD('ozone')))
canvas, _ = place(canvas, ozone, 125, 1720, 620, 120, 34)

ipo = prep(load_trim(F + '/redraw-v4/ipo-hero-cutout.png'), sat=1.1, con=1.02)
canvas, _ = place(canvas, ipo, 285, 1715, 545, 120, 32)

monkey = prep(load_trim(CUTD('monkey')))
canvas, _ = place(canvas, monkey, 905, 1710, 500, 115, 30)

erv = prep(load_trim(CUTD('erv')))
canvas, _ = place(canvas, erv, 1015, 1720, 520, 120, 32)

# ---------- UNIFYING GRADE (bright law) ----------
canvas = canvas.convert('RGB')
canvas = ImageEnhance.Color(canvas).enhance(1.16)
canvas = ImageEnhance.Contrast(canvas).enhance(1.05)
warm = Image.new('RGB', (W, H), (255, 146, 60))
canvas = Image.blend(canvas, Image.blend(canvas, warm, 0.14), 0.30)
vig = Image.new('L', (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-240, -180, W + 240, H + 220], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(170))
black = Image.new('RGB', (W, H), (5, 4, 6))
base_img = Image.composite(canvas, Image.blend(black, canvas, 0.5), vig)

# ---------- TITLE: one tight arcade stack, top band only ----------
BLACKF = '/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf'
img = base_img.convert('RGBA')

def text_mask(text, font, stroke_w=0):
    m = Image.new('L', (W, 400), 0)
    md = ImageDraw.Draw(m)
    tw = md.textlength(text, font=font)
    md.text(((W - tw) / 2, 0), text, font=font, fill=255, stroke_width=stroke_w)
    return m, tw

def stroked_underlay(text, font, y, stroke_w, rgb):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    tw = ld.textlength(text, font=font)
    ld.text(((W - tw) / 2, y), text, font=font, fill=rgb + (255,),
            stroke_width=stroke_w, stroke_fill=(24, 10, 5, 255))
    return layer

# BROBOTS: orange glow pass
f_main = ImageFont.truetype(BLACKF, 190)
glow_t = Image.new('RGBA', (W, H), (0, 0, 0, 0))
gt = ImageDraw.Draw(glow_t)
tw = gt.textlength('BROBOTS', font=f_main)
gt.text(((W - tw) / 2, 28), 'BROBOTS', font=f_main, fill=(255, 110, 30, 210))
glow_t = glow_t.filter(ImageFilter.GaussianBlur(20))
img = Image.alpha_composite(img, glow_t)
# BROBOTS: dark stroke underlay
img = Image.alpha_composite(img, stroked_underlay('BROBOTS', f_main, 28, 7, (24, 10, 5)))
# BROBOTS: chrome gradient fill through mask
mask, _ = text_mask('BROBOTS', f_main)
grad = np.zeros((400, W, 4), dtype=np.uint8)
top = np.array([246, 250, 255], dtype=np.float32)
mid = np.array([178, 196, 214], dtype=np.float32)
bot = np.array([255, 176, 92], dtype=np.float32)
for y in range(400):
    t = y / 190
    if t < 0.55:
        c = top * (1 - t / 0.55) + mid * (t / 0.55)
    else:
        c = mid * (1 - (t - 0.55) / 0.45) + bot * ((t - 0.55) / 0.45)
    grad[y, :, :3] = c
    grad[y, :, 3] = 255
grad_img = Image.fromarray(grad, 'RGBA')
grad_img.putalpha(mask)
img.alpha_composite(grad_img, (0, 28))

d = ImageDraw.Draw(img, 'RGBA')
def centered(text, size, y, fill, stroke_w=0, spacing=0):
    font = ImageFont.truetype(BLACKF, size)
    if spacing == 0:
        tw2 = d.textlength(text, font=font)
        d.text(((W - tw2) / 2, y), text, font=font, fill=fill,
               stroke_width=stroke_w, stroke_fill=(26, 12, 6, 255))
        return
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = (W - total) / 2
    for ch, cw in zip(text, widths):
        d.text((x, y), ch, font=font, fill=fill, stroke_width=stroke_w,
               stroke_fill=(26, 12, 6, 255))
        x += cw + spacing

centered('vs HUMANS vs ALIENS', 84, 228, (255, 158, 64, 255), stroke_w=5)
centered('THE BATTLE FOR BIG ISLAND', 38, 326, (255, 241, 214, 255), stroke_w=3, spacing=6)

out = F + '/poster/poster-v3.png'
img.convert('RGB').save(out, optimize=True)
print('saved', out, os.path.getsize(out) // 1024, 'KB')
proof = img.convert('RGB').resize((500, 750), Image.LANCZOS)
pp = F + '/poster/poster-v3-proof.jpg'
proof.save(pp, quality=86)
print('proof', pp)
badge_old = F + '/poster/poster-v3-badge.png'
if os.path.exists(badge_old):
    os.remove(badge_old)
    print('removed superseded badge variant')
