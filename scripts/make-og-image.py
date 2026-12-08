#!/usr/bin/env python3
"""Erzeugt das Vorschaubild fürs Teilen (static/img/og-konfetti.jpg, 1200 × 630 px)
aus Logo, Schrift und Farben der Website.

Aufruf (im Projektordner):  python3 scripts/make-og-image.py
Benötigt: pip install pillow fonttools brotli
"""
import io, random
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, S = 1200, 630, 2  # S = Supersampling für glatte Kreise

CREAM, INK, INK_SOFT = "#fff8ee", "#2b2440", "#5b5470"
CONFETTI = ["#d2382e", "#ec8a37", "#f6cf1d", "#48a033", "#94a02a", "#73a0ba", "#1f6b85", "#8c1d5e", "#b9acdb"]
GROUPS = [("Krippe", "#ec8a37"), ("Kindergarten", "#48a033"), ("Hort", "#73a0ba")]


def font(size, weight):
    """Fredoka (woff2, variabel) für Pillow lesbar machen."""
    f = TTFont(ROOT / "static/fonts/fredoka.woff2")
    f.flavor = None
    buf = io.BytesIO()
    f.save(buf)
    buf.seek(0)
    pil = ImageFont.truetype(buf, size * S)
    try:
        pil.set_variation_by_axes([weight] + [100] * (len(pil.get_variation_axes()) - 1))
    except Exception:
        pass
    return pil


img = Image.new("RGB", (W * S, H * S), CREAM)
d = ImageDraw.Draw(img)

# Konfetti: nach unten hin dichter, Mitte bleibt frei für Logo und Text
rnd = random.Random(7)
for _ in range(150):
    x, y = rnd.uniform(0, W), H * (rnd.random() ** 0.5)
    r = rnd.uniform(5, 16)
    if 110 < x < W - 110 and 120 < y < 505:
        continue
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=rnd.choice(CONFETTI))

# Logo (weißer Hintergrund → multiplizieren, wie auf der Website)
logo = Image.open(ROOT / "static/img/logo.png").convert("RGBA")
lw = 640 * S
logo = logo.resize((lw, round(lw * logo.height / logo.width)), Image.LANCZOS)
bg = Image.new("RGBA", logo.size, "white")
logo = Image.alpha_composite(bg, logo).convert("RGB")
pos = ((W * S - lw) // 2, 150 * S)
patch = img.crop((pos[0], pos[1], pos[0] + logo.width, pos[1] + logo.height))
img.paste(ImageChops.multiply(patch, logo), pos)

# Gruppen mit ihren Farbpunkten
f1 = font(50, 600)
gap, dot, pad = 44 * S, 13 * S, 16 * S
widths = [d.textlength(n, font=f1) for n, _ in GROUPS]
total = sum(widths) + len(GROUPS) * (2 * dot + pad) + (len(GROUPS) - 1) * gap
x, y = (W * S - total) / 2, 345 * S
for (name, color), w in zip(GROUPS, widths):
    d.ellipse([x, y - dot, x + 2 * dot, y + dot], fill=color)
    x += 2 * dot + pad
    d.text((x, y), name, font=f1, fill=INK, anchor="lm")
    x += w + gap

f2 = font(31, 500)
d.text((W * S / 2, 432 * S), "Elterninitiative im Glockenbachviertel · München", font=f2, fill=INK_SOFT, anchor="mm")

out = ROOT / "static/img/og-konfetti.jpg"
img.resize((W, H), Image.LANCZOS).save(out, "JPEG", quality=86, progressive=True, optimize=True)
print("geschrieben:", out)
