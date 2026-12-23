"""Utilidades comunes de los generadores de arte: paleta, SVG y trazo a mano."""
import math
import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "art")
FOLDER = ""  # subcarpeta actual de assets/art (la fija generar_arte.py)


def set_folder(folder):
    global FOLDER
    FOLDER = folder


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
        d = os.path.join(OUT, FOLDER)
        os.makedirs(d, exist_ok=True)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}"><defs>{"".join(self.defs)}</defs>'
               f'{"".join(self.body)}</svg>')
        with open(os.path.join(d, name + ".svg"), "w") as f:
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
