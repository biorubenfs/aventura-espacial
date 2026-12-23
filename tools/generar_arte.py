#!/usr/bin/env python3
"""Genera el arte vectorial (SVG) del prototipo.

Todo se dibuja por código con trazos ligeramente temblorosos para imitar un
estilo hecho a mano: chapa oxidada, remaches, tuberías y tonos ocres.
Es arte provisional: en el juego final se sustituirá por ilustraciones reales
con los mismos nombres de archivo.

Uso (desde la raíz del proyecto):  python3 tools/generar_arte.py
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "art")

# Paleta
INK = "#2b1d15"
RUST = "#8b4a2b"
RUST_D = "#5e3420"
OCHRE = "#b8894f"
CREAM = "#ead9b0"
BRASS = "#c79a4a"
BRASS_D = "#8a6428"
TEAL = "#4e7774"
TEAL_D = "#2f4c4c"
STEEL = "#9aa39c"

# Geometría compartida con scripts/main.gd
BIG_PORT = (860, 390, 205)
SMALL_PORT = (1270, 290, 82)
WRENCH_AT = (555, 628, -20)


# ---------------------------------------------------------------- utilidades
def hex2rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def rgb2hex(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in c)


def mix(a, b, t):
    A, B = hex2rgb(a), hex2rgb(b)
    return rgb2hex([A[i] + (B[i] - A[i]) * t for i in range(3)])


def shade(c, f):
    return mix(c, "#ffffff", f) if f >= 0 else mix(c, "#000000", -f)


class Svg:
    def __init__(self, w, h, seed=1):
        self.w, self.h = w, h
        self.defs, self.body = [], []
        self.n = 0
        self.rng = random.Random(seed)

    def _id(self, p):
        self.n += 1
        return f"{p}{self.n}"

    @staticmethod
    def _stops(stops):
        out = []
        for st in stops:
            a = st[2] if len(st) > 2 else 1
            out.append(f'<stop offset="{st[0]}" stop-color="{st[1]}" stop-opacity="{a}"/>')
        return "".join(out)

    def lin(self, stops, x1=0, y1=0, x2=0, y2=1):
        i = self._id("l")
        self.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
                         f'{self._stops(stops)}</linearGradient>')
        return f"url(#{i})"

    def rad(self, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None):
        i = self._id("r")
        f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
        self.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{f}>'
                         f'{self._stops(stops)}</radialGradient>')
        return f"url(#{i})"

    def clip(self, inner):
        i = self._id("c")
        self.defs.append(f'<clipPath id="{i}">{inner}</clipPath>')
        return f"url(#{i})"

    def mask(self, inner):
        i = self._id("m")
        self.defs.append(f'<mask id="{i}" maskUnits="userSpaceOnUse" x="0" y="0" '
                         f'width="{self.w}" height="{self.h}">{inner}</mask>')
        return f"url(#{i})"

    def add(self, *parts):
        self.body.extend(parts)

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}"><defs>{"".join(self.defs)}</defs>'
               f'{"".join(self.body)}</svg>')
        with open(os.path.join(OUT, name + ".svg"), "w") as f:
            f.write(svg)


# ------------------------------------------------------------- geometría
def wobble(pts, rng, amp=1.4, step=14, closed=True):
    """Subdivide el contorno y lo hace temblar un poco, como dibujado a mano."""
    out, n = [], len(pts)
    segs = n if closed else n - 1
    ox = oy = 0.0
    for i in range(segs):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        k = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for j in range(k):
            t = j / k
            ox = ox * 0.45 + rng.uniform(-amp, amp) * 0.8
            oy = oy * 0.45 + rng.uniform(-amp, amp) * 0.8
            out.append((x0 + (x1 - x0) * t + ox, y0 + (y1 - y0) * t + oy))
    if not closed:
        out.append(pts[-1])
    return out


def smooth(pts, closed=True):
    f = lambda p: f"{p[0]:.1f},{p[1]:.1f}"
    n = len(pts)
    if n < 3:
        return "M" + " L".join(f(p) for p in pts)
    if closed:
        mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2)
                for i in range(n)]
        d = f"M{f(mids[-1])}"
        for i in range(n):
            d += f" Q{f(pts[i])} {f(mids[i])}"
        return d + "Z"
    d = f"M{f(pts[0])}"
    for i in range(1, n - 1):
        m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        d += f" Q{f(pts[i])} {f(m)}"
    return d + f" L{f(pts[-1])}"


def rrect(x, y, w, h, r=0):
    if r <= 0:
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    r = min(r, w / 2, h / 2)
    pts = []
    for cx, cy, a0 in [(x + w - r, y + r, -90), (x + w - r, y + h - r, 0),
                       (x + r, y + h - r, 90), (x + r, y + r, 180)]:
        for k in range(7):
            a = math.radians(a0 + k * 15)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def ellipse(cx, cy, rx, ry, n=None, rot=0.0):
    n = n or max(18, int(2 * math.pi * max(rx, ry) / 9))
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    return pts


def star4(cx, cy, r, k=0.24):
    pts = []
    for i in range(8):
        a = -math.pi / 2 + i * math.pi / 4
        rr = r if i % 2 == 0 else r * k
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def poly_d(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


# ------------------------------------------------------------ primitivas
def shape(s, pts, fill, stroke=INK, sw=3.0, op=1.0, amp=1.3, step=14, closed=True,
          sketch=True, extra=""):
    p = wobble(pts, s.rng, amp, step, closed)
    st = (f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
          if stroke else "")
    s.add(f'<path d="{smooth(p, closed)}" fill="{fill if closed else "none"}"{st} '
          f'opacity="{op}"{extra}/>')
    if sketch and stroke:
        p2 = wobble(pts, s.rng, amp * 1.4, step * 1.3, closed)
        s.add(f'<path d="{smooth(p2, closed)}" fill="none" stroke="{stroke}" '
              f'stroke-width="{sw * 0.45:.2f}" opacity="{0.4 * op:.2f}" stroke-linecap="round"/>')


def line(s, pts, stroke=INK, sw=3.0, op=1.0, amp=0.8, step=16, extra=""):
    shape(s, pts, "none", stroke, sw, op, amp, step, closed=False, sketch=False, extra=extra)


def circle(s, cx, cy, r, fill, stroke=None, sw=1.5, op=1.0):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}" fill="{fill}"{st} opacity="{op}"/>')


def rivet(s, x, y, r=4.5):
    circle(s, x + 1.2, y + 1.6, r, "#1a110b", op=0.35)
    circle(s, x, y, r, BRASS_D, INK, 1.2)
    circle(s, x - r * 0.3, y - r * 0.3, r * 0.4, CREAM, op=0.7)


def arc_d(cx, cy, r, a0, a1):
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f}"


def donut_d(cx, cy, R, r):
    return (f"M{cx - R},{cy} a{R},{R} 0 1,0 {2 * R},0 a{R},{R} 0 1,0 {-2 * R},0Z "
            f"M{cx - r},{cy} a{r},{r} 0 1,0 {2 * r},0 a{r},{r} 0 1,0 {-2 * r},0Z")


def cyl_x(s, dark="#3e2f1f", mid="#a57a45", light="#d7ad6b"):
    """Degradado horizontal que da volumen de cilindro (tubos verticales)."""
    return s.lin([(0, dark), (.3, mid), (.45, light), (.7, shade(mid, -.2)), (1, shade(dark, -.2))],
                 0, 0, 1, 0)


def cyl_y(s, dark="#3e2f1f", mid="#a57a45", light="#d7ad6b"):
    return s.lin([(0, dark), (.3, mid), (.45, light), (.7, shade(mid, -.2)), (1, shade(dark, -.2))])


# ------------------------------------------------------------------ espacio
def space():
    s = Svg(1920, 1080, seed=3)
    rng = s.rng
    bg = s.rad([(0, "#2f5a68"), (.5, "#14303e"), (1, "#081119")], cx=.45, cy=.36, r=.8)
    s.add(f'<rect width="1920" height="1080" fill="{bg}"/>')
    for cx, cy, rx, ry, col, op in [(820, 330, 520, 260, "#6b5a7a", .40), (1300, 280, 300, 200, "#4f8a84", .35),
                                    (620, 520, 380, 180, "#8a5a4a", .28), (1000, 300, 260, 160, "#c9a56a", .14)]:
        g = s.rad([(0, col, op), (1, col, 0)])
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{g}"/>')
    for _ in range(520):
        circle(s, rng.uniform(0, 1920), rng.uniform(0, 1080), rng.choice([.7, .9, 1.1, 1.4, 1.8, 2.3]),
               rng.choice(["#f4e8c8", "#d8efe8", "#f7d9a8", "#ffffff"]), op=round(rng.uniform(.35, 1), 2))
    for _ in range(16):
        x, y = rng.uniform(560, 1400), rng.uniform(120, 660)
        s.add(f'<path d="{poly_d(star4(x, y, rng.uniform(5, 11)))}" fill="#fff6dc" opacity=".9"/>')
    # luna pequeña (se ve por el ojo de buey pequeño)
    mx, my, mr = 1298, 270, 36
    shape(s, ellipse(mx, my, mr, mr), s.rad([(0, "#c9d6c8"), (.7, "#8fa69c"), (1, "#5d746c")], fx=.35, fy=.3),
          stroke="#1c2a28", sw=2.5)
    for cx, cy, r in [(-12, -8, 7), (10, 6, 9), (-4, 16, 5), (14, -14, 4)]:
        shape(s, ellipse(mx + cx, my + cy, r, r * .8), "#6f857c", stroke="#4d5f58", sw=1.2, sketch=False)
    shad = s.rad([(0, "#081119", 0), (.6, "#081119", 0), (1, "#081119", .75)], cx=.3, cy=.3, r=.8)
    circle(s, mx, my, mr, shad)
    s.save("space")


def planet():
    s = Svg(600, 440, seed=4)
    cx, cy, r = 300, 220, 150
    ring = s.lin([(0, "#8a6a44"), (.5, "#e4cb92"), (1, "#8a6a44")], 0, 0, 1, 0)
    g = f'<g transform="translate({cx} {cy}) rotate(-14)">'
    s.add(g, f'<path d="M-270,0 A270,62 0 0 1 270,0" fill="none" stroke="{ring}" stroke-width="26" opacity=".85"/>',
          f'<path d="M-232,0 A232,52 0 0 1 232,0" fill="none" stroke="#a3784a" stroke-width="7" opacity=".8"/>',
          f'<path d="M-298,0 A298,70 0 0 1 298,0" fill="none" stroke="#e4cb92" stroke-width="3" opacity=".5"/>',
          '</g>')
    shape(s, ellipse(cx, cy, r, r), s.rad([(0, "#f2b76a"), (.55, "#d0742d"), (1, "#7a3519")], fx=.35, fy=.3),
          stroke=INK, sw=3.5, op=1)
    cp = s.clip(f'<circle cx="{cx}" cy="{cy}" r="{r - 2}"/>')
    s.add(f'<g clip-path="{cp}">')
    rng = s.rng
    for y0, col, op, th in [(120, "#f0b56c", .55, 18), (165, "#a9532a", .45, 12), (205, "#e8a25a", .5, 24),
                            (250, "#8f3f1f", .4, 10), (290, "#f3c27f", .45, 20), (330, "#a9532a", .4, 14)]:
        pts = [(cx - r - 20 + i * 20, y0 + math.sin(i * .7 + y0) * 6) for i in range(17)]
        line(s, pts, col, th, op, amp=1.5)
    shad = s.rad([(0, "#1a0a05", 0), (.55, "#1a0a05", 0), (1, "#1a0a05", .7)], cx=.32, cy=.3, r=.85)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{shad}"/>', '</g>')
    s.add(g, f'<path d="M-270,0 A270,62 0 0 0 270,0" fill="none" stroke="{ring}" stroke-width="26" opacity=".9"/>',
          f'<path d="M-232,0 A232,52 0 0 0 232,0" fill="none" stroke="#a3784a" stroke-width="7" opacity=".85"/>',
          f'<path d="M-298,0 A298,70 0 0 0 298,0" fill="none" stroke="#e4cb92" stroke-width="3" opacity=".55"/>',
          f'<path d="M-283,0 A283,66 0 0 0 283,0" fill="none" stroke="{INK}" stroke-width="2" opacity=".5"/>',
          '</g>')
    s.save("planet")


# ------------------------------------------------------------------- pared
PANEL_COLS = ["#8a7a4e", "#7d6f47", "#94804f", "#6f6c4c", "#867048", "#66705a", "#8d6f45"]


def wrench_shape(s, fill, stroke=INK, op=1.0, sw=3.0, sketch=True):
    """Llave inglesa en un lienzo de 170x60 (centro 85,30). Boca abierta a la izquierda."""
    shape(s, rrect(46, 21, 116, 18, 9), fill, stroke, sw, op, amp=.8, sketch=sketch)
    cx, cy, R = 32, 30, 26
    pts = []
    for a in range(205, 516, 10):
        pts.append((cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))))
    pts += [(22, 38), (37, 38), (37, 22), (22, 22)]
    shape(s, pts, fill, stroke, sw, op, amp=.7, step=8, sketch=sketch)


def panel(s, x, y, w, h, streak, stain, rstain):
    rng = s.rng
    base = rng.choice(PANEL_COLS)
    fill = s.lin([(0, shade(base, .14)), (.55, base), (1, shade(base, -.22))])
    shape(s, rrect(x, y, w, h, 7), fill, sw=3, amp=1.1)
    line(s, [(x + 9, y + h - 12), (x + 9, y + 9), (x + w - 12, y + 9)], CREAM, 2, .28)
    line(s, [(x + w - 8, y + 12), (x + w - 8, y + h - 8), (x + 12, y + h - 8)], INK, 2.5, .3)
    for _ in range(rng.randint(1, 3)):
        ex, ey = rng.uniform(x + 20, x + w - 20), rng.uniform(y + 20, y + h - 20)
        s.add(f'<ellipse cx="{ex:.0f}" cy="{ey:.0f}" rx="{rng.uniform(25, 80):.0f}" '
              f'ry="{rng.uniform(15, 55):.0f}" fill="{stain}"/>')
    if rng.random() < .6:
        ex, ey = rng.uniform(x + 30, x + w - 30), rng.uniform(y + 30, y + h - 30)
        s.add(f'<ellipse cx="{ex:.0f}" cy="{ey:.0f}" rx="{rng.uniform(20, 50):.0f}" '
              f'ry="{rng.uniform(15, 40):.0f}" fill="{rstain}"/>')
    nx = max(2, int(w / 36))
    for i in range(nx + 1):
        rx = x + 15 + (w - 30) * i / nx
        for ry in (y + 15, y + h - 15):
            if rng.random() < .22:
                sw_ = rng.uniform(3, 7)
                s.add(f'<rect x="{rx - sw_ / 2:.1f}" y="{ry + 3:.1f}" width="{sw_:.1f}" '
                      f'height="{rng.uniform(20, 110):.0f}" rx="2" fill="{streak}"/>')
            rivet(s, rx, ry)
    ny = int(h / 42)
    for j in range(1, ny):
        ry = y + 15 + (h - 30) * j / ny
        rivet(s, x + 15, ry)
        rivet(s, x + w - 15, ry)
    for _ in range(rng.randint(2, 6)):
        sx, sy = rng.uniform(x + 20, x + w - 40), rng.uniform(y + 20, y + h - 20)
        line(s, [(sx, sy), (sx + rng.uniform(8, 30), sy + rng.uniform(-6, 6))], CREAM, 1.2, .3)


def gauge_small(s, cx, cy, r):
    shape(s, ellipse(cx, cy, r + 6, r + 6), s.lin([(0, BRASS), (1, BRASS_D)]), sw=2.5)
    shape(s, ellipse(cx, cy, r, r), CREAM, sw=2, sketch=False)
    for a in range(200, 341, 28):
        p = lambda rr: (cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a)))
        line(s, [p(r - 6), p(r - 2)], INK, 1.5)
    ang = math.radians(s.rng.uniform(220, 320))
    line(s, [(cx, cy), (cx + (r - 6) * math.cos(ang), cy + (r - 6) * math.sin(ang))], "#a8341f", 2.5)
    circle(s, cx, cy, 3, INK)


def wall():
    s = Svg(1920, 1080, seed=5)
    rng = s.rng
    streak = s.lin([(0, RUST, .7), (1, RUST, 0)])
    stain = s.rad([(0, "#2a1a10", .28), (1, "#2a1a10", 0)])
    rstain = s.rad([(0, RUST, .5), (.6, RUST_D, .25), (1, RUST, 0)])
    m = s.mask(f'<rect width="1920" height="1080" fill="#fff"/>'
               f'<circle cx="{BIG_PORT[0]}" cy="{BIG_PORT[1]}" r="{BIG_PORT[2] + 18}" fill="#000"/>'
               f'<circle cx="{SMALL_PORT[0]}" cy="{SMALL_PORT[1]}" r="{SMALL_PORT[2] + 12}" fill="#000"/>')
    s.add(f'<g mask="{m}">')
    s.add(f'<rect width="1920" height="800" fill="{s.lin([(0, "#3f3928"), (.5, "#5d5238"), (1, "#4a3f2b")])}"/>')
    x = 0.0
    while x < 1920:
        w = rng.uniform(240, 340)
        ys = [95, rng.uniform(360, 470), 785]
        if rng.random() < .35:
            ys.insert(2, rng.uniform(570, 660))
        for i in range(len(ys) - 1):
            panel(s, x + 5, ys[i] + 5, w - 10, ys[i + 1] - ys[i] - 10, streak, stain, rstain)
        x += w

    # rejilla de ventilación
    vx, vy, vw, vh = 40, 140, 170, 90
    shape(s, rrect(vx, vy, vw, vh, 10), s.lin([(0, "#3a3226"), (1, "#1f1912")]), sw=3)
    for i in range(6):
        yy = vy + 14 + i * 12
        line(s, [(vx + 14, yy), (vx + vw - 14, yy)], "#7d6a4a", 4, .9)
        line(s, [(vx + 14, yy + 3), (vx + vw - 14, yy + 3)], INK, 2, .6)
    for px_, py_ in [(vx + 8, vy + 8), (vx + vw - 8, vy + 8), (vx + 8, vy + vh - 8), (vx + vw - 8, vy + vh - 8)]:
        rivet(s, px_, py_, 4)

    # mapa de planetas (pista para la historia)
    s.add('<g transform="translate(1530 205) rotate(2)">')
    shape(s, rrect(0, 0, 260, 190, 4), s.lin([(0, "#efe0bb"), (1, "#d6c090")]), sw=2.5)
    line(s, [(10, 10), (250, 10), (250, 180), (10, 180), (10, 10)], RUST_D, 1.5, .35)
    s.add('<path d="M52,140 C80,60 110,60 132,74 S190,150 214,128" fill="none" stroke="#2b1d15" '
          'stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round" opacity=".7"/>')
    shape(s, ellipse(48, 142, 17, 17), "#5f8f8a", sw=2.5)
    shape(s, ellipse(132, 72, 25, 25), "#d08040", sw=2.5)
    line(s, ellipse(132, 72, 40, 9, rot=-12) + [ellipse(132, 72, 40, 9, rot=-12)[0]], INK, 2, .8)
    shape(s, ellipse(214, 128, 14, 14), "#8a6a9a", sw=2.5)
    s.add(f'<path d="{poly_d(star4(214, 92, 13))}" fill="#d9a43a" stroke="{INK}" stroke-width="1.5"/>')
    shape(s, [(28, 112), (40, 104), (36, 118)], "#c0442e", sw=1.5, sketch=False)
    for px_, py_ in [(10, 10), (250, 10)]:
        circle(s, px_, py_, 6, "#b5452e", INK, 1.5)
    s.add('</g>')

    # relojes pequeños junto a la consola
    gauge_small(s, 1462, 470, 18)
    gauge_small(s, 1462, 530, 14)

    # tablero de herramientas con la silueta de la llave
    px, py, pw, ph = 470, 545, 170, 170
    shape(s, rrect(px, py, pw, ph, 8), s.lin([(0, "#45625e"), (1, "#2a3e3c")]), sw=3)
    for i in range(1, 10):
        for j in range(1, 10):
            circle(s, px + i * 17, py + j * 17, 2.2, "#14100c", op=.75)
    for px_, py_ in [(px + 9, py + 9), (px + pw - 9, py + 9), (px + 9, py + ph - 9), (px + pw - 9, py + ph - 9)]:
        rivet(s, px_, py_, 4)
    wx, wy, wr = WRENCH_AT
    s.add(f'<g transform="translate({wx} {wy}) rotate({wr}) translate(-85 -30)">')
    wrench_shape(s, "#120c08", stroke=None, op=.5, sketch=False)
    s.add('</g>')
    for hx in (wx - 40, wx + 30):
        shape(s, rrect(hx - 4, wy - 22 + (hx - wx) * -.36, 8, 12, 3), BRASS, sw=1.5, sketch=False)

    # sombra al pie de la pared
    s.add(f'<rect y="640" width="1920" height="150" fill="{s.lin([(0, "#000", 0), (1, "#120a05", .5)])}"/>')

    # techo
    s.add(f'<rect width="1920" height="100" fill="{s.lin([(0, "#211b14"), (1, "#3a3025")])}"/>')
    line(s, [(0, 98), (1920, 98)], INK, 4)
    shape(s, rrect(-10, 26, 1940, 46, 10), cyl_y(s, "#4a3c28", "#a8834e", "#d6ad6b"), sw=3, amp=.8)
    for fx in range(120, 1920, 280):
        shape(s, rrect(fx - 10, 18, 20, 62, 4), s.lin([(0, "#e0b66a"), (1, BRASS_D)], 0, 0, 1, 0), sw=2.5)
        rivet(s, fx, 24, 3.5)
        rivet(s, fx, 74, 3.5)
    shape(s, rrect(-10, 78, 1940, 16, 6), cyl_y(s, "#24403f", TEAL, "#8db3a8"), sw=2.5, amp=.6)
    for x0, x1, sag in [(380, 640, 70), (1040, 1250, 55), (1480, 1640, 90), (150, 300, 45)]:
        mx_ = (x0 + x1) / 2
        s.add(f'<path d="M{x0},96 Q{mx_},{96 + sag * 2} {x1},96" fill="none" stroke="#1a130d" '
              f'stroke-width="6" stroke-linecap="round"/>')
        s.add(f'<path d="M{x0 + 6},96 Q{mx_},{96 + sag * 1.6} {x1 - 6},96" fill="none" stroke="#6b3a24" '
              f'stroke-width="4" stroke-linecap="round" opacity=".9"/>')
    # cables que bajan hasta la consola
    s.add('<path d="M1705,96 C1730,240 1650,330 1690,462" fill="none" stroke="#1a130d" '
          'stroke-width="9" stroke-linecap="round"/>')
    s.add('<path d="M1720,96 C1760,260 1690,340 1715,462" fill="none" stroke="#3d5a4f" '
          'stroke-width="6" stroke-linecap="round"/>')
    s.add('</g>')

    # zócalo con franjas de aviso
    s.add(f'<rect y="780" width="1920" height="38" fill="#3a2f22"/>')
    cp = s.clip('<rect y="782" width="1920" height="34"/>')
    s.add(f'<g clip-path="{cp}">')
    for xx in range(-60, 1980, 56):
        s.add(f'<path d="M{xx},782 L{xx + 28},782 L{xx - 6},818 L{xx - 34},818Z" fill="#b8913a" opacity=".5"/>')
    s.add('</g>')
    line(s, [(0, 780), (1920, 780)], INK, 4)
    line(s, [(0, 784), (1920, 784)], CREAM, 1.5, .3)
    line(s, [(0, 818), (1920, 818)], INK, 3.5)

    # suelo con planchas en perspectiva
    s.add(f'<rect y="819" width="1920" height="261" fill="{s.lin([(0, "#5c4a33"), (1, "#2c2219")])}"/>')
    s.add(f'<ellipse cx="960" cy="960" rx="760" ry="110" fill="{s.rad([(0, CREAM, .1), (1, CREAM, 0)])}"/>')
    vpx, vpy = 960, 420
    tt = (819 - vpy) / (1080 - vpy)
    seams_y = [846, 886, 944, 1024]
    for xb in range(-1400, 3400, 240):
        xt = vpx + (xb - vpx) * tt
        line(s, [(xt, 819), (xb, 1080)], "#1c140e", 2.5, .6, amp=.6)
        line(s, [(xt + 3, 819), (xb + 4, 1080)], CREAM, 1, .1, amp=.6)
        for yy in seams_y:
            k = (yy - vpy) / (1080 - vpy)
            xx = vpx + (xb - vpx) * k
            if 10 < xx < 1910:
                rivet(s, xx + 10, yy + 6, 3 + k * 1.2)
    for yy in seams_y:
        line(s, [(0, yy), (1920, yy)], "#1c140e", 2.5, .6, amp=.6)
        line(s, [(0, yy + 3), (1920, yy + 3)], CREAM, 1, .12, amp=.6)
    oil = s.rad([(0, "#140d08", .45), (1, "#140d08", 0)])
    for _ in range(9):
        s.add(f'<ellipse cx="{rng.uniform(80, 1840):.0f}" cy="{rng.uniform(840, 1060):.0f}" '
              f'rx="{rng.uniform(30, 110):.0f}" ry="{rng.uniform(8, 22):.0f}" fill="{oil}"/>')
    s.save("wall")


def porthole(name, rg, ring, nriv, seed):
    R = rg + ring
    size = int(2 * R + 24)
    c = size / 2
    s = Svg(size, size, seed=seed)
    glass = s.rad([(0, "#a8dcd0", .05), (.8, "#6fa89c", .12), (.95, "#1c2c2a", .45), (1, "#120c08", .7)])
    s.add(f'<circle cx="{c}" cy="{c}" r="{rg}" fill="{glass}"/>')
    brass = s.lin([(0, "#e8c07a"), (.4, "#b0823f"), (.75, "#7a5426"), (1, "#4a3018")], 0, 0, 1, 1)
    s.add(f'<path d="{donut_d(c, c, R, rg)}" fill="{brass}" fill-rule="evenodd"/>')
    s.add(f'<path d="{arc_d(c, c, R - 7, 195, 285)}" fill="none" stroke="{CREAM}" stroke-width="4" '
          f'opacity=".45" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(c, c, rg + 7, 20, 120)}" fill="none" stroke="{CREAM}" stroke-width="3" '
          f'opacity=".35" stroke-linecap="round"/>')
    shape(s, ellipse(c, c, rg + ring * .55, rg + ring * .55), "none", INK, 2, .45, sketch=False)
    shape(s, ellipse(c, c, R, R), "none", INK, 4)
    shape(s, ellipse(c, c, rg, rg), "none", INK, 4)
    for i in range(nriv):
        a = 2 * math.pi * i / nriv
        rivet(s, c + (rg + ring * .55) * math.cos(a), c + (rg + ring * .55) * math.sin(a), 5 if ring > 30 else 3.5)
    s.add(f'<path d="{arc_d(c, c, rg * .82, 200, 245)}" fill="none" stroke="#fff" stroke-width="{rg * .07:.1f}" '
          f'opacity=".35" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(c, c, rg * .82, 252, 262)}" fill="none" stroke="#fff" stroke-width="{rg * .07:.1f}" '
          f'opacity=".3" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(c, c, rg * .9, 20, 60)}" fill="none" stroke="#fff" stroke-width="{rg * .03:.1f}" '
          f'opacity=".2" stroke-linecap="round"/>')
    s.save(name)


# -------------------------------------------------------------- tubería rota
def pipe():
    """Lienzo 320x740 colocado en (120,70) del mundo. Unión rota en y=580 local."""
    s = Svg(320, 740, seed=8)
    PX = 150
    tube = cyl_x(s)
    brass = s.lin([(0, "#e0b66a"), (.5, BRASS), (1, BRASS_D)], 0, 0, 1, 0)
    # rama del manómetro
    shape(s, rrect(PX + 18, 249, 80, 22, 6), cyl_y(s), sw=2.5)
    shape(s, ellipse(252, 260, 40, 40), s.lin([(0, "#e8c07a"), (1, "#6a4520")], 0, 0, 1, 1), sw=3)
    shape(s, ellipse(252, 260, 31, 31), CREAM, sw=2, sketch=False)
    s.add(f'<path d="{arc_d(252, 260, 24, 205, 268)}" fill="none" stroke="#6f9f45" stroke-width="7"/>')
    s.add(f'<path d="{arc_d(252, 260, 24, 272, 335)}" fill="none" stroke="#b5452e" stroke-width="7"/>')
    for a in range(205, 336, 13):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        line(s, [(252 + 17 * ca, 260 + 17 * sa), (252 + 21 * ca, 260 + 21 * sa)], INK, 1.5)
    # soporte de la bombilla
    shape(s, rrect(PX - 64, 154, 42, 10, 4), brass, sw=2)
    # tramo superior
    shape(s, rrect(PX - 24, -12, 48, 584, 6), tube, sw=3, amp=.9)
    for yy in (8, 140, 330):
        shape(s, rrect(PX - 32, yy, 64, 16, 5), brass, sw=2.5)
        rivet(s, PX - 22, yy + 8, 3.5)
        rivet(s, PX + 22, yy + 8, 3.5)
    shape(s, rrect(PX - 34, 556, 68, 16, 4), brass, sw=3)
    line(s, [(PX - 30, 572), (PX - 18, 579), (PX - 8, 571), (PX + 4, 581), (PX + 16, 572), (PX + 30, 578)],
         INK, 2.5)
    line(s, [(PX - 6, 556), (PX + 2, 536), (PX - 4, 520)], INK, 2, .8)
    # tramo inferior, torcido
    s.add(f'<g transform="rotate(4 {PX} 600) translate(5 0)">')
    shape(s, rrect(PX - 24, 596, 48, 132, 6), tube, sw=3, amp=.9)
    shape(s, rrect(PX - 34, 588, 68, 16, 4), brass, sw=3)
    line(s, [(PX - 30, 588), (PX - 16, 582), (PX - 2, 590), (PX + 12, 583), (PX + 30, 588)], INK, 2.5)
    s.add('</g>')
    shape(s, rrect(PX - 40, 700, 80, 20, 5), brass, sw=3)
    # volante rojo
    vx, vy = PX, 400
    for a in range(0, 360, 60):
        line(s, [(vx, vy), (vx + 26 * math.cos(math.radians(a)), vy + 26 * math.sin(math.radians(a)))],
             "#7a2a1a", 5)
    s.add(f'<path d="{donut_d(vx, vy, 33, 23)}" fill="{s.lin([(0, "#d9604a"), (1, "#7a2a1a")])}" '
          f'fill-rule="evenodd" stroke="{INK}" stroke-width="2.5"/>')
    circle(s, vx, vy, 8, BRASS, INK, 2)
    # óxido
    streak = s.lin([(0, RUST, .75), (1, RUST, 0)])
    for yy, hh in [(160, 90), (350, 120), (430, 70)]:
        s.add(f'<rect x="{PX + s.rng.uniform(-16, 12):.0f}" y="{yy}" width="6" height="{hh}" rx="3" fill="{streak}"/>')
    s.save("pipe")


def needle():
    s = Svg(60, 80, seed=9)
    shape(s, [(30, 10), (34, 40), (26, 40)], "#b5452e", sw=1.5, sketch=False)
    circle(s, 30, 40, 6, BRASS, INK, 2)
    s.save("needle")


def bulb():
    s = Svg(48, 48, seed=10)
    circle(s, 24, 26, 14, s.rad([(0, "#ffffff"), (.7, "#f2f2f2"), (1, "#c8c8c8")], fx=.35, fy=.3), INK, 2)
    circle(s, 19, 21, 4, "#ffffff", op=.9)
    s.save("bulb")
    s = Svg(48, 48, seed=11)
    shape(s, rrect(16, 2, 16, 10, 2), BRASS, sw=1.8, sketch=False)
    for x0 in (14, 24, 34):
        s.add(f'<path d="M{x0},12 Q{x0 + (x0 - 24) * .9},28 24,41" fill="none" stroke="{INK}" stroke-width="2"/>')
    line(s, [(11, 26), (37, 26)], INK, 2)
    s.save("bulb_cage")


def patch():
    s = Svg(100, 76, seed=12)
    shape(s, rrect(8, 8, 84, 60, 8), cyl_x(s, "#3c4441", "#8f9a93", "#d3dbd4"), sw=3)
    line(s, [(14, 26), (86, 26)], INK, 2, .5)
    line(s, [(14, 50), (86, 50)], INK, 2, .5)
    for px_, py_ in [(18, 17), (82, 17), (18, 59), (82, 59), (50, 38)]:
        rivet(s, px_, py_, 4.5)
    s.save("patch")


def wrench():
    s = Svg(170, 60, seed=13)
    wrench_shape(s, s.lin([(0, "#d7dfd8"), (.5, STEEL), (1, "#5a625c")]))
    circle(s, 150, 30, 4.5, "#2b1d15")
    line(s, [(60, 25), (140, 25)], "#ffffff", 2, .45)
    s.save("wrench")


# ------------------------------------------------------------------ consola
def console():
    """Lienzo 440x380 colocado en (1420,450) del mundo."""
    s = Svg(440, 380, seed=14)
    for lx in (72, 346):
        shape(s, rrect(lx, 296, 22, 70, 4), "#2f281f", sw=2.5)
        shape(s, rrect(lx - 10, 360, 42, 12, 4), "#211a13", sw=2.5)
    body = s.lin([(0, "#717c5d"), (1, "#3c4532")])
    shape(s, rrect(40, 172, 360, 135, 8), body, sw=3.5)
    gx, gy = 66, 204
    shape(s, rrect(gx, gy, 130, 72, 8), "#1e1a14", sw=2.5)
    for i in range(6):
        line(s, [(gx + 12, gy + 12 + i * 10), (gx + 118, gy + 12 + i * 10)], "#6f7a5c", 3.5)
    for i in range(4):
        circle(s, 250 + i * 22, 228, 6, "#1a140f", INK, 1.5)
    shape(s, rrect(232, 254, 104, 30, 6), "#2a2b22", sw=2)
    for i in range(5):
        line(s, [(242 + i * 20, 262), (242 + i * 20, 278)], "#c9a14a", 3, .8)
    shape(s, ellipse(366, 236, 22, 22), s.lin([(0, "#e8c07a"), (1, BRASS_D)]), sw=2.5)
    shape(s, ellipse(366, 236, 16, 16), CREAM, sw=1.8, sketch=False)
    line(s, [(366, 236), (376, 226)], "#a8341f", 2.5)
    for px_, py_ in [(52, 184), (388, 184), (52, 296), (388, 296)]:
        rivet(s, px_, py_, 4)
    shape(s, [(30, 178), (410, 178), (384, 116), (56, 116)],
          s.lin([(0, "#97a07a"), (1, "#5d6648")]), sw=3.5)
    line(s, [(62, 122), (378, 122)], CREAM, 1.5, .35)
    for i in range(5):
        s.add(f'<ellipse cx="{110 + i * 60}" cy="{150}" rx="24" ry="14" fill="#1a140f" stroke="{INK}" stroke-width="2"/>')
    # palanca lateral
    line(s, [(404, 246), (432, 198)], "#3a3a33", 6)
    circle(s, 432, 196, 10, s.rad([(0, "#f07a60"), (1, "#8a2a18")], fx=.35, fy=.3), INK, 2)
    shape(s, rrect(396, 236, 18, 26, 4), BRASS, sw=2)
    # monitor
    shape(s, rrect(186, 96, 66, 24, 4), "#3a3326", sw=2.5)
    shape(s, rrect(110, 6, 230, 112, 16), s.lin([(0, "#cfa463"), (.6, "#a0763d"), (1, "#6e4c24")]), sw=3.5)
    shape(s, rrect(128, 22, 194, 84, 12), "#0d1912", sw=3)
    for kx in (300, 322):
        circle(s, kx, 112, 0.1, "none")
    for px_, py_ in [(120, 16), (330, 16), (120, 108), (330, 108)]:
        rivet(s, px_, py_, 3.5)
    shape(s, rrect(146, -2, 26, 12, 4), "#3a3326", sw=2, sketch=False)
    s.save("console")


def btn():
    s = Svg(48, 32, seed=15)
    s.add(f'<ellipse cx="24" cy="16" rx="18" ry="10.5" fill="{s.rad([(0, "#ffffff"), (.7, "#d9d9d9"), (1, "#8f8f8f")], fx=.4, fy=.3)}" '
          f'stroke="{INK}" stroke-width="2"/>')
    s.add('<ellipse cx="18" cy="12" rx="6" ry="3" fill="#fff" opacity=".8"/>')
    s.save("btn")


def screens():
    s = Svg(190, 80, seed=16)
    for i in range(1, 6):
        line(s, [(i * 32, 4), (i * 32, 76)], "#3ea85a", 1, .25, amp=0)
    for j in range(1, 4):
        line(s, [(4, j * 20), (186, j * 20)], "#3ea85a", 1, .25, amp=0)
    pts = [(8 + i * 3, 40 + 22 * math.sin(i * .28) * math.exp(-((i - 30) / 28) ** 2)) for i in range(59)]
    line(s, pts, "#7dff9a", 8, .25, amp=0)
    line(s, pts, "#b8ffc8", 3, 1, amp=0)
    s.save("screen_wave")
    s = Svg(190, 80, seed=17)
    s.add('<ellipse cx="95" cy="42" rx="44" ry="10" fill="none" stroke="#7dff9a" stroke-width="3" '
          'transform="rotate(-12 95 42)"/>')
    s.add('<circle cx="95" cy="42" r="24" fill="#0d1912" stroke="#b8ffc8" stroke-width="3"/>')
    s.add('<circle cx="87" cy="37" r="3.5" fill="#b8ffc8"/><circle cx="103" cy="37" r="3.5" fill="#b8ffc8"/>')
    s.add('<path d="M84,47 Q95,58 106,47" fill="none" stroke="#b8ffc8" stroke-width="3" stroke-linecap="round"/>')
    for x, y, r in [(30, 20, 7), (160, 24, 6), (150, 62, 5), (40, 60, 5)]:
        s.add(f'<path d="{poly_d(star4(x, y, r))}" fill="#b8ffc8"/>')
    s.save("screen_happy")


# -------------------------------------------------------------------- lámpara
def lamp():
    """Lienzo 160x330, punto de cuelgue en (80,0)."""
    s = Svg(160, 330, seed=18)
    line(s, [(80, 0), (80, 216)], "#1a130d", 4, amp=.6)
    shape(s, rrect(66, 210, 28, 40, 6), "#3a3326", sw=2.5)
    shape(s, [(44, 246), (116, 246), (150, 300), (10, 300)],
          s.lin([(0, "#e0b66a"), (.5, BRASS), (1, "#6e4c24")], 0, 0, 1, 0), sw=3)
    line(s, [(50, 254), (110, 254)], CREAM, 2, .4)
    s.add(f'<ellipse cx="80" cy="302" rx="70" ry="8" fill="#2a1d15"/>')
    s.add(f'<ellipse cx="80" cy="306" rx="20" ry="14" fill="{s.rad([(0, "#fffbe8"), (1, "#ffd27a")])}"/>')
    s.save("lamp")
    s = Svg(900, 900, seed=19)
    beam = s.lin([(0, "#ffe3a3", .6), (.7, "#ffe3a3", .12), (1, "#ffe3a3", 0)])
    s.add(f'<path d="M420,0 L480,0 L880,880 L20,880Z" fill="{beam}"/>')
    s.add(f'<ellipse cx="450" cy="20" rx="140" ry="90" fill="{s.rad([(0, "#fff1c8", .8), (1, "#fff1c8", 0)])}"/>')
    s.save("light_cone")


# ---------------------------------------------------------------- tarro y alien
def jar():
    s = Svg(200, 280, seed=20)
    for p in [[(64, 205), (46, 275)], [(136, 205), (154, 275)], [(100, 210), (100, 272)]]:
        line(s, p, "#3a2416", 7)
    shape(s, ellipse(100, 205, 72, 12), s.lin([(0, "#b07a45"), (1, "#6a4223")]), sw=2.5)
    s.add(f'<path d="{smooth(rrect(35, 55, 130, 145, 34))}" fill="#7fb8ae" opacity=".18"/>')
    s.add(f'<path d="{smooth(rrect(38, 92, 124, 106, 30))}" '
          f'fill="{s.lin([(0, "#6fb3a6", .55), (1, "#2f6a64", .75)])}"/>')
    for x, c in [(70, "#4f7a4a"), (128, "#5d8a52")]:
        line(s, [(x, 195), (x - 6, 175), (x + 4, 155), (x - 3, 135), (x + 2, 122)], c, 4, .9)
    for x, y, r in [(60, 190, 7), (80, 193, 5), (120, 192, 8), (140, 189, 5)]:
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.1f}" fill="#8a7a62" stroke="{INK}" stroke-width="1"/>')
    s.add('<ellipse cx="100" cy="94" rx="61" ry="7" fill="#9fd8cc" opacity=".55"/>')
    s.save("jar_back")
    s = Svg(200, 280, seed=21)
    shape(s, rrect(35, 55, 130, 145, 34), "none", INK, 3, .85)
    line(s, [(52, 80), (49, 120), (51, 172)], "#ffffff", 8, .4)
    line(s, [(150, 100), (151, 128)], "#ffffff", 5, .3)
    s.add('<ellipse cx="100" cy="94" rx="61" ry="7" fill="none" stroke="#d8fff4" stroke-width="2" opacity=".6"/>')
    shape(s, rrect(42, 32, 116, 26, 8), s.lin([(0, "#e0b66a"), (.5, BRASS), (1, BRASS_D)], 0, 0, 1, 0), sw=3)
    for x in range(60, 145, 16):
        circle(s, x, 45, 2.5, "#2b1d15")
    s.save("jar_front")


def alien():
    s = Svg(120, 120, seed=22)
    for x0, x1 in [(38, 30), (60, 60), (82, 90)]:
        line(s, [(x0, 80), ((x0 + x1) / 2 + 4, 96), (x1, 110)], "#b57489", 9)
    line(s, [(46, 34), (40, 14)], INK, 2.5)
    line(s, [(74, 34), (80, 14)], INK, 2.5)
    circle(s, 40, 12, 5, "#e9c46a", INK, 1.8)
    circle(s, 80, 12, 5, "#e9c46a", INK, 1.8)
    shape(s, ellipse(60, 60, 38, 33), s.rad([(0, "#f0b3c2"), (.7, "#c98fa0"), (1, "#8f5a6c")], fx=.4, fy=.35), sw=3)
    for x, y, r in [(32, 66, 4), (88, 58, 5), (80, 78, 3), (40, 46, 3)]:
        circle(s, x, y, r, "#a8667c", op=.7)
    circle(s, 60, 52, 16, "#ffffff", INK, 2.5)
    circle(s, 62, 54, 7, "#1d1410")
    circle(s, 65, 51, 2.5, "#ffffff")
    circle(s, 38, 70, 6, "#f78fa7", op=.55)
    circle(s, 82, 70, 6, "#f78fa7", op=.55)
    s.add(f'<path d="M50,74 Q60,84 70,74" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')
    s.save("alien")


# ------------------------------------------------------------------- robot
def robot():
    body_grad = lambda s: s.lin([(0, "#6a3a22"), (.3, "#c08a4f"), (.5, "#e0b878"), (.75, "#a8703f"),
                                 (1, "#5a301c")], 0, 0, 1, 0)
    hose = lambda s: s.lin([(0, "#4a4a40"), (.4, "#b8b49a"), (1, "#3d3a30")], 0, 0, 1, 0)
    rst = lambda s: s.rad([(0, RUST, .6), (1, RUST, 0)])

    # pierna: 70x150, cadera en (35,8)
    s = Svg(70, 150, seed=30)
    shape(s, rrect(29, 4, 12, 116, 6), hose(s), sw=2.5, sketch=False)
    for y in range(14, 112, 9):
        s.add(f'<ellipse cx="35" cy="{y}" rx="7" ry="2.4" fill="none" stroke="{INK}" stroke-width="1.4" opacity=".6"/>')
    circle(s, 35, 64, 8, BRASS, INK, 2)
    shape(s, rrect(14, 110, 52, 32, 13), s.lin([(0, "#5b8580"), (1, "#2e4a47")]), sw=3)
    shape(s, rrect(11, 134, 58, 11, 5), "#24190f", sw=2.5, sketch=False)
    s.add('<ellipse cx="52" cy="118" rx="9" ry="4" fill="#ead9b0" opacity=".3"/>')
    s.save("robot_leg")

    # brazo: 50x130, hombro en (25,10)
    s = Svg(50, 130, seed=31)
    shape(s, rrect(20, 12, 10, 86, 5), hose(s), sw=2.2, sketch=False)
    for y in range(20, 94, 8):
        s.add(f'<ellipse cx="25" cy="{y}" rx="6" ry="2" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".6"/>')
    shape(s, rrect(15, 92, 20, 9, 3), BRASS, sw=2, sketch=False)
    shape(s, [(17, 100), (10, 112), (13, 124), (20, 126), (17, 114), (22, 104)], "#5f6a64", sw=2, sketch=False)
    shape(s, [(33, 100), (40, 112), (37, 124), (30, 126), (33, 114), (28, 104)], "#5f6a64", sw=2, sketch=False)
    circle(s, 25, 12, 11, s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), INK, 2.2)
    s.save("robot_arm")

    # cuerpo: 170x160, cadera (centro inferior) en (85,152)
    s = Svg(170, 160, seed=32)
    shape(s, rrect(2, 40, 28, 84, 12), s.lin([(0, "#2f4c4c"), (.5, "#6f9c95"), (1, "#24403f")], 0, 0, 1, 0), sw=2.5)
    shape(s, rrect(68, 0, 34, 16, 5), "#3a3326", sw=2.5, sketch=False)
    shape(s, rrect(16, 8, 138, 146, 40), body_grad(s), sw=3.5)
    s.add(f'<ellipse cx="50" cy="110" rx="26" ry="20" fill="{rst(s)}"/>')
    s.add(f'<ellipse cx="128" cy="46" rx="16" ry="12" fill="{rst(s)}"/>')
    for y in (34, 118):
        shape(s, rrect(17, y, 136, 13, 4), s.lin([(0, BRASS_D), (.5, "#d9ad62"), (1, "#5e3f1c")], 0, 0, 1, 0),
              sw=2.5, sketch=False)
        for x in range(30, 145, 23):
            rivet(s, x, y + 6.5, 3)
    s.add(f'<path d="{donut_d(85, 80, 24, 17)}" fill="{BRASS}" fill-rule="evenodd" stroke="{INK}" stroke-width="2.5"/>')
    circle(s, 85, 80, 17, "#1c2b28")
    s.add(f'<path d="{arc_d(85, 80, 12, 200, 250)}" fill="none" stroke="#fff" stroke-width="3" opacity=".5" stroke-linecap="round"/>')
    line(s, [(110, 56), (134, 56), (134, 104), (110, 104), (110, 56)], INK, 1.8, .55)
    for x, y in [(114, 60), (130, 60), (114, 100), (130, 100)]:
        circle(s, x, y, 1.8, INK)
    s.save("robot_body")

    # cabeza: 220x280, cuello en (110,272); todo desplazado 40px hacia abajo
    s = Svg(220, 280, seed=33)
    s.add('<g transform="translate(0 40)">')
    shape(s, ellipse(110, 222, 64, 14), s.lin([(0, "#e0b66a"), (1, BRASS_D)]), sw=3)
    for ex in (44, 176):
        shape(s, ellipse(ex, 150, 14, 14), s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), sw=2.5)
        circle(s, ex, 150, 4, INK)
    shape(s, rrect(48, 72, 124, 145, 46),
          s.lin([(0, "#7a4628"), (.3, "#d0a066"), (.5, "#ecc88c"), (.75, "#b8824a"), (1, "#6a3a22")], 0, 0, 1, 0),
          sw=3.5)
    s.add(f'<ellipse cx="146" cy="186" rx="18" ry="14" fill="{rst(s)}"/>')
    line(s, [(56, 108), (164, 108)], INK, 2, .45)
    for x in range(66, 160, 22):
        rivet(s, x, 100, 3)
    line(s, [(64, 124), (72, 120)], INK, 1.5, .4)
    line(s, [(150, 168), (158, 172)], INK, 1.5, .4)
    shape(s, rrect(88, 182, 44, 18, 7), "#2a1d15", sw=2.5, sketch=False)
    for x in range(96, 128, 8):
        line(s, [(x, 186), (x, 196)], "#9a7a4a", 2.5)
    s.add('</g>')
    s.save("robot_head")

    # ojos (120x64, centrados) y pupilas
    s = Svg(120, 64, seed=34)
    for cx in (32, 88):
        circle(s, cx, 32, 29, s.lin([(0, "#e0b66a"), (1, BRASS_D)]), INK, 2.5)
        circle(s, cx, 32, 23, s.rad([(0, "#ffffff"), (.8, "#f2ead6"), (1, "#cbbf9f")]), INK, 2.5)
    s.save("robot_eyes")
    s = Svg(120, 64, seed=35)
    for cx in (32, 88):
        circle(s, cx, 33, 10, "#1d1410")
        circle(s, cx + 4, 29, 3.5, "#ffffff")
    s.save("robot_pupils")

    # casco de cristal + antena (mismo lienzo y pivote que la cabeza)
    s = Svg(220, 280, seed=36)
    line(s, [(110, 66), (104, 58), (116, 50), (104, 42), (116, 34), (110, 26)], "#3d3a30", 3, amp=.3)
    circle(s, 110, 18, 9, s.rad([(0, "#ff9a7a"), (.6, "#e2553a"), (1, "#8a2a18")], fx=.35, fy=.3), INK, 2)
    s.add('<g transform="translate(0 40)">')
    shape(s, rrect(100, 20, 20, 12, 4), BRASS, sw=2, sketch=False)
    s.add(f'<circle cx="110" cy="128" r="102" fill="{s.rad([(0, "#bfe6dd", .06), (.85, "#8fc9bd", .14), (1, "#d9f0ea", .38)])}"/>')
    shape(s, ellipse(110, 128, 102, 102), "none", INK, 2.5, .6)
    s.add(f'<path d="{arc_d(110, 128, 84, 200, 248)}" fill="none" stroke="#fff" stroke-width="9" opacity=".55" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(110, 128, 84, 255, 263)}" fill="none" stroke="#fff" stroke-width="9" opacity=".45" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(110, 128, 90, 10, 50)}" fill="none" stroke="#fff" stroke-width="4" opacity=".25" stroke-linecap="round"/>')
    s.add('</g>')
    s.save("robot_helmet")


# ------------------------------------------------------------- interfaz y fx
def misc():
    s = Svg(64, 64)
    s.add(f'<circle cx="32" cy="32" r="32" fill="{s.rad([(0, "#fff", 1), (.4, "#fff", .5), (1, "#fff", 0)])}"/>')
    s.save("soft")

    s = Svg(48, 48)
    s.add(f'<circle cx="24" cy="24" r="22" fill="{s.rad([(0, "#fff", .6), (1, "#fff", 0)])}"/>')
    s.add(f'<path d="{poly_d(star4(24, 24, 22, .22))}" fill="#ffffff"/>')
    s.add(f'<path d="{poly_d(star4(24, 24, 10, .3))}" fill="#fff8d8"/>')
    s.save("spark")

    s = Svg(120, 120)
    s.add('<circle cx="60" cy="60" r="50" fill="none" stroke="#ead9b0" stroke-width="6" opacity=".9"/>')
    s.save("ring")

    s = Svg(320, 60)
    s.add(f'<path d="M0,29 L282,16 L282,44 L0,31Z" fill="{s.lin([(0, "#fff", 0), (1, "#e8fbff", .85)], 0, 0, 1, 0)}"/>')
    s.add(f'<circle cx="290" cy="30" r="26" fill="{s.rad([(0, "#fff", .8), (1, "#bdf4ff", 0)])}"/>')
    s.add('<circle cx="290" cy="30" r="9" fill="#ffffff"/>')
    s.save("comet")

    s = Svg(1920, 1080)
    s.add(f'<rect width="1920" height="1080" fill="{s.rad([(0, "#000", 0), (.62, "#000", 0), (1, "#120a05", .62)], cx=.5, cy=.45, r=.72)}"/>')
    s.save("vignette")

    # bocadillo de pensamiento: 230x200
    s = Svg(230, 200, seed=40)
    lumps = [(115, 80, 62), (60, 90, 44), (170, 88, 46), (85, 48, 40), (148, 46, 42), (115, 118, 40)]
    for x, y, r in lumps:
        circle(s, x, y, r, INK)
    for x, y, r in lumps:
        circle(s, x, y, r - 4, "#f6ecd2")
    for x, y, r in [(52, 160, 14), (30, 184, 9)]:
        circle(s, x, y, r, "#f6ecd2", INK, 3.5)
    s.save("bubble")

    # hueco del inventario
    s = Svg(150, 150, seed=41)
    circle(s, 75, 75, 54, s.rad([(0, "#2c4a47", .85), (1, "#101a19", .9)]))
    s.add(f'<path d="{donut_d(75, 75, 66, 54)}" fill="{s.lin([(0, "#e8c07a"), (1, "#5e3f1c")], 0, 0, 1, 1)}" '
          f'fill-rule="evenodd"/>')
    shape(s, ellipse(75, 75, 66, 66), "none", INK, 3.5)
    shape(s, ellipse(75, 75, 54, 54), "none", INK, 3)
    for i in range(8):
        a = 2 * math.pi * i / 8
        rivet(s, 75 + 60 * math.cos(a), 75 + 60 * math.sin(a), 3.2)
    s.add(f'<path d="{arc_d(75, 75, 44, 200, 250)}" fill="none" stroke="#fff" stroke-width="5" opacity=".3" stroke-linecap="round"/>')
    s.save("slot")

    # cursores
    arrow = [(6, 4), (6, 46), (17, 36), (25, 54), (33, 50), (25, 33), (40, 33)]
    for name, fill in (("cursor", "#f3e6c4"), ("cursor_hover", "#ffd66b")):
        s = Svg(64, 64, seed=42)
        s.add(f'<path d="{poly_d([(x + 2, y + 3) for x, y in arrow])}" fill="#000" opacity=".35"/>')
        s.add(f'<path d="{poly_d(arrow)}" fill="{fill}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
        if name == "cursor_hover":
            for x, y, r in [(50, 12, 9), (56, 30, 5), (40, 6, 4)]:
                s.add(f'<path d="{poly_d(star4(x, y, r))}" fill="#fff4b8" stroke="{INK}" stroke-width="1.2"/>')
        s.save(name)

    # primer plano (siluetas oscuras en las esquinas)
    s = Svg(260, 260, seed=43)
    dark = s.lin([(0, "#1d150f"), (.35, "#3b2c1f"), (.5, "#4e3a27"), (1, "#140e09")])
    s.add(f'<path d="M-10,110 L120,110 Q190,110 190,180 L190,270 L120,270 L120,190 Q120,180 110,180 L-10,180Z" '
          f'fill="{dark}" stroke="#0d0906" stroke-width="4"/>')
    s.add('<path d="M-10,116 L120,116 Q182,116 183,178" fill="none" stroke="#d6ad6b" stroke-width="3" opacity=".35"/>')
    shape(s, rrect(60, 100, 22, 90, 4), "#2c2116", "#0d0906", 3, sketch=False)
    shape(s, rrect(110, 200, 90, 20, 4), "#2c2116", "#0d0906", 3, sketch=False)
    s.save("fg_left")
    s = Svg(300, 260, seed=44)
    shape(s, rrect(90, 120, 230, 160, 6), s.lin([(0, "#3e2d1e"), (1, "#1a120c")]), "#0d0906", 4)
    line(s, [(100, 130), (310, 270)], "#0d0906", 5, .8)
    line(s, [(310, 130), (100, 270)], "#0d0906", 5, .8)
    line(s, [(96, 126), (310, 126)], "#d6ad6b", 2.5, .3)
    for r in (46, 34, 22):
        s.add(f'<ellipse cx="70" cy="232" rx="{r + 14}" ry="{r * .45:.0f}" fill="none" stroke="#120c08" stroke-width="9"/>')
    s.add('<ellipse cx="70" cy="226" rx="60" ry="20" fill="none" stroke="#6b3a24" stroke-width="3" opacity=".5"/>')
    s.save("fg_right")


if __name__ == "__main__":
    space(); planet(); wall()
    porthole("porthole_big", BIG_PORT[2], 45, 16, 6)
    porthole("porthole_small", SMALL_PORT[2], 26, 10, 7)
    pipe(); needle(); bulb(); patch(); wrench()
    console(); btn(); screens()
    lamp(); jar(); alien(); robot(); misc()
    print("Arte generado en", os.path.normpath(OUT))
