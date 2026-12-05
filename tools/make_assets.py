# -*- coding: utf-8 -*-
"""
Génère les visuels du README T0b0i7 à partir des artworks néon.

Usage:
    python tools/make_assets.py

Sorties (dans assets/):
    hero.webp          bannière 1600x600 avec identité
    portrait.webp      portrait shinobi 640x640
    quote.webp         pagode + citation 1400x788
    moodboard.webp     dashboard concept 1200x800
    divider.png        séparateur néon transparent 1600x36
    social-preview.png carte 1280x640 pour les réseaux / GitHub
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

FUJI = ROOT / "Neon Mount Fuji Valley at Night.png"
PORTRAIT = ROOT / "Neon Moonlit Shinobi Portrait.png"
PAGODA = ROOT / "Neon Moonlit Pagoda Reflections.png"
DASHBOARD = ROOT / "Neon Samurai GitHub README Dashboard.png"

# ---------------------------------------------------------------- palette
NIGHT = (7, 3, 18)
VIOLET = (140, 61, 255)
LAVENDER = (185, 138, 255)
PALE = (230, 220, 255)
MUTED = (139, 123, 184)

FONT_DIR = Path("C:/Windows/Fonts")
SEGOE_LIGHT = FONT_DIR / "segoeuil.ttf"
SEGOE_SEMI = FONT_DIR / "segoeuisl.ttf"
SEGOE = FONT_DIR / "segoeui.ttf"
SEGOE_BOLD = FONT_DIR / "segoeuib.ttf"
CONSOLA = FONT_DIR / "consola.ttf"
GEORGIA_IT = FONT_DIR / "georgiai.ttf"
YU_GOTHIC = FONT_DIR / "YuGothM.ttc"


def font(path: Path, size: int, index: int = 0) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size, index=index)


def cover(img: Image.Image, w: int, h: int) -> Image.Image:
    """Recadre l'image pour couvrir exactement w x h (centre)."""
    scale = max(w / img.width, h / img.height)
    nw, nh = round(img.width * scale), round(img.height * scale)
    img = img.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - w) // 2, (nh - h) // 2
    return img.crop((left, top, left + w, top + h))


def spaced(draw, xy, text, fnt, fill, spacing=0, anchor=None):
    """Texte avec interlettrage manuel (PIL ne le gère pas nativement)."""
    x, y = xy
    if anchor == "ra":
        total = sum(draw.textlength(c, font=fnt) for c in text) + spacing * (len(text) - 1)
        x -= total
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


def spaced_length(draw, text, fnt, spacing):
    return sum(draw.textlength(c, font=fnt) for c in text) + spacing * (len(text) - 1)


def v_gradient(size, top, bottom):
    w, h = size
    grad = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        grad.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return grad.resize((w, h))


