"""Personajes por piezas recortadas. Cada pieza documenta su pivote."""
import math

from arte_base import *  # noqa: F401,F403


# ------------------------------------------------------------------- robot
def draw_tuerca_head(s):
    """Cabeza de Tuerca en un lienzo 220x280 (cuello en (110,272))."""
    s.add('<g transform="translate(0 40)">')
    shape(s, ellipse(110, 222, 64, 14), s.lin([(0, "#e0b66a"), (1, BRASS_D)]), sw=3)
    for ex in (44, 176):
        shape(s, ellipse(ex, 150, 14, 14), s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), sw=2.5)
        circle(s, ex, 150, 4, INK)
    shape(s, rrect(48, 72, 124, 145, 46),
          s.lin([(0, "#7a4628"), (.3, "#d0a066"), (.5, "#ecc88c"), (.75, "#b8824a"), (1, "#6a3a22")], 0, 0, 1, 0),
          sw=3.5)
    s.add(f'<ellipse cx="146" cy="186" rx="18" ry="14" fill="{s.rad([(0, RUST, .6), (1, RUST, 0)])}"/>')
    line(s, [(56, 108), (164, 108)], INK, 2, .45)
    for x in range(66, 160, 22):
        rivet(s, x, 100, 3)
    line(s, [(64, 124), (72, 120)], INK, 1.5, .4)
    line(s, [(150, 168), (158, 172)], INK, 1.5, .4)
    shape(s, rrect(88, 182, 44, 18, 7), "#2a1d15", sw=2.5, sketch=False)
    for x in range(96, 128, 8):
        line(s, [(x, 186), (x, 196)], "#9a7a4a", 2.5)
    s.add('</g>')


def tuerca():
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
    s.save("pierna")

    # brazo: 50x130, hombro en (25,10)
    s = Svg(50, 130, seed=31)
    shape(s, rrect(20, 12, 10, 86, 5), hose(s), sw=2.2, sketch=False)
    for y in range(20, 94, 8):
        s.add(f'<ellipse cx="25" cy="{y}" rx="6" ry="2" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".6"/>')
    shape(s, rrect(15, 92, 20, 9, 3), BRASS, sw=2, sketch=False)
    shape(s, [(17, 100), (10, 112), (13, 124), (20, 126), (17, 114), (22, 104)], "#5f6a64", sw=2, sketch=False)
    shape(s, [(33, 100), (40, 112), (37, 124), (30, 126), (33, 114), (28, 104)], "#5f6a64", sw=2, sketch=False)
    circle(s, 25, 12, 11, s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), INK, 2.2)
    s.save("brazo")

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
    s.save("cuerpo")

    # cabeza: 220x280, cuello en (110,272); todo desplazado 40px hacia abajo
    s = Svg(220, 280, seed=33)
    draw_tuerca_head(s)
    s.save("cabeza")

    # ojos (120x64, centrados) y pupilas
    s = Svg(120, 64, seed=34)
    for cx in (32, 88):
        circle(s, cx, 32, 29, s.lin([(0, "#e0b66a"), (1, BRASS_D)]), INK, 2.5)
        circle(s, cx, 32, 23, s.rad([(0, "#ffffff"), (.8, "#f2ead6"), (1, "#cbbf9f")]), INK, 2.5)
    s.save("ojos")
    s = Svg(120, 64, seed=35)
    for cx in (32, 88):
        circle(s, cx, 33, 10, "#1d1410")
        circle(s, cx + 4, 29, 3.5, "#ffffff")
    s.save("pupilas")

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
    s.save("casco")


# ---------------------------------------------------------------------- Blub
# Lienzo 120x120, centrado. Al trazarse con draw_blub() se puede reutilizar en retratos y escenas.
SPOTS = [(32, 66, 4), (88, 58, 5), (80, 78, 3), (40, 46, 3)]  # manchas: también las de su familia (P4)


