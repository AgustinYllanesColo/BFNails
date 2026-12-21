"""
Piezas para Meta Ads de BF Nails: press-on en stock y turnos de soft gel.

Genera, sin Hello Kitty (es marca de Sanrio y Meta puede rechazar el anuncio):
  feed/      4:5  1440x1800  anuncio de imagen única en el feed
  carrusel/  1:1  1440x1440  tarjetas para anuncio carrusel
  stories/   9:16 1440x2560  Stories y Reels, con el texto importante dentro de la zona segura

Uso:  python3 marketing/meta-ads/make_ads.py   (desde la raíz del repo; necesita Pillow)
Los precios y talles están abajo, en SETS: actualizalos si cambian en el admin.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "..", "..", "public")
FONTS = os.path.join(HERE, "fonts")
OUT = os.path.join(HERE, "out")

S = 2           # se dibuja a 2x sobre una base de 1080 de ancho
W = 1080 * S
H = 1350 * S    # cambia según el formato

PAPER = (248, 238, 233)
PAPER_2 = (243, 226, 222)
BLUSH = (244, 226, 224)
BORDO = (74, 14, 14)
ROSE = (190, 112, 124)
GOLD = (176, 141, 87)
INK = (92, 62, 62)
MUTED = (150, 120, 118)
CREAM_TXT = (250, 236, 226)

SERIF, SERIF_I = "InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf"
SANS, SANS_B = "InstrumentSans-Regular.ttf", "InstrumentSans-Bold.ttf"

HANDLE = "@bf.nailstudio_"
WHATSAPP = "WhatsApp 11 2825 3431"

# nombre, foto, talle, precio, precio antes, recorte (centro x, centro y, zoom)
SETS = {
    "silver": ("Silver cat eye", "set-silver-cat-eye-2.webp", "L", 20000, None, (0.5, 0.56, 1.12)),
    "polka": ("Polka flower", "set-polka-flower-4.webp", "M", 20000, None, (0.52, 0.47, 1.3)),
    "sunset": ("Sunset french", "set-sunset-french.webp", "M", 17000, None, (0.44, 0.53, 1.2)),
    "bordo": ("Bordó aura", "set-bordo-aura-3.webp", "M", 16000, None, (0.48, 0.47, 1.3)),
    "pinkdots": ("Pink dots", "set-pink-dots.webp", "M", 13000, 14000, (0.55, 0.45, 1.3)),
    "lila": ("Lila perlas", "set-lila-perlas.webp", "S", 13000, 15500, (0.52, 0.45, 1.3)),
    "verde": ("Verde oliva", "set-verde-oliva.webp", "S", 13000, None, (0.47, 0.52, 1.25)),
    "violeta": ("Violeta", "set-violeta.webp", "M", 13000, None, (0.47, 0.50, 1.2)),
    "snake": ("Black snake", "set-black-snake.webp", "L", 13000, 15500, (0.48, 0.42, 1.35)),
    "stiletto": ("Black stiletto", "set-black-stiletto.webp", "M", 13000, 15500, (0.52, 0.41, 1.3)),
    "leo": ("Black leo", "set-black-leo.webp", "S", 13000, 16000, (0.5, 0.47, 1.3)),
    "french": ("Francesita glitter", "set-french-glitter.webp", "S", 13000, 19500, (0.52, 0.44, 1.3)),
}
GROUPS = [
    ("Con detalle", "STRASS · 3D · CAT EYE", ["silver", "polka", "sunset", "bordo"]),
    ("Puro color", "LISOS Y CON DIBUJO", ["pinkdots", "lila", "verde", "violeta"]),
    ("Clásicos", "PRECIOS DE OFERTA", ["snake", "stiletto", "leo", "french"]),
]


def u(v):
    return int(round(v * S))


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), u(size))


def money(n):
    return "$" + f"{n:,}".replace(",", ".")


def paper(base=PAPER):
    im = Image.new("RGB", (W, H), base)
    g = Image.radial_gradient("L").resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), PAPER_2), im, g.point(lambda v: int(v * 0.55)))
    noise = Image.effect_noise((W // 2, H // 2), 18).resize((W, H)).convert("RGB")
    return ImageChops.blend(im, ImageChops.overlay(im, noise), 0.10)


def tracked(d, xy, text, font, fill, tracking=0.0, anchor="l"):
    x, y = xy
    tr = tracking * font.size
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tr * (len(text) - 1)
    if anchor == "c":
        x -= total / 2
    elif anchor == "r":
        x -= total
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=font, fill=fill)
        x += w + tr
    return total


def grade(im):
    im = ImageEnhance.Contrast(im).enhance(0.93)
    im = ImageEnhance.Color(im).enhance(0.95)
    im = ImageEnhance.Brightness(im).enhance(1.05)
    return ImageChops.blend(im, ImageChops.multiply(im, Image.new("RGB", im.size, (255, 222, 210))), 0.35)


def crop(key, w, h, override=None):
    file = SETS[key][1]
    cx, cy, zoom = override or SETS[key][5]
    im = Image.open(os.path.join(PUB, "catalog", file)).convert("RGB")
    iw, ih = im.size
    ratio = w / h
    cw = iw / zoom
    ch = cw / ratio
    if ch > ih:
        ch = ih
        cw = ch * ratio
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((w, h), Image.LANCZOS)
    return grade(im)


def arch_mask(w, h, top_r=None, bottom_r=None):
    big = 4
    m = Image.new("L", (w * big, h * big), 0)
    d = ImageDraw.Draw(m)
    r = int((top_r if top_r is not None else w / 2) * big)
    br = int((bottom_r if bottom_r is not None else u(14)) * big)
    if r * 2 >= w * big:
        d.pieslice((0, 0, w * big, 2 * r), 180, 360, fill=255)
    else:
        d.rounded_rectangle((0, 0, w * big, 2 * r + 2), r, fill=255)
    d.rectangle((0, r, w * big, r + br + 2), fill=255)
    d.rounded_rectangle((0, r, w * big, h * big), br, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def place_arch(canvas, img, x, y, top_r=None):
    w, h = img.size
    mask = arch_mask(w, h, top_r)
    pad = u(60)
    sh = Image.new("L", (w + 2 * pad, h + 2 * pad), 0)
    sh.paste(mask, (pad, pad + u(14)))
    sh = sh.filter(ImageFilter.GaussianBlur(u(22))).point(lambda v: int(v * 0.28))
    canvas.paste(Image.new("RGB", sh.size, (120, 60, 60)), (x - pad, y - pad), sh)
    canvas.paste(img, (x, y), mask)
    # filete claro interior
    inset = u(10)
    iw, ih = w - 2 * inset, h - 2 * inset
    tr = None if top_r is None else top_r - inset
    ring = arch_mask(iw, ih, tr)
    hole = Image.new("L", (iw, ih), 0)
    hole.paste(arch_mask(iw - 2 * S, ih - 2 * S, None if tr is None else tr - S), (S, S))
    ring = ImageChops.subtract(ring, hole).point(lambda v: int(v * 0.85))
    canvas.paste(Image.new("RGB", (iw, ih), (250, 236, 214)), (x + inset, y + inset), ring)


def star4(d, cx, cy, r, fill):
    pts = []
    for i in range(8):
        a = math.pi / 2 + i * math.pi / 4
        rad = r if i % 2 == 0 else r * 0.18
        pts.append((cx + rad * math.cos(a), cy - rad * math.sin(a)))
    d.polygon(pts, fill=fill)


def star5(d, cx, cy, r, fill, rot=0.0):
    pts = []
    for i in range(10):
        a = math.pi / 2 + rot + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(a), cy - rad * math.sin(a)))
    d.polygon(pts, fill=fill)


def header(d, left, right, y=58):
    f = F(SANS_B, 13)
    tracked(d, (u(72), u(y)), left, f, BORDO, 0.28)
    tracked(d, (W - u(72), u(y)), right, f, BORDO, 0.28, anchor="r")
    d.line((u(72), u(y + 32), W - u(72), u(y + 32)), fill=GOLD, width=S)


def footer(d, y=None):
    y = (H - u(84)) if y is None else u(y)
    d.line((u(72), y, W - u(72), y), fill=GOLD, width=S)
    f = F(SANS, 15)
    tracked(d, (u(72), y + u(20)), HANDLE, f, INK, 0.06)
    tracked(d, (W - u(72), y + u(20)), WHATSAPP, f, INK, 0.06, anchor="r")


def button(d, cx, y, text, size=16):
    bf = F(SANS_B, size)
    tw = d.textlength(text, font=bf) + 0.3 * bf.size * (len(text) - 1)
    pad = u(36)
    hgt = u(size * 3.9)
    d.rounded_rectangle((cx - tw / 2 - pad, y, cx + tw / 2 + pad, y + hgt), hgt // 2, fill=BORDO)
    tracked(d, (cx, y + (hgt - bf.size) / 2 - u(2)), text, bf, CREAM_TXT, 0.3, anchor="c")


def three_arches(c, top, cw, ch, sw, sh, gap, drop):
    cx = (W - u(cw)) // 2
    lx = cx - u(gap) - u(sw)
    rx = cx + u(cw) + u(gap)
    sy = top + u(drop)
    place_arch(c, crop("polka", u(sw), u(sh), (0.5, 0.5, 1.15)), lx, sy)
    place_arch(c, crop("bordo", u(sw), u(sh), (0.46, 0.47, 1.45)), rx, sy)
    place_arch(c, crop("silver", u(cw), u(ch), (0.5, 0.62, 1.55)), cx, top)
    d = ImageDraw.Draw(c)
    star4(d, lx + u(18), sy - u(30), u(16), GOLD)
    star4(d, rx + u(sw) - u(14), sy - u(46), u(11), GOLD)
    star4(d, cx + u(cw) + u(8), top + u(40), u(8), ROSE)
    return d


def emblem(aw, ah):
    """Arco del soft gel: monograma BF con las estrellas de la marca (sin personaje)."""
    inside = Image.new("RGB", (aw, ah), (252, 243, 238))
    g = Image.linear_gradient("L").resize((aw, ah))
    inside = Image.composite(Image.new("RGB", (aw, ah), (238, 200, 202)), inside, g.point(lambda v: int(v * 0.85)))
    d = ImageDraw.Draw(inside)
    cx, cy = aw / 2, ah * 0.58
    mono = ImageFont.truetype(os.path.join(FONTS, SERIF_I), int(aw * 0.50))
    d.text((cx, cy), "BF", font=mono, fill=BORDO, anchor="mm")
    star5(d, cx + aw * 0.27, cy - ah * 0.17, aw * 0.075, (150, 40, 50), rot=0.2)
    star5(d, cx - aw * 0.29, cy + ah * 0.12, aw * 0.05, ROSE, rot=-0.3)
    star4(d, cx + aw * 0.33, cy + ah * 0.06, aw * 0.035, GOLD)
    small = ImageFont.truetype(os.path.join(FONTS, SANS_B), int(aw * 0.05))
    tracked(d, (cx, ah * 0.82), "NAILS STUDIO", small, BORDO, 0.4, anchor="c")
    return inside


# ---------------------------------------------------------------- 4:5 feed
def feed_cover():
    c = paper()
    d = ImageDraw.Draw(c)
    header(d, "BF NAILS STUDIO", "COLECCIÓN EN STOCK")
    d.text((W / 2, u(150)), "Press on", font=F(SERIF_I, 150), fill=BORDO, anchor="ma")
    tracked(d, (W / 2, u(318)), "LISTAS PARA LLEVAR", F(SANS, 22), ROSE, 0.42, anchor="c")
    d = three_arches(c, u(404), 372, 600, 268, 470, 26, 96)
    y = u(404 + 600 + 52)
    d.text((W / 2, y), "12 sets hechos a mano, con kit de colocación", font=F(SERIF_I, 34), fill=INK, anchor="ma")
    tracked(d, (W / 2, y + u(66)), "PEDILAS POR WHATSAPP O DM", F(SANS_B, 14), BORDO, 0.4, anchor="c")
    footer(d)
    return c


def feed_grid(title, kicker, keys, num):
    c = paper()
    d = ImageDraw.Draw(c)
    header(d, "BF NAILS STUDIO", f"N° {num:02d}")
    d.text((u(72), u(118)), title, font=F(SERIF_I, 84), fill=BORDO)
    tracked(d, (W - u(72), u(160)), kicker, F(SANS_B, 14), ROSE, 0.32, anchor="r")
    grid_cells(c, keys, top=246, ph=384, label=96, gy=30, name_size=38)
    footer(ImageDraw.Draw(c))
    return c


def grid_cells(c, keys, top, ph, label, gy, name_size):
    mx, gx = u(72), u(44)
    tw = (W - 2 * mx - gx) // 2
    for i, key in enumerate(keys):
        name, _, talle, price, before, _ = SETS[key]
        x = mx + (i % 2) * (tw + gx)
        y = u(top) + (i // 2) * (u(ph) + u(label) + u(gy))
        place_arch(c, crop(key, tw, u(ph)), x, y, top_r=u(110 * ph / 384))
        d = ImageDraw.Draw(c)
        ly = y + u(ph) + u(14)
        d.text((x + u(4), ly), name, font=F(SERIF, name_size), fill=BORDO)
        tracked(d, (x + tw - u(4), ly + u(name_size * 0.37)), f"TALLE {talle}", F(SANS_B, 13), ROSE, 0.3, anchor="r")
        py = ly + u(name_size * 1.2)
        pf = F(SANS, 18)
        pw = tracked(d, (x + u(4), py), money(price), pf, INK, 0.04)
        if before:
            bx = x + u(4) + pw + u(14)
            bw = tracked(d, (bx, py + u(3)), money(before), F(SANS, 15), MUTED, 0.04)
            d.line((bx, py + u(13), bx + bw, py + u(13)), fill=MUTED, width=S)


def feed_softgel():
    c = paper(BLUSH)
    d = ImageDraw.Draw(c)
    header(d, "BF NAILS STUDIO", "TURNOS ABIERTOS")
    tracked(d, (W / 2, u(132)), "EN EL ESTUDIO", F(SANS_B, 16), ROSE, 0.42, anchor="c")
    d.text((W / 2, u(160)), "Soft gel", font=F(SERIF_I, 176), fill=BORDO, anchor="ma")
    softgel_body(c, arch_top=400, aw=420, ah=520)
    footer(ImageDraw.Draw(c))
    return c


def softgel_body(c, arch_top, aw, ah, gap_text=46):
    ax = (W - u(aw)) // 2
    place_arch(c, emblem(u(aw), u(ah)), ax, u(arch_top))
    d = ImageDraw.Draw(c)
    star4(d, ax - u(40), u(arch_top + 90), u(18), GOLD)
    star4(d, ax + u(aw) + u(34), u(arch_top + 40), u(12), GOLD)
    star4(d, ax + u(aw) + u(52), u(arch_top + 300), u(8), ROSE)
    y = u(arch_top + ah + gap_text)
    d.text((W / 2, y), "También kapping y semipermanente", font=F(SERIF, 40), fill=BORDO, anchor="ma")
    d.text((W / 2, y + u(66)), "Remedios de Escalada, a 4 cuadras de la estación", font=F(SERIF_I, 30), fill=INK, anchor="ma")
    button(d, W / 2, y + u(140), "PEDÍ TU TURNO POR WHATSAPP O DM")
    return y + u(140 + 62)


# ---------------------------------------------------------------- 1:1 carrusel
def sq_cover():
    c = paper()
    d = ImageDraw.Draw(c)
    header(d, "BF NAILS STUDIO", "COLECCIÓN EN STOCK", y=52)
    d.text((W / 2, u(118)), "Press on", font=F(SERIF_I, 118), fill=BORDO, anchor="ma")
    tracked(d, (W / 2, u(250)), "LISTAS PARA LLEVAR", F(SANS, 19), ROSE, 0.42, anchor="c")
    d = three_arches(c, u(318), 320, 500, 236, 400, 24, 80)
    d.text((W / 2, u(318 + 500 + 40)), "12 sets hechos a mano, con kit de colocación", font=F(SERIF_I, 30), fill=INK, anchor="ma")
    footer(d, y=1080 - 78)
    return c


def sq_grid(title, kicker, keys, num):
    c = paper()
    d = ImageDraw.Draw(c)
    header(d, "BF NAILS STUDIO", f"N° {num:02d}", y=52)
    d.text((u(72), u(104)), title, font=F(SERIF_I, 64), fill=BORDO)
    tracked(d, (W - u(72), u(136)), kicker, F(SANS_B, 13), ROSE, 0.32, anchor="r")
    grid_cells(c, keys, top=196, ph=290, label=86, gy=20, name_size=32)
    footer(ImageDraw.Draw(c), y=1080 - 78)
    return c


def sq_softgel():
    c = paper(BLUSH)
    d = ImageDraw.Draw(c)
    header(d, "BF NAILS STUDIO", "TURNOS ABIERTOS", y=52)
    tracked(d, (W / 2, u(116)), "EN EL ESTUDIO", F(SANS_B, 15), ROSE, 0.42, anchor="c")
    d.text((W / 2, u(138)), "Soft gel", font=F(SERIF_I, 136), fill=BORDO, anchor="ma")
    softgel_body(c, arch_top=330, aw=300, ah=360, gap_text=34)
    footer(ImageDraw.Draw(c), y=1080 - 78)
    return c


# ---------------------------------------------------------------- 9:16 stories / reels
# Zona segura: dejamos libre ~14% arriba (270) y ~20% abajo (380) para la interfaz de Instagram.
def story_pressons():
    c = paper()
    d = ImageDraw.Draw(c)
    tracked(d, (W / 2, u(290)), "BF NAILS STUDIO · COLECCIÓN EN STOCK", F(SANS_B, 15), BORDO, 0.3, anchor="c")
    d.text((W / 2, u(330)), "Press on", font=F(SERIF_I, 168), fill=BORDO, anchor="ma")
    tracked(d, (W / 2, u(520)), "LISTAS PARA LLEVAR", F(SANS, 24), ROSE, 0.42, anchor="c")
    d = three_arches(c, u(610), 390, 640, 270, 500, 24, 100)
    y = u(610 + 640 + 56)
    d.text((W / 2, y), "12 sets hechos a mano", font=F(SERIF_I, 44), fill=INK, anchor="ma")
    d.text((W / 2, y + u(58)), "con kit de colocación", font=F(SERIF_I, 44), fill=INK, anchor="ma")
    button(d, W / 2, y + u(150), "PEDILAS POR WHATSAPP O DM", size=18)
    tracked(d, (W / 2, y + u(250)), HANDLE, F(SANS, 18), INK, 0.06, anchor="c")
    return c


def story_softgel():
    c = paper(BLUSH)
    d = ImageDraw.Draw(c)
    tracked(d, (W / 2, u(290)), "BF NAILS STUDIO · TURNOS ABIERTOS", F(SANS_B, 15), BORDO, 0.3, anchor="c")
    tracked(d, (W / 2, u(350)), "EN EL ESTUDIO", F(SANS_B, 18), ROSE, 0.42, anchor="c")
    d.text((W / 2, u(380)), "Soft gel", font=F(SERIF_I, 200), fill=BORDO, anchor="ma")
    end = softgel_body(c, arch_top=640, aw=460, ah=560, gap_text=56)
    tracked(ImageDraw.Draw(c), (W / 2, end + u(40)), f"{HANDLE}  ·  {WHATSAPP}", F(SANS, 18), INK, 0.06, anchor="c")
    return c


def save(img, folder, name, size):
    path = os.path.join(OUT, folder)
    os.makedirs(path, exist_ok=True)
    img.resize(size, Image.LANCZOS).save(os.path.join(path, name), quality=92, optimize=True, progressive=True)


def main():
    global H
    H = 1350 * S
    save(feed_cover(), "feed", "01-press-on.jpg", (1440, 1800))
    for i, (t, k, keys) in enumerate(GROUPS, 1):
        save(feed_grid(t, k, keys, i), "feed", f"0{i + 1}-{t.lower().replace(' ', '-').replace('á', 'a')}.jpg", (1440, 1800))
    save(feed_softgel(), "feed", "05-soft-gel.jpg", (1440, 1800))

    H = 1080 * S
    save(sq_cover(), "carrusel", "01-press-on.jpg", (1440, 1440))
    for i, (t, k, keys) in enumerate(GROUPS, 1):
        save(sq_grid(t, k, keys, i), "carrusel", f"0{i + 1}-{t.lower().replace(' ', '-').replace('á', 'a')}.jpg", (1440, 1440))
    save(sq_softgel(), "carrusel", "05-soft-gel.jpg", (1440, 1440))

    H = 1920 * S
    save(story_pressons(), "stories", "01-press-on.jpg", (1440, 2560))
    save(story_softgel(), "stories", "02-soft-gel.jpg", (1440, 2560))
    print("listo:", OUT)


if __name__ == "__main__":
    main()
