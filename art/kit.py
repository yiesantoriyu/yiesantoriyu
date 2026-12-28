"""Shared drawing helpers. Setup: pip install fonttools brotli ; npm i @fontsource/sora (run inside art/)."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
OUT = HERE.parent / "assets"
W = 1280
FONTS = {w: TTFont(HERE / f"node_modules/@fontsource/sora/files/sora-latin-{w}-normal.woff2") for w in (400, 600, 700, 800)}
INK, LIME, TEAL, SKY, CORAL, FOG = "#0a1012", "#c8f33c", "#2fd6b0", "#58b6ff", "#ff7d66", "#9fb0b3"
STILL = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


def width(s, size, w=600):
    f = FONTS[w]; cm, hm = f.getBestCmap(), f["hmtx"]
    return sum(hm[cm[ord(c)]][0] for c in s) * size / f["head"].unitsPerEm


def tx(s, x, y, size, fill, w=600, anchor="start"):
    """Text as outlines, because GitHub does not load web fonts inside SVG images."""
    f = FONTS[w]; gs, cm, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    x -= {"start": 0, "middle": .5, "end": 1}[anchor] * width(s, size, w)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        g = gs[cm[ord(c)]]; g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); x += g.width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


R = lambda x, y, w, h, r, c, ex="": f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{c}" {ex}/>'
P = lambda d, c, w=3, f="none": f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
grad = lambda i, c, o: f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset=".5" stop-color="{c}" stop-opacity="{o*.38:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
blob = lambda x, y, rx, ry, g, cls="": f'<ellipse class="{cls}" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{g})"/>'


def save(name, h, body, title, css="", defs="", w=W, r=20):
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title><style>{css}{STILL}</style>'
         f'<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>{defs}</defs><g clip-path="url(#r)">{body}</g></svg>')
    (OUT / f"{name}.svg").write_text(o); print(name, len(o) // 1024, "KB")