def draw_blub(s, mood="feliz"):
    sad = mood == "triste"
    for x0, x1 in [(38, 30), (60, 60), (82, 90)]:
        line(s, [(x0, 80), ((x0 + x1) / 2 + 4, 96), (x1, 110)], "#b57489", 9)
    tips = [(30, 24), (90, 24)] if sad else [(40, 14), (80, 14)]
    for (x0, y0), (x1, y1) in zip([(46, 34), (74, 34)], tips):
        line(s, [(x0, y0), (x1, y1)], INK, 2.5)
        circle(s, x1, y1, 5, "#e9c46a", INK, 1.8)
    shape(s, ellipse(60, 60, 38, 33), s.rad([(0, "#f0b3c2"), (.7, "#c98fa0"), (1, "#8f5a6c")], fx=.4, fy=.35), sw=3)
    for x, y, r in SPOTS:
        circle(s, x, y, r, "#a8667c", op=.7)
    circle(s, 60, 52, 16, "#ffffff", INK, 2.5)
    if sad:  # mira hacia arriba a la izquierda, con el párpado caído
        circle(s, 56, 47, 7, "#1d1410")
        circle(s, 59, 44, 2.5, "#ffffff")
        s.add(f'<path d="M44,50 Q60,30 76,50 Q60,42 44,50Z" fill="#d79aab" stroke="{INK}" stroke-width="2"/>')
        s.add(f'<path d="M50,80 Q60,72 70,80" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')
    else:
        circle(s, 62, 54, 7, "#1d1410")
        circle(s, 65, 51, 2.5, "#ffffff")
        circle(s, 38, 70, 6, "#f78fa7", op=.55)
        circle(s, 82, 70, 6, "#f78fa7", op=.55)
        s.add(f'<path d="M50,74 Q60,84 70,74" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')


def blub():
    for mood, name in (("feliz", "blub"), ("triste", "blub_triste")):
        s = Svg(120, 120, seed=22)
        draw_blub(s, mood)
        s.save(name)


# ---------------------------------------------------------------------- Duna
# Convenciones (coordenadas del lienzo de cada pieza):
#   pierna   64x130  pivote cadera (32,8); suela en y=126
#   cuerpo  150x150  pivote cadera, centro inferior (75,142); cuello en (75,10)
#   brazo    44x110  pivote hombro (22,10); mano en (22,96)
#   cabeza, pelo_atras, pelo_delante, casco: 240x280, pivote cuello (120,272)
#   ojos, pupilas: 120x60 centrados; en la cabeza, centro en (120,158)
#   bocas: 60x40 centradas; en la cabeza, centro en (120,202)
#   mechon   50x80   pivote arriba (25,6); en la cabeza, en (60,168) y (180,168) (el derecho en espejo)
SKIN = "#f6cfae"
HAIR = "#f0c75e"
HAIR_D = "#c9973a"
# Mono naranja de exploradora
SUIT = lambda s: s.lin([(0, "#94451f"), (.35, "#ec9459"), (.6, "#de7c40"), (1, "#86391b")], 0, 0, 1, 0)
SUIT_D = shade("#de7c40", -.1)    # bolsillos
SUIT_DD = shade("#de7c40", -.2)   # solapas


HAIR_L = "#fff0b0"


# Pelo: media melena ondulada con raya a un lado, flequillo en ola y horquilla de estrella.
# Cabe dentro del casco (círculo de radio 114 centrado en (120,150)).
def arc_pts(cx, cy, rx, ry, a0, a1, step=12):
    n = max(2, int(abs(a1 - a0) / step))
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def s_curve(x0, y0, x1, y1, amp, waves=1.0, n=8):
    """Puntos de una línea ondulada de (x0,y0) a (x1,y1)."""
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy) or 1
    nx, ny = -dy / length, dx / length
    return [(x0 + dx * t + nx * amp * math.sin(math.pi * 2 * waves * t),
             y0 + dy * t + ny * amp * math.sin(math.pi * 2 * waves * t)) for t in (i / n for i in range(n + 1))]


def hair_mass(s, pts, fill, sw=3.2):
    shape(s, pts, fill, INK, sw, amp=.9, step=12)


