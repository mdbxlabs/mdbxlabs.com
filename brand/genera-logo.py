"""mdbxlabs, direzione Moduli: quattro tessere M D B X + nome in Outfit."""

from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

OUT = Path("/home/claude/mdbxlabs-brand/moduli/svg")
OUT.mkdir(parents=True, exist_ok=True)

INK, PAPER, ORANGE, WHITE = "#101418", "#F3F4F1", "#F26B1D", "#FFFFFF"


def font(name):
    return TTFont(next(Path("/tmp/fonts").glob(f"*/package/files/{name}")))


SEMI = font("outfit-latin-600-normal.woff2")
REG = font("outfit-latin-400-normal.woff2")


def text(f, s, size, x, base, track=0.0):
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    pen, cur = SVGPathPen(gs), 0.0
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (size / upm, 0, 0, -size / upm, x + cur, base)))
        cur += f["hmtx"][g][0] * size / upm + track
    return pen.getCommands(), cur - track


def asc(f, size):
    """Altezza delle ascendenti (d, b, l) per la dimensione data."""
    gs = f.getGlyphSet()
    from fontTools.pens.boundsPen import BoundsPen

    bp = BoundsPen(gs)
    gs[f.getBestCmap()[ord("d")]].draw(bp)
    return bp.bounds[3] / f["head"].unitsPerEm * size


def mark(ink=INK, accent=ORANGE, s=46, g=8):
    """Quattro tessere 2x2 su un quadrato di lato 2s+g."""
    x2 = y2 = s + g
    r = s / 2
    # M: quadrato con una V che scende dall'alto fino a meta'
    m = f'<path fill="{ink}" d="M0 0 H{s * 0.30} L{s / 2} {s * 0.52} L{s * 0.70} 0 H{s} V{s} H0 Z"/>'
    # D: mezzo disco su un rettangolo
    d = f'<path fill="{accent}" d="M{x2} 0 H{x2 + s - r} A{r} {r} 0 0 1 {x2 + s - r} {s} H{x2} Z"/>'
    # B: fusto + due mezzi cerchi uguali
    rb = s / 4
    b = (
        f'<path fill="{ink}" d="M0 {y2} H{s - rb} A{rb} {rb} 0 0 1 {s - rb} {y2 + s / 2} '
        f'A{rb} {rb} 0 0 1 {s - rb} {y2 + s} H0 Z"/>'
    )
    # X: due triangoli che si toccano al centro
    xx = (
        f'<path fill="{ink}" d="M{x2} {y2} L{x2 + s / 2} {y2 + s / 2} L{x2} {y2 + s} Z '
        f'M{x2 + s} {y2} L{x2 + s / 2} {y2 + s / 2} L{x2 + s} {y2 + s} Z"/>'
    )
    return m + d + b + xx


SIDE = 2 * 46 + 8  # 100


def svg(w, h, body, bg=None, rx=0):
    r = f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="mdbxlabs"><title>mdbxlabs</title>{r}{body}</svg>\n'
    )


def write(name, content):
    (OUT / name).write_text(content)


# Logo orizzontale: le ascendenti del nome alte quanto il simbolo
for variant, ink in (("", INK), ("-negativ", PAPER)):
    xh_ratio = SEMI["OS/2"].sxHeight / SEMI["head"].unitsPerEm
    size = 46 / xh_ratio  # altezza delle minuscole = una tessera
    gap = 26
    base = SIDE  # linea di base sul fondo della riga inferiore
    d, w = text(SEMI, "mdbxlabs", size, SIDE + gap, base, track=-size * 0.012)
    W = round(SIDE + gap + w + 2)
    write(f"mdbxlabs-logo{variant}.svg", svg(W, SIDE, mark(ink) + f'<path d="{d}" fill="{ink}"/>'))

    # Logo verticale
    size_v = 44
    d, w = text(SEMI, "mdbxlabs", size_v, 0, 0, track=-0.4)
    Wv = max(round(w), SIDE)
    body = f'<g transform="translate({(Wv - SIDE) / 2} 0)">{mark(ink)}</g>'
    d, w = text(SEMI, "mdbxlabs", size_v, (Wv - w) / 2, SIDE + 22 + asc(SEMI, size_v), track=-0.4)
    write(f"mdbxlabs-logo-verticale{variant}.svg", svg(Wv, round(SIDE + 22 + asc(SEMI, size_v) + 12), body + f'<path d="{d}" fill="{ink}"/>'))

    # Simbolo
    write(f"mdbxlabs-simbol{variant}.svg", svg(SIDE, SIDE, mark(ink)))

# Avatar (GitHub, X, LinkedIn): simbolo su carta, con margine per il ritaglio a cerchio
write("mdbxlabs-avatar.svg", svg(512, 512, f'<g transform="translate(136 136) scale(2.4)">{mark()}</g>', PAPER))
write(
    "mdbxlabs-avatar-scuro.svg",
    svg(512, 512, f'<g transform="translate(136 136) scale(2.4)">{mark(PAPER)}</g>', INK),
)
# Favicon: tessere piu' grosse e spazio piu' largo, leggibili a 16 px
write("mdbxlabs-favicon.svg", svg(64, 64, f'<g transform="translate(2 2)">{mark(s=27, g=6)}</g>'))

# Firma per undeseducbaniinostri.ro
h = 28
k = h / SIDE
d1, w1 = text(REG, "un proiect", 15, h + 10, 19.5)
d2, w2 = text(SEMI, "mdbxlabs", 17, h + 10 + w1 + 6, 19.5)
write(
    "mdbxlabs-semnatura.svg",
    svg(
        round(h + 10 + w1 + 6 + w2 + 2),
        h,
        f'<g transform="scale({k})">{mark()}</g><path d="{d1}" fill="#3A4048"/><path d="{d2}" fill="{INK}"/>',
    ),
)
print(sorted(p.name for p in OUT.iterdir()))
