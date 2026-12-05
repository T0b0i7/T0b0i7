# -*- coding: utf-8 -*-
"""
Génère les visuels ANIMÉS du README T0b0i7.

GitHub supprime <script> et les attributs style du Markdown, mais il affiche
les SVG comme des images : leurs animations CSS/SMIL tournent donc normalement.
On embarque les artworks en data-URI pour rester autonome (un seul fichier).

Usage:
    python tools/make_animated.py
"""

from __future__ import annotations

import base64
import io
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FUJI = ROOT / "Neon Mount Fuji Valley at Night.png"
PORTRAIT = ROOT / "Neon Moonlit Shinobi Portrait.png"
PAGODA = ROOT / "Neon Moonlit Pagoda Reflections.png"
DASHBOARD = ROOT / "Neon Samurai GitHub README Dashboard.png"


def cover(img: Image.Image, w: int, h: int) -> Image.Image:
    scale = max(w / img.width, h / img.height)
    nw, nh = round(img.width * scale), round(img.height * scale)
    img = img.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - w) // 2, (nh - h) // 2
    return img.crop((left, top, left + w, top + h))


def data_uri(path: Path, w: int, h: int, quality: int = 80) -> str:
    """Artwork embarqué en WebP (plus léger que JPEG pour ces dégradés)."""
    img = cover(Image.open(path).convert("RGB"), w, h)
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=quality, method=6)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/webp;base64,{b64}"


REDUCED = """
    @media (prefers-reduced-motion: reduce) {
      .petal, .star, .moon, .shine, .dot, .comet, .glowpulse,
      .breathe, .orbit, .kb, .sweep { animation: none !important; }
    }
"""

# --------------------------------------------------------------------------- hero