def hair_strand(s, pts, color=HAIR_D, sw=3.0, op=.85):
    """Mechón dibujado (línea ondulada) que da textura al pelo."""
    s.add(f'<path d="{smooth(pts, closed=False)}" fill="none" stroke="{color}" stroke-width="{sw}" '
          f'stroke-linecap="round" opacity="{op}"/>')


def hair_shine(s, pts, op=.75):
    s.add(f'<path d="{smooth(pts, closed=False)}" fill="none" stroke="{HAIR_L}" stroke-width="5" '
          f'stroke-linecap="round" opacity="{op}"/>')


def draw_duna_hair_back(s):
    pts = arc_pts(120, 150, 84, 82, 180, 360)
    pts += [(206, 160), (210, 186), (198, 206), (212, 224), (196, 234), (176, 226)]
    pts += [(150, 222), (90, 222)]
    pts += [(64, 226), (44, 234), (28, 224), (42, 206), (30, 186), (34, 160)]
    hair_mass(s, pts, shade(HAIR, -.08))
    for x, d in ((52, -1), (188, 1)):
        hair_strand(s, s_curve(x, 140, x + d * 8, 218, 6, .9))


def draw_duna_head(s):
    shape(s, rrect(106, 214, 28, 40, 8), shade(SKIN, -.08), sw=2.5, sketch=False)
    for ex in (60, 180):
        shape(s, ellipse(ex, 166, 11, 14), SKIN, sw=2.5, sketch=False)
    shape(s, ellipse(120, 160, 62, 64), s.rad([(0, "#fbe0c6"), (.7, SKIN), (1, "#e4a985")], fx=.4, fy=.35), sw=3.2)
    for cx in (86, 154):
        s.add(f'<ellipse cx="{cx}" cy="{192}" rx="12" ry="8" fill="#f28c8c" opacity=".45"/>')
    for x, y in [(92, 182), (98, 186), (88, 188), (148, 182), (142, 186), (152, 188)]:
        circle(s, x, y, 1.6, "#c98a5a", op=.8)
    s.add(f'<path d="M117,176 Q123,184 117,188" fill="none" stroke="#c9845e" stroke-width="2.5" stroke-linecap="round"/>')
    for x0, x1 in ((86, 108), (132, 154)):
        s.add(f'<path d="M{x0},136 Q{(x0 + x1) / 2},128 {x1},136" fill="none" stroke="#b8862e" '
              f'stroke-width="4" stroke-linecap="round"/>')
    shape(s, ellipse(120, 252, 66, 14), s.lin([(0, "#e0b66a"), (1, BRASS_D)]), sw=3)


def draw_duna_hair_front(s):
    top = arc_pts(120, 156, 70, 72, 186, 354)
    edge = [(188, 148), (182, 128), (166, 112), (146, 106), (128, 112), (112, 126), (100, 112), (88, 98), (74, 108),
            (62, 128), (54, 150)]
    hair_mass(s, top + edge, HAIR)
    hair_strand(s, s_curve(100, 90, 160, 104, 6, .9))
    hair_strand(s, s_curve(108, 100, 178, 124, 5, .8), HAIR_D, 2.4, .6)
    hair_shine(s, [(118, 92), (142, 90), (160, 98)])
    # horquilla de estrella (a juego con la de la antena del casco)
    s.add(f'<path d="{poly_d(star4(76, 106, 15, .42))}" fill="#e9c46a" stroke="{INK}" stroke-width="2.4" '
          f'stroke-linejoin="round" transform="rotate(-15 76 106)"/>')
    circle(s, 76, 106, 4, "#c0442e", INK, 1.5)


