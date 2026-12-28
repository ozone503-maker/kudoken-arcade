import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

F = os.path.expanduser('~/workspace/your_files/brobots-fighter')
CUT = F + '/poster/work/cutouts'
W, H = 1200, 1800

# ---------- BACKDROP ----------
stage = Image.open(F + '/stages-art/stage-roosterisland-dusk-3.jpg').convert('RGB')
# central sky + ghost Mauna Kea band (keeps bean-tree pods framing the top corners)
sky = stage.crop((90, 10, 1190, 470)).resize((W, 840), Image.LANCZOS)
canvas = Image.new('RGB', (W, H), (16, 12, 14))
canvas.paste(sky, (0, 0))
# warm dark ground gradient below the sky panel
grad = np.zeros((H, W, 3), dtype=np.float32)
top = np.array([38, 30, 34], dtype=np.float32)     # hazy dusk brown-violet at seam
bot = np.array([10, 8, 10], dtype=np.float32)      # near-black warm at bottom
for y in range(700, H):
    t = (y - 700) / (H - 700)
    grad[y, :, :] = top * (1 - t) + bot * t
grad_img = Image.fromarray(np.clip(grad, 0, 255).astype(np.uint8))
mask = Image.new('L', (W, H), 0)
md = ImageDraw.Draw(mask)
md.rectangle([0, 700, W, H], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(90))
canvas = Image.composite(grad_img, canvas, mask)
# arena floor: wide soft warm-lit ellipse of dirt
floor = Image.new('RGBA', (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(floor)
fd.ellipse([-140, 1330, W + 140, 1780], fill=(120, 78, 44, 120))
floor = floor.filter(ImageFilter.GaussianBlur(60))
canvas = Image.alpha_composite(canvas.convert('RGBA'), floor)
# boss glow behind center-back
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([180, 180, 1020, 1080], fill=(255, 150, 70, 52))
glow = glow.filter(ImageFilter.GaussianBlur(120))
canvas = Image.alpha_composite(canvas, glow)

# ---------- HELPERS ----------
def shadow(canvas, cx, base, fig_w, strength=115, h=36):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    rw = fig_w * 0.44
    sd.ellipse([cx - rw, base - h // 2, cx + rw, base + h // 2], fill=(0, 0, 0, strength))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    return Image.alpha_composite(canvas, sh)

def place(canvas, name, cx, base, h, shadow_strength=115, shadow_h=36):
    im = Image.open(os.path.join(CUT, name + '.png')).convert('RGBA')
    w = round(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    canvas = shadow(canvas, cx, base, w, shadow_strength, shadow_h)
    canvas.alpha_composite(im, (round(cx - w / 2), base - h))
    return canvas

# ---------- SILHOUETTE (the 20th chair) ----------
def make_silhouette():
    S = Image.new('RGBA', (520, 940), (0, 0, 0, 0))
    d = ImageDraw.Draw(S)
    # cloak body: bell shape via polygon with curved sides sampled from beziers
    def bez(p0, p1, p2, p3, n=24):
        pts = []
        for i in range(n + 1):
            t = i / n
            x = (1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t*t*p2[0] + t**3*p3[0]
            y = (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t*t*p2[1] + t**3*p3[1]
            pts.append((x, y))
        return pts
    left = bez((215, 210), (150, 420), (120, 700), (105, 930))
    right = bez((305, 210), (370, 420), (400, 700), (415, 930))
    body = left + [(415, 930), (105, 930)] + right[::-1]
    d.polygon(body, fill=(8, 8, 13, 255))
    # shoulders/hood mass
    d.ellipse([168, 60, 352, 300], fill=(8, 8, 13, 255))
    d.polygon([(168, 190), (352, 190), (330, 330), (190, 330)], fill=(8, 8, 13, 255))
    # face void — pure dark
    d.ellipse([205, 118, 315, 262], fill=(2, 2, 3, 255))
    S = S.filter(ImageFilter.GaussianBlur(2))
    # warm rim: shifted orange copy behind, right side
    rim = Image.new('RGBA', S.size, (0, 0, 0, 0))
    orange = Image.new('RGBA', S.size, (255, 138, 54, 255))
    rim.paste(orange, (0, 0), S.split()[3])
    out = Image.new('RGBA', S.size, (0, 0, 0, 0))
    out.alpha_composite(rim, (7, 0))
    out.alpha_composite(S, (0, 0))
    # fade the bottom into the floor
    a = np.array(out).astype(np.float32)
    hh = a.shape[0]
    g = np.ones(hh, dtype=np.float32)
    g[int(hh*0.86):] = np.linspace(1, 0.25, hh - int(hh*0.86))
    a[:, :, 3] *= g[:, None]
    return Image.fromarray(a.astype(np.uint8), 'RGBA')

# ---------- COMPOSE (back to front) ----------
# back row
canvas = place(canvas, 'nonna', 215, 1170, 700)
canvas = place(canvas, 'buff', 975, 1170, 690)
canvas = place(canvas, 'tank', 600, 1215, 890, shadow_strength=130, shadow_h=52)
# silhouette at the far left edge, behind the middle row
sil = make_silhouette()
sh = 720
sw = round(sil.width * sh / sil.height)
sil_r = sil.resize((sw, sh), Image.LANCZOS)
canvas = shadow(canvas, 70, 1470, sw, 90, 40)
canvas.alpha_composite(sil_r, (70 - sw // 2, 1470 - sh))
# middle row: robots + aliens
canvas = place(canvas, 'mantis', 295, 1460, 800)
canvas = place(canvas, 'shockbot', 420, 1450, 700)
canvas = place(canvas, 'pilot', 615, 1440, 630)
canvas = place(canvas, 'monkey', 820, 1450, 650)
canvas = place(canvas, 'erv', 1015, 1460, 545)
# front row: humans + Ipo, Ozone front-center
canvas = place(canvas, 'gavin', 85, 1700, 500)
canvas = place(canvas, 'vidu', 195, 1705, 430)
canvas = place(canvas, 'jeff', 300, 1700, 500)
canvas = place(canvas, 'ryan', 405, 1705, 520)
canvas = place(canvas, 'ipo', 505, 1710, 540)
canvas = place(canvas, 'ozone', 612, 1715, 585, shadow_strength=130, shadow_h=40)
canvas = place(canvas, 'rich', 720, 1705, 520)
canvas = place(canvas, 'jay', 822, 1700, 490)
canvas = place(canvas, 'dia', 922, 1705, 430)
canvas = place(canvas, 'waze', 1022, 1700, 510)
canvas = place(canvas, 'gabe', 1128, 1710, 415)

# ---------- UNIFYING DUSK GRADE ----------
canvas = canvas.convert('RGB')
canvas = ImageEnhance.Color(canvas).enhance(1.07)
canvas = ImageEnhance.Contrast(canvas).enhance(1.04)
warm = Image.new('RGB', (W, H), (255, 146, 60))
canvas = Image.blend(canvas, Image.blend(canvas, warm, 0.16), 0.35)
# vignette
vig = Image.new('L', (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-260, -200, W + 260, H + 240], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(180))
black = Image.new('RGB', (W, H), (4, 3, 5))
canvas = Image.composite(canvas, Image.blend(black, canvas, 0.45), vig)

# ---------- TITLE (code-rendered, PIL) ----------
BLACK = '/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf'
d = ImageDraw.Draw(canvas, 'RGBA')
def centered(text, font_path, size, y, fill, stroke_w=0, stroke_fill=(26, 12, 6, 255), spacing=0):
    font = ImageFont.truetype(font_path, size)
    if spacing == 0:
        tw = d.textlength(text, font=font)
        d.text(((W - tw) / 2, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill)
        return tw
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = (W - total) / 2
    for ch, cw in zip(text, widths):
        d.text((x, y), ch, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill)
        x += cw + spacing
    return total

# glow pass behind BROBOTS
glow_t = Image.new('RGBA', (W, H), (0, 0, 0, 0))
gt = ImageDraw.Draw(glow_t)
f_main = ImageFont.truetype(BLACK, 218)
tw = gt.textlength('BROBOTS', font=f_main)
gt.text(((W - tw) / 2, 42), 'BROBOTS', font=f_main, fill=(255, 110, 30, 200))
glow_t = glow_t.filter(ImageFilter.GaussianBlur(22))
canvas = Image.alpha_composite(canvas.convert('RGBA'), glow_t)
d = ImageDraw.Draw(canvas, 'RGBA')
centered('BROBOTS', BLACK, 218, 42, (255, 241, 214, 255), stroke_w=5)
centered('vs HUMANS vs ALIENS', BLACK, 96, 268, (255, 158, 64, 255), stroke_w=4)
# subtitle band
band = Image.new('RGBA', (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(band)
bd.rectangle([0, 1732, W, 1800], fill=(8, 5, 6, 165))
band = band.filter(ImageFilter.GaussianBlur(6))
canvas = Image.alpha_composite(canvas, band)
d = ImageDraw.Draw(canvas, 'RGBA')
centered('THE BATTLE FOR BIG ISLAND', BLACK, 47, 1744, (255, 241, 214, 255), spacing=7)

out = F + '/poster/poster-v1.png'
canvas.convert('RGB').save(out, optimize=True)
print('saved', out, os.path.getsize(out) // 1024, 'KB')
proof = canvas.convert('RGB').resize((500, 750), Image.LANCZOS)
pp = F + '/poster/poster-v1-proof.jpg'
proof.save(pp, quality=86)
print('proof', pp)
