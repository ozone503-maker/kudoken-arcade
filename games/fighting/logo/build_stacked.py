from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from scipy import ndimage

FONT = '/home/hatch/workspace/tools/fonts/Anton-Regular.ttf'
SS = 2
rng = np.random.default_rng(7)
font = ImageFont.truetype(FONT, 300*SS)
font_vs = ImageFont.truetype(FONT, 160*SS)

def gradient_arr(w, h, stops):
    ys = np.linspace(0, 1, h); keys = sorted(stops)
    col = np.zeros((h, 4), dtype=np.float32)
    for j, y in enumerate(ys):
        c = stops[keys[-1]]
        for i in range(len(keys)-1):
            if keys[i] <= y <= keys[i+1]:
                t = (y - keys[i]) / (keys[i+1] - keys[i])
                c = tuple(a + (b-a)*t for a, b in zip(stops[keys[i]], stops[keys[i+1]])); break
        col[j] = (*c, 255)
    return np.tile(col[:, None, :], (1, w, 1))

def treat(base, mask_img, kind):
    m = np.asarray(mask_img).astype(np.float32) / 255.0
    h, w = m.shape
    rgb = base[:, :, :3].copy()
    mm = m[:, :, None]
    if kind == 'chrome':
        rows = np.convolve(rng.normal(0, 5, h).astype(np.float32), np.ones(9)/9, mode='same')
        rgb += rows[:, None, None] * np.ones((1, w, 1))
        xs = np.linspace(0, 1, w)[None, :, None]
        bands = np.exp(-((xs - 0.3) ** 2) / 0.004) * 14 + np.exp(-((xs - 0.72) ** 2) / 0.002) * 10
        rgb += bands * mm
    else:
        rgb += ndimage.gaussian_filter(rng.normal(0, 3.2, (h, w, 1)).astype(np.float32), sigma=(2, 2, 0))
    mb = np.asarray(mask_img.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)
    emb = (np.roll(mb, 4, axis=0) - np.roll(mb, -4, axis=0)) / 255.0
    rgb += (emb * 46)[:, :, None] * mm
    yy = np.linspace(0, 1, h)[:, None]
    rgb *= (1 - 0.10 * np.clip((yy - 0.72) / 0.28, 0, 1)[:, :, None] * mm)
    gloss = np.clip(1 - (yy - 0.02) / 0.52, 0, 1) ** 1.6 * 0.52
    xx = np.linspace(0, 1, w)[None, :]
    streak = np.exp(-(((xx * 0.7 + yy * 0.45) - 0.32) ** 2) / 0.006) * 0.16
    rgb = rgb + (255 - rgb) * ((gloss + streak)[:, :, None] * mm)
    out = np.dstack([np.clip(rgb, 0, 255), base[:, :, 3]]).astype(np.uint8)
    img = Image.fromarray(out, 'RGBA'); img.putalpha(mask_img)
    return img

def word_layer(text, fnt, stops, stroke, kind):
    shx, shy = -9*SS, 15*SS
    d = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    bbox = d.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    w = bbox[2]-bbox[0] + abs(shx) + 16*SS; h = bbox[3]-bbox[1] + shy + 16*SS
    ox, oy = -bbox[0] + 8*SS + abs(shx), -bbox[1] + 8*SS
    layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    dr.text((ox+shx, oy+shy), text, font=fnt, fill=(0,0,0,255), stroke_width=stroke, stroke_fill=(0,0,0,255))
    dr.text((ox, oy), text, font=fnt, fill=(0,0,0,255), stroke_width=stroke, stroke_fill=(0,0,0,255))
    gh = bbox[3]-bbox[1]
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).text((ox, oy), text, font=fnt, fill=255)
    g = gradient_arr(w, gh + 16*SS, stops)
    base = np.zeros((h, w, 4), dtype=np.float32)
    base[8*SS:8*SS + g.shape[0]] = g[:h - 8*SS]
    layer.alpha_composite(treat(base, mask, kind))
    return layer.resize((int(layer.width * 1.12), layer.height), Image.LANCZOS)

chrome = {0.0:(246,251,254), 0.16:(216,234,244), 0.42:(148,182,202), 0.68:(90,124,148), 1.0:(36,58,74)}
orange = {0.0:(255,236,130), 0.45:(255,202,10), 0.78:(249,136,0), 1.0:(216,86,0)}
green  = {0.0:(212,250,92), 0.42:(112,210,42), 0.78:(32,150,28), 1.0:(10,94,16)}
white  = {0.0:(255,255,255), 1.0:(222,226,230)}

def hstack(parts, gap=2*SS):
    H = max(p.height for p in parts)
    W = sum(p.width for p in parts) + gap*(len(parts)-1)
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x = 0
    for p in parts:
        c.alpha_composite(p, (x, H - p.height)); x += p.width + gap
    return c

line1 = hstack([word_layer('BROBOTS', font, chrome, 10*SS, 'chrome')])
line2 = hstack([word_layer('vs', font_vs, white, 7*SS, 'candy'),
                word_layer('HUMANS', font, orange, 10*SS, 'candy'),
                word_layer('vs', font_vs, white, 7*SS, 'candy')])
line3 = hstack([word_layer('ALIENS', font, green, 10*SS, 'candy')])

TW = max(l.width for l in (line1, line2, line3))
lines = []
for l in (line1, line2, line3):
    if l.width != TW:
        lines.append(l.resize((TW, int(l.height * TW / l.width)), Image.LANCZOS))
    else:
        lines.append(l)

overlap = int(lines[0].height * 0.16)   # lines nestle, shadows overlapping slightly
TH = sum(l.height for l in lines) - overlap*2
stack = Image.new('RGBA', (TW, TH), (0, 0, 0, 0))
y = 0
for l in lines:
    stack.alpha_composite(l, (0, y)); y += l.height - overlap

stack = stack.transform((TW + int(TH*0.10), TH), Image.AFFINE, (1, 0.10, -TH*0.10, 0, 1, 0), resample=Image.BICUBIC)
stack = stack.crop(stack.split()[3].getbbox())
stack = stack.resize((stack.width//SS, stack.height//SS), Image.LANCZOS)
stack.save('logo-stacked-v1.png')
for name, color in (('dark', (10,10,14)), ('white', (245,245,245))):
    c = Image.new('RGB', stack.size, color); c.paste(stack, (0,0), stack)
    c.save(f'qc-stacked-v1-on-{name}.png')
print('done', stack.size)