def draw_duna_lock(s, length=58, width=12, waves=.9):
    """Mechón ondulado que cuelga del pivote (25,6) y se balancea al andar."""
    n = 12
    left, right = [], []
    for i in range(n + 1):
        t = i / n
        y = 6 + length * t
        cx = 25 + 7 * math.sin(math.pi * 2 * waves * t)
        w = width * (1 - .55 * t) + 2
        left.append((cx - w, y))
        right.append((cx + w, y))
    hair_mass(s, left + right[::-1], HAIR, 2.8)
    mid = [((a[0] + b[0]) / 2 + 3, a[1]) for a, b in zip(left, right)]
    hair_strand(s, mid[1:-2], HAIR_D, 2.4)


def draw_duna_eyes(s, ox=0, oy=0):
    for cx in (38, 82):
        s.add(f'<ellipse cx="{cx + ox}" cy="{30 + oy}" rx="14" ry="16" fill="#ffffff" stroke="{INK}" stroke-width="2.6"/>')


def draw_duna_pupils(s, ox=0, oy=0):
    for cx in (38, 82):
        circle(s, cx + 2 + ox, 32 + oy, 9, "#4f8fb3")
        circle(s, cx + 2 + ox, 32 + oy, 4.5, "#1d1410")
        circle(s, cx + 5 + ox, 28 + oy, 2.6, "#ffffff")