def hero() -> None:
    W, H = 1600, 600
    bg = data_uri(FUJI, 1280, 480, 78)

    petals = [
        (980, -30, 0.55, 17, -2, 0), (1120, -70, 0.42, 21, -9, 40),
        (1270, -40, 0.62, 15, -4, 90), (1390, -90, 0.5, 19, -12, 150),
        (1490, -50, 0.45, 23, -6, 60), (1060, -110, 0.36, 25, -15, 200),
        (1330, -20, 0.55, 18, -3, 260), (1540, -80, 0.4, 20, -8, 110),
    ]
    petal_svg = "\n".join(
        f'<g class="petal" style="animation-duration:{d}s;animation-delay:{delay}s">'
        f'<use href="#petal" transform="translate({x},{y}) scale({s})"/></g>'
        for x, y, s, d, delay, _ in petals
    )

    stars = "\n".join(
        f'<circle class="star" cx="{x}" cy="{y}" r="{r}" fill="#fff" '
        f'style="animation-duration:{d}s;animation-delay:-{delay}s"/>'
        for x, y, r, d, delay in [
            (760, 80, 1.4, 4.2, 0), (1030, 52, 1.1, 3.4, 1.1),
            (1180, 96, 1.5, 5.0, 2.2), (1330, 60, 1.0, 3.8, 0.7),
            (1450, 120, 1.3, 4.6, 1.8), (860, 150, 1.0, 3.2, 2.6),
            (1520, 42, 1.2, 4.0, 0.4), (700, 48, 1.0, 3.6, 1.4),
        ]
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Eucher ABATTI — Software Engineer &amp; Digital Solutions Architect</title>
  <desc id="d">Bannière néon animée : mont Fuji, lune violette, pétales de sakura, nom et rôle.</desc>
  <defs>
    <linearGradient id="veil" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#070312" stop-opacity=".95"/>
      <stop offset=".36" stop-color="#070312" stop-opacity=".88"/>
      <stop offset=".62" stop-color="#070312" stop-opacity=".42"/>
      <stop offset=".8" stop-color="#070312" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="vign" x1="0" y1="0" x2="0" y2="1">
      <stop offset=".58" stop-color="#04010c" stop-opacity="0"/>
      <stop offset="1" stop-color="#04010c" stop-opacity=".7"/>
    </linearGradient>
    <linearGradient id="nameGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#EBDCFF"/><stop offset=".58" stop-color="#A45BFF"/>
      <stop offset="1" stop-color="#6A2BE0"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".5" stop-color="#fff" stop-opacity=".55"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8C3DFF"/><stop offset=".55" stop-color="#C79BFF"/>
      <stop offset="1" stop-color="#FFFFFF"/>
    </linearGradient>
    <radialGradient id="moonGlow">
      <stop offset="0" stop-color="#D9B8FF" stop-opacity=".55"/>
      <stop offset=".55" stop-color="#8C3DFF" stop-opacity=".22"/>
      <stop offset="1" stop-color="#8C3DFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="petalGrad" cx=".3" cy=".2" r=".9">
      <stop offset="0" stop-color="#FFD9F4"/><stop offset=".55" stop-color="#E58BFF"/>
      <stop offset="1" stop-color="#8C3DFF"/>
    </radialGradient>
    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="petalBlur" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="1.2"/>
    </filter>
    <path id="petal" d="M0 0C5-11 17-14 23-6 29 2 24 12 12 14 3 15-4 8 0 0Z" fill="url(#petalGrad)"/>
    <clipPath id="nameClip">
      <text x="96" y="238" font-family="'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif" font-weight="300" font-size="94" letter-spacing="7">EUCHER</text>
      <text x="96" y="334" font-family="'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif" font-weight="300" font-size="94" letter-spacing="7">ABATTI</text>
    </clipPath>
  </defs>

  <style>
    .name {{ font-family: 'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif; font-weight: 300; font-size: 94px; letter-spacing: 7px; }}
    .mono {{ font-family: Consolas,'SFMono-Regular','JetBrains Mono',Menlo,monospace; }}
    .jp {{ font-family: 'Yu Gothic','Hiragino Sans','Noto Sans JP','Malgun Gothic',sans-serif; }}
    .serif {{ font-family: Georgia,'Times New Roman',serif; font-style: italic; }}

    .moon {{ animation: breathe 7s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
    @keyframes breathe {{ from {{ opacity: .32 }} to {{ opacity: .72 }} }}

    .star {{ animation: twinkle 4s ease-in-out infinite; }}
    @keyframes twinkle {{ 0%,100% {{ opacity: .12 }} 50% {{ opacity: .95 }} }}

    .petal {{ animation-name: drift; animation-timing-function: linear; animation-iteration-count: infinite; transform-box: fill-box; transform-origin: center; opacity: 0; }}
    @keyframes drift {{
      0%   {{ transform: translate(0,-40px) rotate(0deg); opacity: 0 }}
      10%  {{ opacity: .8 }}
      82%  {{ opacity: .55 }}
      100% {{ transform: translate(-110px,650px) rotate(250deg); opacity: 0 }}
    }}

    .glow {{ animation: pulseGlow 6s ease-in-out infinite alternate; }}
    @keyframes pulseGlow {{ from {{ opacity: .35 }} to {{ opacity: .7 }} }}

    .shine {{ animation: sweep 9s ease-in-out infinite; }}
    @keyframes sweep {{
      0%, 58% {{ transform: translateX(-560px); opacity: 0 }}
      62% {{ opacity: .5 }}
      100% {{ transform: translateX(1420px); opacity: 0 }}
    }}

    .dot {{ animation: dotPulse 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes dotPulse {{ 0%,100% {{ opacity: .35; transform: scale(.8) }} 50% {{ opacity: 1; transform: scale(1.25) }} }}

    .comet {{ animation: comet 7s linear infinite; }}
    @keyframes comet {{ from {{ transform: translateX(-260px); opacity: 0 }} 8% {{ opacity: .9 }} 92% {{ opacity: .9 }} to {{ transform: translateX(1620px); opacity: 0 }} }}
    {REDUCED}
  </style>

  <rect width="{W}" height="{H}" fill="#070312"/>
  <image href="{bg}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
  <rect width="{W}" height="{H}" fill="url(#veil)"/>
  <rect width="{W}" height="{H}" fill="url(#vign)"/>

  <circle class="moon" cx="930" cy="150" r="250" fill="url(#moonGlow)"/>
  {stars}
  {petal_svg}

  <g class="comet"><rect x="0" y="86" width="150" height="2" fill="url(#shine)" opacity=".65" transform="rotate(-6 0 87)"/></g>

  <text x="98" y="128" class="mono" font-size="17" letter-spacing="2" fill="#B98AFF">//  OTAKU GEEK  ·  AI-AUGMENTED  ·  BÉNIN</text>

  <g class="glow" filter="url(#glow)" fill="#8C3DFF">
    <text x="96" y="238" class="name">EUCHER</text>
    <text x="96" y="334" class="name">ABATTI</text>
  </g>
  <text x="96" y="238" class="name" fill="#FFFFFF">EUCHER</text>
  <text x="96" y="334" class="name" fill="url(#nameGrad)">ABATTI</text>

  <g clip-path="url(#nameClip)">
    <rect class="shine" x="0" y="120" width="240" height="300" fill="url(#shine)" opacity=".45"/>
  </g>

  <rect x="96" y="372" width="220" height="2" fill="url(#lineGrad)"/>
  <circle cx="322" cy="373" r="4" fill="#FFFFFF"/>

  <text x="97" y="404" class="mono" font-size="19" letter-spacing="1" fill="#E6DCFF">SOFTWARE ENGINEER</text>
  <text x="338" y="404" class="mono" font-size="19" fill="#B98AFF">·</text>
  <text x="356" y="404" class="mono" font-size="19" letter-spacing="1" fill="#E6DCFF">DIGITAL SOLUTIONS ARCHITECT</text>

  <text x="97" y="462" class="mono" font-size="20" letter-spacing="2" fill="#B98AFF">T0b0i7</text>
  <text x="206" y="461" class="mono" font-size="20" fill="#8B7BB8">/</text>
  <text x="222" y="462" class="serif" font-size="22" fill="#8B7BB8">Tobi Dev</text>

  <text x="98" y="522" class="jp" font-size="34" fill="#F5F0FF">夢を追え</text>
  <text x="266" y="520" class="serif" font-size="22" fill="#B98AFF">— poursuis tes rêves</text>

  <g transform="translate(1400,52)">
    <rect x="0" y="0" width="152" height="34" rx="17" fill="#0A041A" fill-opacity=".82" stroke="#8C3DFF" stroke-opacity=".9"/>
    <circle class="dot" cx="18" cy="17" r="4" fill="#78FFBE"/>
    <text x="32" y="22" class="mono" font-size="13" letter-spacing="1" fill="#E6DCFF">OPEN TO WORK</text>
  </g>
</svg>
"""
    (ASSETS / "hero-animated.svg").write_text(svg, encoding="utf-8")
    print("hero-animated.svg", (ASSETS / "hero-animated.svg").stat().st_size // 1024, "KB")


# ----------------------------------------------------------------------- divider


def divider() -> None:
    W, H = 1600, 40
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="presentation">
  <defs>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8C3DFF" stop-opacity="0"/>
      <stop offset=".2" stop-color="#8C3DFF" stop-opacity=".55"/>
      <stop offset=".5" stop-color="#C79BFF" stop-opacity=".95"/>
      <stop offset=".8" stop-color="#8C3DFF" stop-opacity=".55"/>
      <stop offset="1" stop-color="#8C3DFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="cometGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#F5ECFF" stop-opacity="0"/>
      <stop offset=".7" stop-color="#F5ECFF" stop-opacity=".9"/>
      <stop offset="1" stop-color="#F5ECFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="blur" x="-30%" y="-300%" width="160%" height="700%"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>
  <style>
    .comet {{ animation: run 6.5s linear infinite; }}
    @keyframes run {{ from {{ transform: translateX(-220px) }} to {{ transform: translateX(1620px) }} }}
    .core {{ animation: pulse 3.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes pulse {{ 0%,100% {{ opacity: .55; transform: scale(.85) }} 50% {{ opacity: 1; transform: scale(1.25) }} }}
    {REDUCED}
  </style>
  <rect x="0" y="19" width="{W}" height="2" fill="url(#line)"/>
  <rect x="0" y="17" width="{W}" height="6" fill="url(#line)" filter="url(#blur)" opacity=".6"/>
  <g class="comet"><rect x="0" y="18" width="150" height="4" fill="url(#cometGrad)" rx="2"/></g>
  <g class="core" transform="translate(800,20)">
    <circle r="22" fill="#8C3DFF" opacity=".2"/>
    <circle r="13" fill="#B98AFF" opacity=".28"/>
    <polygon points="0,-8 8,0 0,8 -8,0" fill="#F5ECFF"/>
  </g>
</svg>
"""
    (ASSETS / "divider-animated.svg").write_text(svg, encoding="utf-8")
    print("divider-animated.svg", (ASSETS / "divider-animated.svg").stat().st_size // 1024, "KB")


# ------------------------------------------------------------------------- quote


def quote() -> None:
    W, H = 1400, 788
    bg = data_uri(PAGODA, 1120, 630, 76)
    petals = [
        (120, -20, 0.5, 19, -4), (360, -60, 0.4, 23, -11),
        (1180, -40, 0.55, 16, -2), (1320, -80, 0.45, 21, -8),
        (980, -100, 0.38, 25, -15), (700, -30, 0.42, 18, -6),
    ]
    petal_svg = "\n".join(
        f'<g class="petal" style="animation-duration:{d}s;animation-delay:{delay}s">'
        f'<use href="#petal" transform="translate({x},{y}) scale({s})"/></g>'
        for x, y, s, d, delay in petals
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Build today, for a greater tomorrow</title>
  <desc id="d">Pagode japonaise néon au clair de lune, pétales animés et zoom lent.</desc>
  <defs>
    <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
      <stop offset=".55" stop-color="#04010c" stop-opacity="0"/>
      <stop offset="1" stop-color="#04010c" stop-opacity=".45"/>
    </linearGradient>
    <radialGradient id="petalGrad" cx=".3" cy=".2" r=".9">
      <stop offset="0" stop-color="#FFD9F4"/><stop offset=".55" stop-color="#E58BFF"/>
      <stop offset="1" stop-color="#8C3DFF"/>
    </radialGradient>
    <path id="petal" d="M0 0C5-11 17-14 23-6 29 2 24 12 12 14 3 15-4 8 0 0Z" fill="url(#petalGrad)"/>
    <clipPath id="frame"><rect width="{W}" height="{H}"/></clipPath>
  </defs>
  <style>
    .kb {{ animation: kenburns 26s ease-in-out infinite alternate; transform-origin: 54% 42%; }}
    @keyframes kenburns {{ from {{ transform: scale(1) }} to {{ transform: scale(1.045) }} }}
    .petal {{ animation-name: drift; animation-timing-function: linear; animation-iteration-count: infinite; transform-box: fill-box; transform-origin: center; opacity: 0; }}
    @keyframes drift {{
      0%   {{ transform: translate(0,-30px) rotate(0deg); opacity: 0 }}
      12%  {{ opacity: .75 }}
      80%  {{ opacity: .5 }}
      100% {{ transform: translate(-90px,840px) rotate(240deg); opacity: 0 }}
    }}
    .haze {{ animation: haze 12s ease-in-out infinite alternate; }}
    @keyframes haze {{ from {{ opacity: .12 }} to {{ opacity: .32 }} }}
    {REDUCED}
  </style>
  <g clip-path="url(#frame)">
    <g class="kb">
      <image href="{bg}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
      <rect width="{W}" height="{H}" fill="url(#shade)"/>
      {petal_svg}
    </g>
    <rect class="haze" x="60" y="170" width="840" height="470" rx="26" fill="none" stroke="#D9B8FF" stroke-width="2" opacity=".2"/>
  </g>
</svg>
"""
    (ASSETS / "quote-animated.svg").write_text(svg, encoding="utf-8")
    print("quote-animated.svg", (ASSETS / "quote-animated.svg").stat().st_size // 1024, "KB")


# ----------------------------------------------------------------------- portrait


def portrait() -> None:
    S = 640
    bg = data_uri(PORTRAIT, 560, 560, 82)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{S}" height="{S}" viewBox="0 0 {S} {S}" role="img" aria-labelledby="t d">
  <title id="t">Portrait néon d'un shinobi — 夢を追え</title>
  <desc id="d">Portrait animé : halo respirant, particules en orbite et pétales.</desc>
  <defs>
    <radialGradient id="halo" cx=".5" cy=".5" r=".5">
      <stop offset=".62" stop-color="#8C3DFF" stop-opacity="0"/>
      <stop offset=".82" stop-color="#8C3DFF" stop-opacity=".35"/>
      <stop offset="1" stop-color="#8C3DFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="petalGrad" cx=".3" cy=".2" r=".9">
      <stop offset="0" stop-color="#FFD9F4"/><stop offset=".55" stop-color="#E58BFF"/>
      <stop offset="1" stop-color="#8C3DFF"/>
    </radialGradient>
    <path id="petal" d="M0 0C4-8 12-10 16-4 20 2 17 8 8 10 2 11-3 6 0 0Z" fill="url(#petalGrad)"/>
    <filter id="soft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>
  </defs>
  <style>
    .breathe {{ animation: zoom 9s ease-in-out infinite alternate; transform-origin: 320px 320px; }}
    @keyframes zoom {{ from {{ transform: scale(1) }} to {{ transform: scale(1.018) }} }}
    .halo {{ animation: haloPulse 6s ease-in-out infinite alternate; }}
    @keyframes haloPulse {{ from {{ opacity: .35 }} to {{ opacity: .8 }} }}
    .orbit {{ animation: spin 16s linear infinite; transform-origin: 320px 320px; }}
    .orbit2 {{ animation: spin 23s linear infinite reverse; transform-origin: 320px 320px; }}
    @keyframes spin {{ from {{ transform: rotate(0deg) }} to {{ transform: rotate(360deg) }} }}
    .petal {{ animation: fall 15s linear infinite; transform-box: fill-box; transform-origin: center; opacity: 0; }}
    @keyframes fall {{
      0% {{ transform: translate(0,-20px) rotate(0); opacity: 0 }}
      12% {{ opacity: .8 }}
      85% {{ opacity: .45 }}
      100% {{ transform: translate(-40px,660px) rotate(220deg); opacity: 0 }}
    }}
    {REDUCED}
  </style>
  <rect width="{S}" height="{S}" fill="#070312"/>
  <g class="breathe">
    <image href="{bg}" width="{S}" height="{S}" preserveAspectRatio="xMidYMid slice"/>
  </g>
  <rect class="halo" width="{S}" height="{S}" fill="url(#halo)"/>
  <g class="orbit"><circle cx="320" cy="18" r="3.5" fill="#D9B8FF" filter="url(#soft)"/><circle cx="320" cy="18" r="2" fill="#fff"/></g>
  <g class="orbit2"><circle cx="320" cy="622" r="3" fill="#FF9BE6" filter="url(#soft)"/><circle cx="320" cy="622" r="1.6" fill="#fff"/></g>
  <g class="petal" style="animation-duration:17s;animation-delay:-3s"><use href="#petal" transform="translate(80,-20) scale(.6)"/></g>
  <g class="petal" style="animation-duration:21s;animation-delay:-9s"><use href="#petal" transform="translate(560,-40) scale(.5)"/></g>
  <g class="petal" style="animation-duration:19s;animation-delay:-14s"><use href="#petal" transform="translate(470,-10) scale(.45)"/></g>
</svg>
"""
    (ASSETS / "portrait-animated.svg").write_text(svg, encoding="utf-8")
    print("portrait-animated.svg", (ASSETS / "portrait-animated.svg").stat().st_size // 1024, "KB")


def moodboard() -> None:
    W, H = 1200, 800
    bg = data_uri(DASHBOARD, 1000, 667, 80)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Moodboard — concept de dashboard GitHub néon</title>
  <desc id="d">Aperçu animé du moodboard : zoom lent, ligne de scan et halo.</desc>
  <defs>
    <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8C3DFF" stop-opacity="0"/>
      <stop offset=".5" stop-color="#D9B8FF" stop-opacity=".55"/>
      <stop offset="1" stop-color="#8C3DFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="f"><rect width="{W}" height="{H}"/></clipPath>
  </defs>
  <style>
    .kb {{ animation: kb 22s ease-in-out infinite alternate; transform-origin: 50% 45%; }}
    @keyframes kb {{ from {{ transform: scale(1) }} to {{ transform: scale(1.035) }} }}
    .scan {{ animation: scan 7s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-40px) }} to {{ transform: translateY(840px) }} }}
    {REDUCED}
  </style>
  <g clip-path="url(#f)">
    <g class="kb"><image href="{bg}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/></g>
    <rect class="scan" x="0" y="0" width="{W}" height="3" fill="url(#scan)"/>
  </g>
</svg>
"""
    (ASSETS / "moodboard-animated.svg").write_text(svg, encoding="utf-8")
    print("moodboard-animated.svg", (ASSETS / "moodboard-animated.svg").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    hero()
    divider()
    quote()
    portrait()
    moodboard()