def hero() -> None:
    W, H = 1600, 600
    base = cover(Image.open(FUJI).convert("RGB"), W, H)

    # Voile sombre dégradé à gauche pour la lisibilité du texte.
    veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = veil.load()
    for x in range(W):
        if x < 760:
            a = 236 - int(26 * (x / 760))
        elif x < 1180:
            a = int(210 * (1 - (x - 760) / 420))
        else:
            a = 0
        for y in range(H):
            px[x, y] = (*NIGHT, a)
    base = Image.alpha_composite(base.convert("RGBA"), veil)

    # Vignette basse + très léger halo violet.
    bottom = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(bottom)
    for y in range(H - 220, H):
        a = int(150 * ((y - (H - 220)) / 220) ** 1.6)
        d.line([(0, y), (W, y)], fill=(4, 1, 12, a))
    base = Image.alpha_composite(base, bottom)

    canvas = base.convert("RGB")
    draw = ImageDraw.Draw(canvas)

    x = 96
    # Sur-titre mono
    spaced(draw, (x + 2, 112), "//  OTAKU GEEK  ·  AI-AUGMENTED  ·  BÉNIN",
           font(CONSOLA, 17), LAVENDER, 2)

    # Nom : EUCHER (blanc) / ABATTI (dégradé)
    f_name = font(SEGOE_SEMI, 94)
    spaced(draw, (x, 150), "EUCHER", f_name, (255, 255, 255), 7)

    name2 = "ABATTI"
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    spaced(md, (x, 246), name2, f_name, 255, 7)
    grad = v_gradient((W, H), (230, 213, 255), (112, 47, 224))
    glow = mask.filter(ImageFilter.GaussianBlur(14))
    canvas.paste(Image.new("RGB", (W, H), VIOLET), (0, 0), glow.point(lambda v: v // 2))
    canvas.paste(grad, (0, 0), mask)
    draw = ImageDraw.Draw(canvas)

    # Filet néon
    line_y = 372
    for i in range(220):
        t = i / 219
        col = (round(140 + 90 * t), round(61 + 120 * t), 255)
        draw.line([(x + i, line_y), (x + i, line_y + 2)], fill=col)
    draw.ellipse([x + 226, line_y - 2, x + 236, line_y + 6], fill=(255, 255, 255))

    # Rôle
    spaced(draw, (x + 1, 392), "SOFTWARE ENGINEER", font(SEGOE, 19), PALE, 1)
    draw.text((x + 232, 391), "·", font=font(SEGOE_BOLD, 19), fill=LAVENDER)
    spaced(draw, (x + 252, 392), "DIGITAL SOLUTIONS ARCHITECT", font(SEGOE, 19), PALE, 1)

    # Signature
    spaced(draw, (x + 1, 452), "T0b0i7", font(CONSOLA, 20), LAVENDER, 2)
    draw.text((x + 106, 446), "/", font=font(CONSOLA, 20), fill=MUTED)
    draw.text((x + 122, 447), "Tobi Dev", font=font(GEORGIA_IT, 22), fill=MUTED)

    # Devise japonaise
    jp = font(YU_GOTHIC, 34, index=0)
    draw.text((x + 2, 498), "夢を追え", font=jp, fill=(245, 240, 255))
    draw.text((x + 168, 510), "—  poursuis tes rêves", font=font(GEORGIA_IT, 22), fill=LAVENDER)

    # Pastille dispo en haut à droite
    label = "OPEN TO FREELANCE"
    f_pill = font(CONSOLA, 15)
    tw = spaced_length(draw, label, f_pill, 1)
    pw, ph = int(tw) + 54, 34
    px0, py0 = W - 48 - pw, 52
    pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=17, fill=(10, 4, 26, 205), outline=(140, 61, 255, 230), width=1)
    pd.ellipse([16, ph // 2 - 4, 24, ph // 2 + 4], fill=(120, 255, 190))
    canvas.paste(Image.alpha_composite(canvas.crop((px0, py0, px0 + pw, py0 + ph)).convert("RGBA"), pill).convert("RGB"), (px0, py0))
    draw = ImageDraw.Draw(canvas)
    spaced(draw, (px0 + 36, py0 + 9), label, f_pill, PALE, 1)

    canvas.save(ASSETS / "hero.webp", "WEBP", quality=88, method=6)
    print("hero.webp", (ASSETS / "hero.webp").stat().st_size // 1024, "KB")


def portrait() -> None:
    img = cover(Image.open(PORTRAIT).convert("RGB"), 640, 640)
    img.save(ASSETS / "portrait.webp", "WEBP", quality=88, method=6)
    print("portrait.webp", (ASSETS / "portrait.webp").stat().st_size // 1024, "KB")


def quote() -> None:
    img = cover(Image.open(PAGODA).convert("RGB"), 1400, 788)
    img.save(ASSETS / "quote.webp", "WEBP", quality=86, method=6)
    print("quote.webp", (ASSETS / "quote.webp").stat().st_size // 1024, "KB")


def moodboard() -> None:
    img = cover(Image.open(DASHBOARD).convert("RGB"), 1200, 800)
    img.save(ASSETS / "moodboard.webp", "WEBP", quality=84, method=6)
    print("moodboard.webp", (ASSETS / "moodboard.webp").stat().st_size // 1024, "KB")


def divider() -> None:
    W, H = 1600, 40
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cy = H // 2
    line = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(line)
    for x in range(W):
        edge = min(1.0, x / 300, (W - 1 - x) / 300)
        a = int(225 * max(0.0, edge) ** 1.2)
        if a:
            ld.line([(x, cy - 1), (x, cy + 1)], fill=(140, 61, 255, a))
    glow = line.filter(ImageFilter.GaussianBlur(5))
    img = Image.alpha_composite(img, glow)
    img = Image.alpha_composite(img, line)
    diamond = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(diamond)
    cx = W // 2
    dd.polygon([(cx, cy - 9), (cx + 9, cy), (cx, cy + 9), (cx - 9, cy)], fill=(185, 138, 255, 230))
    diamond = diamond.filter(ImageFilter.GaussianBlur(3))
    img = Image.alpha_composite(img, diamond)
    d = ImageDraw.Draw(img)
    d.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=(245, 240, 255, 245))
    img.save(ASSETS / "divider.png", "PNG", optimize=True)
    print("divider.png", (ASSETS / "divider.png").stat().st_size // 1024, "KB")


def social_preview() -> None:
    W, H = 1280, 640
    base = cover(Image.open(FUJI).convert("RGB"), W, H)

    veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = veil.load()
    for x in range(W):
        if x < 600:
            a = 240
        elif x < 980:
            a = int(240 * (1 - (x - 600) / 380))
        else:
            a = 0
        for y in range(H):
            px[x, y] = (*NIGHT, a)
    canvas = Image.alpha_composite(base.convert("RGBA"), veil)

    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for y in range(H):
        a = int(90 * (y / H) ** 1.4)
        sd.line([(0, y), (W, y)], fill=(4, 1, 12, a))
    canvas = Image.alpha_composite(canvas, shade).convert("RGB")
    d = ImageDraw.Draw(canvas)

    x = 72
    spaced(d, (x, 92), "//  T0b0i7  ·  OTAKU GEEK  ·  AI", font(CONSOLA, 15), LAVENDER, 2)
    f_name = font(SEGOE_SEMI, 76)
    spaced(d, (x, 132), "EUCHER", f_name, (255, 255, 255), 6)
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    spaced(md, (x, 214), "ABATTI", f_name, 255, 6)
    grad = v_gradient((W, H), (230, 213, 255), (112, 47, 224))
    canvas.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(canvas)

    d.line([(x, 320), (x + 170, 320)], fill=VIOLET, width=2)
    spaced(d, (x, 338), "SOFTWARE ENGINEER  ·  DIGITAL SOLUTIONS ARCHITECT",
           font(SEGOE, 15), PALE, 1)
    d.text((x, 390), "« Dream. Build. Innovate. »", font=font(GEORGIA_IT, 27), fill=LAVENDER)
    spaced(d, (x, 474), "github.com/T0b0i7", font(CONSOLA, 16), MUTED, 1)

    canvas.save(ASSETS / "social-preview.jpg", "JPEG", quality=90, optimize=True)
    print("social-preview.jpg", (ASSETS / "social-preview.jpg").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    hero()
    portrait()
    quote()
    moodboard()
    divider()
    social_preview()