def draw_duna_mouth(s, kind, ox=0, oy=0):
    if kind == "cerrada":
        s.add(f'<path d="M{18 + ox},{16 + oy} Q{30 + ox},{28 + oy} {42 + ox},{16 + oy}" fill="none" stroke="{INK}" '
              f'stroke-width="3" stroke-linecap="round"/>')
    elif kind == "abierta":
        s.add(f'<path d="M{16 + ox},{13 + oy} Q{30 + ox},{36 + oy} {44 + ox},{13 + oy}Z" fill="#8a2a2a" '
              f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
        s.add(f'<ellipse cx="{30 + ox}" cy="{24 + oy}" rx="7" ry="4" fill="#e77f86"/>')
    else:  # "o"
        s.add(f'<ellipse cx="{30 + ox}" cy="{20 + oy}" rx="7" ry="9" fill="#8a2a2a" stroke="{INK}" stroke-width="2.6"/>')


def draw_duna_helmet(s):
    line(s, [(120, 36), (120, 12)], "#3d3a30", 3, amp=.3)
    s.add(f'<path d="{poly_d(star4(120, 10, 11, .4))}" fill="#e9c46a" stroke="{INK}" stroke-width="1.8"/>')
    shape(s, rrect(110, 30, 20, 10, 4), BRASS, sw=2, sketch=False)
    s.add(f'<circle cx="120" cy="150" r="114" fill="{s.rad([(0, "#bfe6dd", .04), (.85, "#8fc9bd", .12), (1, "#d9f0ea", .34)])}"/>')
    shape(s, ellipse(120, 150, 114, 114), "none", INK, 2.5, .6)
    s.add(f'<path d="{arc_d(120, 150, 94, 200, 248)}" fill="none" stroke="#fff" stroke-width="9" opacity=".5" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(120, 150, 94, 255, 263)}" fill="none" stroke="#fff" stroke-width="9" opacity=".4" stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(120, 150, 100, 10, 50)}" fill="none" stroke="#fff" stroke-width="4" opacity=".22" stroke-linecap="round"/>')


def fold(s, pts, op=.38, sw=1.7):
    """Arruga de tela."""
    line(s, pts, INK, sw, op, amp=.3, step=10)


def star5(cx, cy, r, k=.45):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * k
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def air_hose(s, pts):
    """Tubo flexible de aire con anillos."""
    d = smooth(pts, closed=False)
    s.add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    s.add(f'<path d="{d}" fill="none" stroke="#3d3a30" stroke-width="5.5" stroke-linecap="round"/>')
    s.add(f'<path d="{d}" fill="none" stroke="#b8b49a" stroke-width="5.5" stroke-dasharray="1.6 3.4" opacity=".7"/>')


def suit_pocket(s, x, y, w, h):
    """Bolsillo con solapa y botón de latón."""
    shape(s, rrect(x, y, w, h, 4), SUIT_D, sw=1.8, sketch=False)
    shape(s, rrect(x - 1, y - 2, w + 2, 9, 3), SUIT_DD, sw=1.6, sketch=False)
    circle(s, x + w / 2, y + 3, 1.9, BRASS)


def duna():
    # Mono naranja de exploradora: tela con cremallera, bolsillos y cinturón de herramientas.
    # pierna
    s = Svg(64, 130, seed=50)
    shape(s, [(12, 2), (52, 2), (54, 30), (52, 60), (51, 84), (13, 84), (12, 60), (10, 30)], SUIT(s), sw=2.6)
    suit_pocket(s, 30, 32, 22, 24)
    fold(s, [(14, 62), (24, 66), (34, 63)])
    shape(s, rrect(10, 72, 44, 13, 5), CREAM, sw=2.2, sketch=False)
    line(s, [(12, 78), (52, 78)], INK, 1.2, .35)
    shape(s, rrect(11, 84, 48, 38, 14), s.lin([(0, "#5b8580"), (1, "#2a4442")]), sw=2.8)
    for y in (90, 97, 104):
        line(s, [(26, y), (40, y + 4)], CREAM, 1.8)
        line(s, [(40, y), (26, y + 4)], CREAM, 1.8)
    shape(s, rrect(8, 114, 54, 12, 5), "#24190f", sw=2.4, sketch=False)
    s.add('<ellipse cx="48" cy="96" rx="7" ry="4" fill="#ead9b0" opacity=".35"/>')
    s.save("pierna")

    # brazo
    s = Svg(44, 110, seed=51)
    shape(s, [(9, 6), (22, -1), (35, 6), (37, 40), (34, 76), (10, 76), (8, 40)], SUIT(s), sw=2.4)
    circle(s, 23, 24, 8, CREAM, INK, 1.8)
    s.add(f'<path d="{poly_d(star5(23, 24.5, 5.5))}" fill="#c0442e"/>')
    fold(s, [(11, 46), (22, 50), (33, 45)])
    shape(s, rrect(8, 68, 28, 13, 5), CREAM, sw=2.2, sketch=False)
    line(s, [(10, 74), (34, 74)], INK, 1.2, .35)
    shape(s, ellipse(31, 94, 5, 7, rot=-25), "#6e4524", sw=2, sketch=False)
    shape(s, ellipse(22, 96, 11.5, 12.5), s.rad([(0, "#c08a55"), (1, "#6e4524")], fx=.4, fy=.35), sw=2.4,
          sketch=False)
    s.save("brazo")

    # cuerpo
    s = Svg(150, 150, seed=52)
    air_hose(s, [(19, 26), (20, 10), (36, 4), (50, 16)])
    shape(s, rrect(5, 24, 28, 92, 14), s.lin([(0, "#2f4c4c"), (.5, "#7fb0a8"), (1, "#24403f")], 0, 0, 1, 0), sw=2.6)
    for y in (44, 92):
        shape(s, rrect(5, y, 28, 7, 2), BRASS, sw=1.6, sketch=False)
    shape(s, [(30, 16), (75, 9), (120, 16), (131, 52), (129, 104), (126, 141), (24, 141), (21, 104), (19, 52)],
          SUIT(s), sw=3.2)
    shape(s, [(46, 14), (75, 22), (60, 36)], CREAM, sw=2, sketch=False)
    shape(s, [(104, 14), (75, 22), (90, 36)], CREAM, sw=2, sketch=False)
    line(s, [(75, 24), (75, 102)], INK, 2.2, .8)
    for y in range(28, 100, 5):
        line(s, [(72.5, y), (77.5, y)], BRASS_D, 1.4, .9)
    shape(s, rrect(71, 36, 8, 11, 2), BRASS, sw=1.4, sketch=False)
    for x in (38, 88):
        suit_pocket(s, x, 46, 24, 24)
    s.add(f'<path d="{poly_d(star5(50, 61, 6))}" fill="#e9c46a" stroke="{INK}" stroke-width="1"/>')
    fold(s, [(30, 80), (40, 88)], .3)
    fold(s, [(120, 80), (110, 88)], .3)
    shape(s, rrect(20, 102, 110, 14, 5), "#6a4223", sw=2.4, sketch=False)
    shape(s, rrect(30, 108, 18, 20, 4), OCHRE, sw=1.8, sketch=False)
    line(s, [(30, 114), (48, 114)], INK, 1.2, .5)
    shape(s, rrect(98, 108, 15, 18, 4), OCHRE, sw=1.8, sketch=False)
    shape(s, rrect(67, 101, 16, 16, 3), BRASS, sw=2, sketch=False)
    fold(s, [(60, 130), (66, 138)], .3)
    shape(s, ellipse(75, 13, 40, 9), s.lin([(0, "#e0b66a"), (1, BRASS_D)]), sw=2.6)
    s.save("cuerpo")

    for name, fn in (("pelo_atras", draw_duna_hair_back), ("cabeza", draw_duna_head),
                     ("pelo_delante", draw_duna_hair_front), ("casco", draw_duna_helmet)):
        s = Svg(240, 280, seed=53)
        fn(s)
        s.save(name)
    s = Svg(120, 60)
    draw_duna_eyes(s)
    s.save("ojos")
    s = Svg(120, 60)
    draw_duna_pupils(s)
    s.save("pupilas")
    for kind in ("cerrada", "abierta", "o"):
        s = Svg(60, 40)
        draw_duna_mouth(s, kind)
        s.save("boca_" + kind)
    s = Svg(50, 80, seed=54)
    draw_duna_lock(s)
    s.save("mechon")


def portrait_frame(s, size):
    c = size / 2
    s.add(f'<circle cx="{c}" cy="{c}" r="{c - 8}" fill="{s.rad([(0, "#4f7d78"), (1, "#22383a")])}"/>')
    return s.clip(f'<circle cx="{c}" cy="{c}" r="{c - 9}"/>')


def portrait_ring(s, size):
    c = size / 2
    s.add(f'<path d="{donut_d(c, c, c - 2, c - 10)}" fill="{s.lin([(0, "#e8c07a"), (1, "#5e3f1c")], 0, 0, 1, 1)}" '
          f'fill-rule="evenodd" stroke="{INK}" stroke-width="2.5"/>')


def portraits():
    size = 150
    s = Svg(size, size, seed=60)
    cp = portrait_frame(s, size)
    s.add(f'<g clip-path="{cp}"><g transform="translate(13 2) scale(.52)">')
    draw_duna_hair_back(s)
    draw_duna_head(s)
    s.add('<g transform="translate(60 128)">')
    draw_duna_eyes(s)
    draw_duna_pupils(s)
    s.add('</g><g transform="translate(90 182)">')
    draw_duna_mouth(s, "cerrada")
    s.add('</g>')
    draw_duna_hair_front(s)
    s.add('</g></g>')
    portrait_ring(s, size)
    s.save("retrato_duna")
    s = Svg(size, size, seed=61)
    cp = portrait_frame(s, size)
    s.add(f'<g clip-path="{cp}"><g transform="translate(15 22) scale(1.0)">')
    draw_blub(s)
    s.add('</g></g>')
    portrait_ring(s, size)
    s.save("retrato_blub")
    s = Svg(size, size, seed=62)
    cp = portrait_frame(s, size)
    s.add(f'<g clip-path="{cp}"><g transform="translate(-19 -76) scale(.85)">')
    draw_tuerca_head(s)
    s.add('<g transform="translate(50 148)">')
    for cx in (32, 88):
        circle(s, cx, 32, 29, s.lin([(0, "#e0b66a"), (1, BRASS_D)]), INK, 2.5)
        circle(s, cx, 32, 23, "#f7f0dd", INK, 2.5)
        circle(s, cx + 3, 33, 10, "#1d1410")
        circle(s, cx + 7, 29, 3.5, "#ffffff")
    s.add('</g></g></g>')
    portrait_ring(s, size)
    s.save("retrato_tuerca")
