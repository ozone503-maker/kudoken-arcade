#!/usr/bin/env python3
"""BROBOTS vs HUMANS vs ALIENS — logo builder. All type rendered in PIL. No AI text."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.expanduser("~/workspace/your_files/brobots-fighter/logo")
os.makedirs(OUT, exist_ok=True)

NOTO = "/usr/share/fonts/truetype/noto/"
BLACK   = NOTO + "NotoSansDisplay-Black.ttf"
BLACKIT = NOTO + "NotoSansDisplay-BlackItalic.ttf"
CONDBLK = NOTO + "NotoSansDisplay-CondensedBlack.ttf"

def F(path, size): return ImageFont.truetype(path, size)

# ---------- palette ----------
ORANGE   = (255, 106, 0)
ORANGE_D = (214, 74, 0)
RED      = (198, 22, 22)
RED_D    = (140, 12, 12)
CREAM_HI = (255, 250, 238)
CREAM_LO = (233, 205, 150)
ACID_HI  = (216, 255, 94)
ACID_LO  = (84, 168, 0)
SPACE    = (13, 38, 110)
SPACE_L  = (38, 84, 196)
BLACKC   = (8, 8, 10)
GOLD     = (232, 178, 74)

def vgrad(size, stops):
    """Vertical gradient image from [(pos0to1, (r,g,b)), ...]"""
    w, h = size
    img = Image.new("RGB", (1, h))
    px = img.load()
    stops = sorted(stops)
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]; p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                f = 0 if p1 == p0 else (t - p0) / (p1 - p0)
                px[0, y] = tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
                break
        else:
            px[0, y] = stops[-1][1]
    return img.resize((w, h))

def hgrad(size, stops):
    return vgrad((size[1], size[0]), stops).rotate(-90, expand=True)

CHROME = [(0.0, (250, 253, 255)), (0.32, (203, 219, 233)), (0.47, (126, 152, 175)),
          (0.52, (240, 249, 255)), (0.57, (94, 118, 143)), (0.80, (176, 195, 212)),
          (1.0, (238, 244, 249))]
CREAMG = [(0.0, CREAM_HI), (0.55, (247, 227, 178)), (1.0, CREAM_LO)]
ACIDG  = [(0.0, (228, 255, 130)), (0.5, ACID_HI), (1.0, ACID_LO)]

def text_layer(text, font, tracking=0):
    """Render text (white fill) on transparent layer, letters individually tracked."""
    tmp = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(tmp)
    widths = []
    for ch in text:
        b = d.textbbox((0, 0), ch, font=font)
        widths.append(b[2] - b[0])
    asc, desc = font.getmetrics()
    h = asc + desc
    w = sum(widths) + tracking * max(0, len(text) - 1)
    img = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = 4
    for ch, cw in zip(text, widths):
        b = d.textbbox((0, 0), ch, font=font)
        d.text((x - b[0], 4 - b[1]), ch, font=font, fill=(255, 255, 255, 255))
        x += cw + tracking
    return img

def styled_word(text, font, grad_stops, strokes, tracking=0, shadow=True):
    """strokes: list of (width, color) outermost-first. Returns RGBA layer."""
    base = text_layer(text, font, tracking)
    w, h = base.size
    pad = sum(s[0] for s in strokes) + (30 if shadow else 4)
    canvas = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    # build stroke tower: draw text with cumulative stroke widths, outermost first
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    tmp = Image.new("RGBA", (10, 10)); td = ImageDraw.Draw(tmp)
    widths = []
    for ch in text:
        b = td.textbbox((0, 0), ch, font=font); widths.append(b[2] - b[0])
    asc, desc = font.getmetrics()
    # outermost stroke drawn FIRST at full cumulative width; each inner
    # stroke progressively narrower so the rings stack instead of covering.
    total_w = sum(s[0] for s in strokes)
    drawn = 0
    for sw, col in strokes:
        width_here = total_w - drawn
        drawn += sw
        x = pad
        for ch, cw in zip(text, widths):
            b = td.textbbox((0, 0), ch, font=font)
            d.text((x - b[0], pad - b[1]), ch, font=font,
                   fill=col + (255,), stroke_width=width_here, stroke_fill=col + (255,))
            x += cw + tracking
    if shadow:
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        sh.paste((0, 0, 0, 200), (0, 0), layer.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        canvas.alpha_composite(sh, (10, 16))
    canvas.alpha_composite(layer, (0, 0))
    # gradient fill on top, masked by the plain text alpha
    grad = vgrad((w, h), grad_stops).convert("RGBA")
    fill = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    fill.paste(grad, (pad, pad), base)
    canvas.alpha_composite(fill, (0, 0))
    # top gloss: faint white at very top of glyphs
    gloss = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    gm = base.split()[3].point(lambda a: int(a * 0.20))
    gimg = Image.new("RGBA", (w, h // 3), (255, 255, 255, 255))
    gloss.paste(gimg, (pad, pad), gm.crop((0, 0, w, h // 3)))
    canvas.alpha_composite(gloss, (0, 0))
    return canvas

def starburst(cx, cy, r_out, r_in, points, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180.0 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def vs_burst(size, font_px):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = size // 2
    d.polygon(starburst(c, c, c - 4, int(c * 0.72), 14), fill=RED + (255,))
    d.polygon(starburst(c, c, int(c * 0.80), int(c * 0.58), 14, rot=-84), fill=ORANGE + (255,))
    f = F(BLACK, font_px)
    b = d.textbbox((0, 0), "VS", font=f)
    d.text((c - (b[2] - b[0]) / 2 - b[0], c - (b[3] - b[1]) / 2 - b[1]), "VS",
           font=f, fill=(255, 255, 255, 255), stroke_width=font_px // 12,
           stroke_fill=BLACKC + (255,))
    return img

def strip_warp(img, amp):
    """Arch warp: edges drop by amp px, center stays. Strip-shift method."""
    w, h = img.size
    out = Image.new("RGBA", (w, h + amp), (0, 0, 0, 0))
    step = 4
    for x in range(0, w, step):
        t = (x / w) * 2 - 1
        dy = int(amp * t * t)
        strip = img.crop((x, 0, min(x + step, w), h))
        out.alpha_composite(strip, (x, dy))
    return out

# =====================================================================
# LOGO A — ARCADE STACK
# =====================================================================
def logo_a():
    W = 2600
    f_bro = F(BLACK, 560)
    bro = styled_word("BROBOTS", f_bro, CHROME,
                      [(30, ORANGE), (16, BLACKC)], tracking=-6)
    bro = strip_warp(bro, 46)
    f_hum = F(BLACK, 330)
    hum = styled_word("HUMANS", f_hum, CREAMG,
                      [(22, BLACKC), (10, RED)], tracking=0)
    f_ali = F(BLACK, 470)
    ali = styled_word("ALIENS", f_ali, ACIDG,
                       [(26, BLACKC), (12, SPACE)], tracking=-2)
    ali = strip_warp(ali, 30)
    burst = vs_burst(430, 200)
    H = bro.height + hum.height + ali.height + 330
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = 10
    img.alpha_composite(bro, ((W - bro.width) // 2, y)); y += bro.height - 66
    # midline: burst / HUMANS / burst
    mid_y = y
    img.alpha_composite(hum, ((W - hum.width) // 2, mid_y))
    bx = (W - hum.width) // 2 - burst.width - 26
    img.alpha_composite(burst, (bx, mid_y + hum.height // 2 - burst.height // 2))
    img.alpha_composite(burst, (W - (bx + burst.width) - 0, mid_y + hum.height // 2 - burst.height // 2))
    y += hum.height - 40
    img.alpha_composite(ali, ((W - ali.width) // 2, y)); y += ali.height + 6
    # subtitle banner
    bw, bh = 1760, 168
    ban = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    bd = ImageDraw.Draw(ban)
    bd.polygon([(0, 22), (bw, 22), (bw - 34, bh // 2), (bw, bh - 22), (0, bh - 22), (34, bh // 2)],
               fill=RED_D + (255,), outline=BLACKC + (255,), width=8)
    f_sub = F(CONDBLK, 104)
    sub = text_layer("THE BATTLE FOR BIG ISLAND", f_sub, tracking=10)
    cream = vgrad(sub.size, CREAMG).convert("RGBA")
    subimg = Image.new("RGBA", sub.size, (0, 0, 0, 0))
    subimg.paste(cream, (0, 0), sub)
    ban.alpha_composite(subimg, ((bw - sub.width) // 2, (bh - sub.height) // 2))
    img.alpha_composite(ban, ((W - bw) // 2, y + 16))
    img = img.crop(img.getbbox())
    img = img.rotate(1.6, expand=True, resample=Image.BICUBIC)
    return img

# =====================================================================
# Big Island outline — (lon, lat) plotted from the real coastline:
# Upolu NW tip, Waipio, Hamakua bulge, Hilo, Kumukahi east point,
# Puna, Ka Lae south tip, Kona side, Keahole west point, Kawaihae.
# =====================================================================
ISLAND_LONLAT = [
    (-155.86, 20.26), (-155.74, 20.22), (-155.64, 20.16), (-155.585, 20.115),
    (-155.50, 20.105), (-155.42, 20.09), (-155.32, 20.055), (-155.235, 20.01),
    (-155.155, 19.935), (-155.115, 19.865), (-155.075, 19.79), (-155.10, 19.735),
    (-155.035, 19.685), (-154.93, 19.60), (-154.815, 19.515), (-154.875, 19.435),
    (-154.99, 19.375), (-155.06, 19.30), (-155.16, 19.225), (-155.29, 19.135),
    (-155.44, 19.03), (-155.575, 18.945), (-155.68, 18.912), (-155.735, 18.975),
    (-155.775, 19.075), (-155.835, 19.225), (-155.885, 19.375), (-155.915, 19.475),
    (-155.965, 19.565), (-156.045, 19.665), (-156.065, 19.725), (-156.03, 19.815),
    (-155.955, 19.925), (-155.875, 20.02), (-155.845, 20.135),
]
def island_points(cx, cy, w):
    lons = [p[0] for p in ISLAND_LONLAT]; lats = [p[1] for p in ISLAND_LONLAT]
    lo, hi = min(lons), max(lons); la, ha = min(lats), max(lats)
    sx = w / (hi - lo); sy = sx * 1.18  # lat degrees are longer on the ground here visually
    pts = []
    for lon, lat in ISLAND_LONLAT:
        pts.append((cx + (lon - (lo + hi) / 2) * sx, cy - (lat - (la + ha) / 2) * sy))
    return pts

# ---------- badge icons ----------
def icon_robot(s=340):
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    u = s / 340.0
    d.line([(170*u, 26*u), (170*u, 66*u)], fill=BLACKC+(255,), width=int(13*u))
    d.ellipse([152*u, 4*u, 188*u, 40*u], fill=ORANGE+(255,), outline=BLACKC+(255,), width=int(8*u))
    d.ellipse([52*u, 120*u, 84*u, 216*u], fill=(120,138,158,255), outline=BLACKC+(255,), width=int(9*u))
    d.ellipse([256*u, 120*u, 288*u, 216*u], fill=(120,138,158,255), outline=BLACKC+(255,), width=int(9*u))
    d.rounded_rectangle([72*u, 62*u, 268*u, 268*u], radius=38*u,
                        fill=(196,211,224,255), outline=BLACKC+(255,), width=int(11*u))
    d.rounded_rectangle([72*u, 62*u, 268*u, 120*u], radius=30*u, fill=(226,236,244,255))
    d.rounded_rectangle([102*u, 138*u, 156*u, 168*u], radius=12*u, fill=ORANGE+(255,), outline=BLACKC+(255,), width=int(7*u))
    d.rounded_rectangle([184*u, 138*u, 238*u, 168*u], radius=12*u, fill=ORANGE+(255,), outline=BLACKC+(255,), width=int(7*u))
    for i in range(4):
        x = 122*u + i*28*u
        d.rounded_rectangle([x, 208*u, x+14*u, 240*u], radius=6*u, fill=BLACKC+(255,))
    d.rectangle([72*u, 268*u, 268*u, 282*u], fill=(120,138,158,255))
    return img

def icon_fist(s=340):
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    u = s / 340.0
    skin = (240, 214, 165, 255)
    # fingers: four knuckle bumps
    for i, fx in enumerate([96, 148, 200, 248]):
        d.ellipse([(fx-34)*u, (58 - (10 if i in (1, 2) else 0))*u, (fx+34)*u, 150*u],
                  fill=skin, outline=BLACKC+(255,), width=int(9*u))
    # palm body
    d.rounded_rectangle([64*u, 108*u, 288*u, 262*u], radius=34*u, fill=skin,
                        outline=BLACKC+(255,), width=int(10*u))
    # re-draw finger separation lines
    for fx in [122, 174, 226]:
        d.line([(fx)*u, 74*u, (fx)*u, 128*u], fill=BLACKC+(255,), width=int(7*u))
    # thumb
    d.ellipse([44*u, 168*u, 128*u, 252*u], fill=skin, outline=BLACKC+(255,), width=int(9*u))
    d.rectangle([64*u, 108*u, 288*u, 120*u], fill=skin)  # clean top seam under bumps
    for fx in [122, 174, 226]:
        d.line([(fx)*u, 74*u, (fx)*u, 128*u], fill=BLACKC+(255,), width=int(7*u))
    # red wristband
    d.rounded_rectangle([88*u, 258*u, 264*u, 322*u], radius=14*u, fill=RED+(255,),
                        outline=BLACKC+(255,), width=int(9*u))
    return img

def _alien_eyes(s):
    u = s / 340.0
    layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ex = Image.new("RGBA", (124, 80), (0, 0, 0, 0))
    ImageDraw.Draw(ex).ellipse([4, 16, 120, 64], fill=(255, 255, 255, 255))
    exl = ex.rotate(24, expand=True, resample=Image.BICUBIC)
    exr = ex.rotate(-24, expand=True, resample=Image.BICUBIC)
    layer.alpha_composite(exl, (int(39 * u), int(92 * u)))
    layer.alpha_composite(exr, (int(155 * u), int(92 * u)))
    return layer

def icon_alien(s=340, stamp=False):
    from PIL import ImageChops
    u = s / 340.0
    sil = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sil)
    sd.ellipse([46 * u, 18 * u, 294 * u, 216 * u], fill=(255, 255, 255, 255))
    sd.polygon([(58 * u, 128 * u), (282 * u, 128 * u), (194 * u, 304 * u), (146 * u, 304 * u)],
               fill=(255, 255, 255, 255))
    eyes = _alien_eyes(s)
    if stamp:
        out = Image.new("RGBA", (s, s), (242, 231, 201, 0))
        out.putalpha(ImageChops.subtract(sil.split()[3], eyes.split()[3]))
        return out
    ow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    big = sil.resize((int(s * 1.10), int(s * 1.10)), Image.BICUBIC)
    ow.paste(Image.new("RGBA", big.size, SPACE + (255,)), (int(-s * 0.05), int(-s * 0.05)), big)
    body = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    body.paste(Image.new("RGBA", (s, s), (168, 226, 62, 255)), (0, 0), sil)
    ow.alpha_composite(body, (0, 0))
    black_eyes = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    black_eyes.paste(Image.new("RGBA", (s, s), (10, 12, 20, 255)), (0, 0), eyes)
    ow.alpha_composite(black_eyes, (0, 0))
    return ow

def ring_text(img, tokens, center, radius, font, start_deg, sweep_deg, stroke_col=None):
    if stroke_col is None:
        stroke_col = BLACKC
    """tokens: list of (text, color). Letters placed clockwise from start_deg."""
    d0 = ImageDraw.Draw(img)
    chars = []
    for txt, col in tokens:
        for ch in txt:
            chars.append((ch, col))
    widths = []
    total = 0.0
    for ch, _ in chars:
        b = d0.textbbox((0, 0), ch, font=font)
        wch = b[2] - b[0]
        widths.append(wch); total += wch
    # angular size from arc length
    ang = []
    acc = 0.0
    for wch in widths:
        a = (wch / radius) * 180.0 / math.pi
        ang.append(a); acc += a
    scale = sweep_deg / acc if acc > sweep_deg else 1.0
    cur = start_deg
    cx, cy = center
    for (ch, col), wch, a in zip(chars, widths, ang):
        step = a * scale
        mid = cur + step / 2
        rad = math.radians(mid)
        x = cx + radius * math.cos(rad); y = cy + radius * math.sin(rad)
        tile = Image.new("RGBA", (wch + 40, font.size + 40), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        b = td.textbbox((0, 0), ch, font=font)
        td.text((20 - b[0], 20 - b[1]), ch, font=font, fill=col + (255,),
                stroke_width=max(2, font.size // 14), stroke_fill=stroke_col + (255,))
        rot = -(mid + 90)
        tile = tile.rotate(rot, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
        cur += step
    return cur

def badge(stamp=False):
    S = 2500
    cx, cy, R = S // 2, 1150, 1060
    img = Image.new("RGBA", (S, S + 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    INK = (242, 231, 201)
    if not stamp:
        # soft shadow
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([cx - R, cy - R + 26, cx + R, cy + R + 26], fill=(0, 0, 0, 170))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(28)), (0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(13, 18, 38, 255))
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=GOLD + (255,), width=10)
        ri = R - 218
        d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], outline=GOLD + (255,), width=6)
        # inner scene: dusk gradient disc
        disc = Image.new("RGBA", (ri * 2, ri * 2), (0, 0, 0, 0))
        g = vgrad((ri * 2, ri * 2), [(0.0, (38, 22, 74)), (0.42, (120, 44, 66)),
                                     (0.62, (232, 106, 44)), (0.74, (255, 170, 80)),
                                     (0.80, (46, 30, 22)), (1.0, (16, 11, 9))]).convert("RGBA")
        m = Image.new("L", (ri * 2, ri * 2), 0)
        ImageDraw.Draw(m).ellipse([0, 0, ri * 2, ri * 2], fill=255)
        disc.paste(g, (0, 0), m)
        img.alpha_composite(disc, (cx - ri, cy - ri))
        d = ImageDraw.Draw(img)
    else:
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=INK + (255,), width=26)
        ri = R - 218
        d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], outline=INK + (255,), width=10)
    # ring text: full name around the edge
    fring = F(BLACK, 172)
    steel = (203, 219, 233) if not stamp else INK
    creamc = (247, 227, 178) if not stamp else INK
    acidc = (168, 226, 62) if not stamp else INK
    vsc = (255, 122, 26) if not stamp else INK
    tokens = [("BROBOTS ", steel), ("VS ", vsc), ("HUMANS ", creamc),
              ("VS ", vsc), ("ALIENS", acidc)]
    total_chars = sum(len(t) for t, _ in tokens)
    # spread over the top ~300 degrees, centered at top (-90)
    ring_text(img, tokens, (cx, cy), R - 108, fring, -90 - 148, 296,
              stroke_col=(INK if stamp else BLACKC))
    # star separators at the two ends of the name arc
    for angd in (-90 - 158, -90 + 158):
        a = math.radians(angd)
        x = cx + (R - 108) * math.cos(a); y = cy + (R - 108) * math.sin(a)
        col = GOLD if not stamp else INK
        d = ImageDraw.Draw(img)
        d.polygon(starburst(x, y, 44, 19, 5), fill=col + (255,))
    # island — true Big Island proportions, sized so the icons hold their own
    iw = 740
    icy = cy + 120
    pts_out = island_points(cx, icy, iw + 40)
    pts = island_points(cx, icy, iw)
    lo_, hi_ = -156.065, -154.815; la_, ha_ = 18.912, 20.26
    sx_ = iw / (hi_ - lo_); sy_ = sx_ * 1.18
    def ll(lon, lat):
        return (cx + (lon - (lo_ + hi_) / 2) * sx_, icy - (lat - (la_ + ha_) / 2) * sy_)
    d = ImageDraw.Draw(img)
    if not stamp:
        d.polygon(pts_out, fill=ORANGE + (255,))
        d.polygon(pts, fill=(20, 15, 11, 255))
        # Kilauea glow (SE flank of the island)
        kx, ky = ll(-155.287, 19.407)
        glow = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse([45, 45, 105, 105], fill=(255, 120, 20, 255))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(16)), (int(kx - 75), int(ky - 75)))
        d = ImageDraw.Draw(img)
        d.ellipse([kx - 13, ky - 13, kx + 13, ky + 13], fill=(255, 176, 66, 255))
        # Mauna Kea snowcap
        mx, my = ll(-155.468, 19.820)
        d.polygon([(mx - 30, my + 16), (mx + 30, my + 16), (mx, my - 18)], fill=(240, 246, 250, 255))
    else:
        d.polygon(pts, fill=INK + (255,))
    # icons around the island
    if not stamp:
        rob, fis, ali = icon_robot(390), icon_fist(390), icon_alien(390)
    else:
        def to_stamp(ic):
            a = ic.split()[3]
            out = Image.new("RGBA", ic.size, INK + (0,))
            out.putalpha(a)
            return out
        rob = to_stamp(icon_robot(390)); fis = to_stamp(icon_fist(390))
        ali = icon_alien(390, stamp=True)
    img.alpha_composite(rob, (cx - 195, cy - 618))
    img.alpha_composite(fis, (cx - 575, cy + 300))
    img.alpha_composite(ali, (cx + 185, cy + 300))
    # banner below
    bw, bh = 1560, 210
    bx, by = cx - bw // 2, cy + R - 66
    ban = Image.new("RGBA", (bw + 240, bh + 40), (0, 0, 0, 0))
    bd = ImageDraw.Draw(ban)
    ox = 120
    if not stamp:
        bd.polygon([(ox - 108, 44), (ox - 30, 44), (ox - 30, bh - 30), (ox - 108, bh + 8), (ox - 138, bh // 2 + 8)],
                   fill=(96, 8, 8, 255), outline=BLACKC + (255,), width=6)
        bd.polygon([(ox + bw + 108, 44), (ox + bw + 30, 44), (ox + bw + 30, bh - 30), (ox + bw + 108, bh + 8), (ox + bw + 138, bh // 2 + 8)],
                   fill=(96, 8, 8, 255), outline=BLACKC + (255,), width=6)
        bd.rounded_rectangle([ox, 20, ox + bw, 20 + bh], radius=26, fill=RED_D + (255,),
                             outline=BLACKC + (255,), width=9)
        bd.rounded_rectangle([ox + 14, 34, ox + bw - 14, 20 + bh - 14], radius=20,
                             outline=GOLD + (255,), width=4)
    else:
        bd.rounded_rectangle([ox, 20, ox + bw, 20 + bh], radius=26, outline=INK + (255,), width=14)
    f_sub = F(CONDBLK, 102)
    sub = text_layer("THE BATTLE FOR BIG ISLAND", f_sub, tracking=8)
    if not stamp:
        fillg = vgrad(sub.size, CREAMG).convert("RGBA")
        subimg = Image.new("RGBA", sub.size, (0, 0, 0, 0)); subimg.paste(fillg, (0, 0), sub)
    else:
        subimg = Image.new("RGBA", sub.size, (0, 0, 0, 0))
        subimg.paste(Image.new("RGBA", sub.size, INK + (255,)), (0, 0), sub)
    ban.alpha_composite(subimg, (ox + (bw - sub.width) // 2, 20 + (bh - sub.height) // 2))
    img.alpha_composite(ban, (bx - 120, by))
    return img.crop(img.getbbox())

# =====================================================================
# LOGO C — SPEED SLANT
# =====================================================================
def claw_vs(h=560):
    img = Image.new("RGBA", (330, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i in range(3):
        x0 = 26 + i * 96
        g = vgrad((70, h), [(0, (255, 140, 20)), (1, (214, 30, 10))]).convert("RGBA")
        sl = Image.new("RGBA", (70, h), (0, 0, 0, 0))
        ImageDraw.Draw(sl).polygon([(46, 0), (70, 0), (24, h), (0, h)], fill=(255, 255, 255, 255))
        piece = Image.new("RGBA", (70, h), (0, 0, 0, 0))
        piece.paste(g, (0, 0), sl)
        img.alpha_composite(piece, (x0, 0))
    f = F(BLACKIT, 132)
    b = d.textbbox((0, 0), "VS", font=f)
    d.text((168 - (b[2] - b[0]) / 2 - b[0], h - 190 - b[1]), "VS", font=f,
           fill=(255, 255, 255, 255), stroke_width=9, stroke_fill=BLACKC + (255,))
    return img

def shear(img, k):
    """Lean tops to the right by k * height."""
    w, h = img.size
    shift = int(k * h)
    return img.transform((w + shift, h), Image.AFFINE, (1, -k, k * h, 0, 1, 0),
                         resample=Image.BICUBIC)

def logo_c():
    f = F(BLACKIT, 400)
    def word(txt, grad, strokes):
        wimg = styled_word(txt, f, grad, strokes, tracking=-4, shadow=True)
        return shear(wimg, 0.16)
    bro = word("BROBOTS", CHROME, [(24, ORANGE), (13, BLACKC)])
    hum = word("HUMANS", CREAMG, [(24, BLACKC), (10, RED)])
    ali = word("ALIENS", ACIDG, [(24, BLACKC), (11, SPACE)])
    claw = claw_vs(600)
    gap = 36
    W = bro.width + hum.width + ali.width + claw.width * 2 + gap * 4 + 80
    H = max(bro.height, hum.height, ali.height) + 330
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # speed streaks behind
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    for i, (yy, col, ln) in enumerate([(150, ORANGE, 1500), (240, RED, 1150), (330, ACID_LO, 1750)]):
        sd.polygon([(60, yy), (60 + ln, yy), (60 + ln - 90, yy + 26), (60, yy + 26)], fill=col + (110,))
    img.alpha_composite(st.filter(ImageFilter.GaussianBlur(2)), (0, 30))
    x = 40
    cy = 30
    for part in (bro, claw, hum, claw, ali):
        img.alpha_composite(part, (x, cy + (560 - part.height) // 2 + 60))
        x += part.width + gap
    # speed cuts: erase slanted stripes across the word line
    cut = Image.new("L", (W, H), 0)
    cd = ImageDraw.Draw(cut)
    for yy in (215, 415):
        cd.polygon([(0, yy), (W - 500, yy - 60), (W - 500, yy - 38), (0, yy + 22)], fill=255)
    alpha = img.split()[3]
    from PIL import ImageChops
    img.putalpha(ImageChops.subtract(alpha, cut))
    # subtitle + speed bar
    f_sub = F(CONDBLK, 108)
    sub = text_layer("THE BATTLE FOR BIG ISLAND", f_sub, tracking=14)
    fillg = vgrad(sub.size, CREAMG).convert("RGBA")
    subimg = Image.new("RGBA", sub.size, (0, 0, 0, 0)); subimg.paste(fillg, (0, 0), sub)
    subimg = shear(subimg, 0.10)
    img.alpha_composite(subimg, (56, H - 300))
    bar = hgrad((W - 140, 34), [(0.0, (150, 165, 185)), (0.22, ORANGE), (0.45, CREAM_LO),
                                 (0.58, RED), (0.78, (140, 220, 40)), (1.0, SPACE_L)]).convert("RGBA")
    barm = Image.new("L", bar.size, 0)
    ImageDraw.Draw(barm).polygon([(0, 34), (70, 0), (bar.width, 0), (bar.width - 70, 34)], fill=255)
    bar.putalpha(barm)
    img.alpha_composite(bar, (56, H - 168))
    return img.crop(img.getbbox())

# =====================================================================
if __name__ == "__main__":
    a = logo_a(); a.save(f"{OUT}/logo-a-arcade.png"); print("A", a.size)
    b = badge(False); b.save(f"{OUT}/logo-b-badge.png"); print("B", b.size)
    bs = badge(True); bs.save(f"{OUT}/logo-b-stamp.png"); print("B-stamp", bs.size)
    c = logo_c(); c.save(f"{OUT}/logo-c-slant.png"); print("C", c.size)

    # ---- proofs on the Rooster Island dusk backdrop ----
    bg_path = os.path.expanduser("~/workspace/your_files/brobots-fighter/stages-art/stage-roosterisland-dusk-3.jpg")
    bg = Image.open(bg_path).convert("RGB")
    def panel(logo, w, dark=0.80):
        h = int(w * logo.height / logo.width)
        cell_bg = bg.resize((w, h + 90))
        cell_bg = cell_bg.point(lambda v: int(v * dark))
        cell = cell_bg.convert("RGBA")
        lg = logo.resize((int(w * 0.86), int(h * 0.86)))
        cell.alpha_composite(lg, ((w - lg.width) // 2, 54))
        return cell
    Wp = 1760
    pa = panel(a, Wp)
    pb1 = panel(b, Wp // 2); pb2 = panel(bs, Wp // 2, dark=0.62)
    pb = Image.new("RGBA", (Wp, max(pb1.height, pb2.height)), (0, 0, 0, 255))
    pb.alpha_composite(pb1, (0, 0)); pb.alpha_composite(pb2, (Wp // 2, 0))
    pc = panel(c, Wp)
    sheet = Image.new("RGBA", (Wp, pa.height + pb.height + pc.height), (10, 10, 12, 255))
    sheet.alpha_composite(pa, (0, 0)); sheet.alpha_composite(pb, (0, pa.height))
    sheet.alpha_composite(pc, (0, pa.height + pb.height))
    d = ImageDraw.Draw(sheet)
    fl = F(CONDBLK, 54)
    for txt, yy in [("A — ARCADE STACK", 18), ("B — BADGE  ·  FULL COLOR | ONE-COLOR STAMP", pa.height + 18),
                    ("C — SPEED SLANT", pa.height + pb.height + 18)]:
        d.text((26, yy), txt, font=fl, fill=(255, 244, 214, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
    sheet.convert("RGB").save(f"{OUT}/logo-proofs.jpg", quality=92)
    print("proofs", sheet.size)
