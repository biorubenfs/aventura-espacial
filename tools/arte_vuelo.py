"""Arte del simulador de vuelo (P2E1): cabina en primera persona, peligros, estación de servicio,
indicadores y juguetes del panel.

Geometría compartida con scripts/parte2/vuelo.gd (constantes WINDOW_* y posiciones del panel en
la escena): la ventana va de (110, 60) a (1810, 700) y el panel empieza en y = 700.
"""
import math

from arte_base import *  # noqa: F401,F403

WIN = (110, 60, 1700, 640, 90)  # x, y, ancho, alto, radio de las esquinas de arriba
DASH_Y = 700

# Posiciones del panel (centros); deben coincidir con scenes/parte2/vuelo.tscn
GAUGE = (250, 900)
BOWL = (500, 935)
RADAR = (730, 905)
ROUTE = (960, 778)
STICK = (960, 985)
BUTTONS = [(1290, 905), (1395, 905), (1500, 905)]
LEVER = (1610, 975)
HORN = (1840, 880)


def _window_pts():
    x, y, w, h, r = WIN
    pts = []
    # esquinas de arriba redondeadas, abajo recto (lo tapa el panel)
    for k in range(7):
        a = math.radians(180 + k * 15)
        pts.append((x + r + r * math.cos(a), y + r + r * math.sin(a)))
    for k in range(7):
        a = math.radians(270 + k * 15)
        pts.append((x + w - r + r * math.cos(a), y + r + r * math.sin(a)))
    pts += [(x + w, y + h + 30), (x, y + h + 30)]
    return pts


def cabina():
    s = Svg(1920, 1080, seed=201)
    rng = s.rng
    # marco: todo menos la ventana (evenodd)
    outer = poly_d([(0, 0), (1920, 0), (1920, 1080), (0, 1080)])
    inner = smooth(wobble(_window_pts(), rng, 1.2, 16))
    frame = s.lin([(0, "#3c5a58"), (.5, "#2f4c4c"), (1, "#1d3131")])
    s.add(f'<path d="{outer} {inner}" fill-rule="evenodd" fill="{frame}"/>')
    # chapas del marco con remaches
    for x0 in range(0, 1920, 240):
        line(s, [(x0 + 120, 0), (x0 + 120, 56)], INK, 2, .5)
    for yy in range(140, 700, 120):
        line(s, [(0, yy), (106, yy)], INK, 2, .5)
        line(s, [(1814, yy), (1920, yy)], INK, 2, .5)
    for x0 in range(40, 1920, 80):
        rivet(s, x0, 26, 4)
    for yy in range(90, 700, 70):
        rivet(s, 55, yy, 4)
        rivet(s, 1865, yy, 4)
    # manchas de óxido
    for _ in range(14):
        x, y = rng.choice([(rng.uniform(0, 100), rng.uniform(60, 700)), (rng.uniform(1820, 1920), rng.uniform(60, 700)),
                           (rng.uniform(100, 1800), rng.uniform(0, 50))])
        g = s.rad([(0, RUST, .5), (1, RUST, 0)])
        s.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rng.uniform(14, 36):.0f}" ry="{rng.uniform(8, 20):.0f}" '
              f'fill="{g}"/>')
    # borde de latón de la ventana
    shape(s, _window_pts(), "none", BRASS_D, 16, 1, amp=1.0, sketch=False)
    shape(s, _window_pts(), "none", BRASS, 9, 1, amp=1.0, sketch=False)
    shape(s, _window_pts(), "none", INK, 3, .8, amp=1.0, sketch=False)
    x, y, w, h, r = WIN
    for k in range(14):
        rivet(s, x + 70 + k * (w - 140) / 13, y - 2, 5)
    # reflejos del cristal (muy suaves)
    for (x0, y0, x1, y1, wdt, op) in [(260, 640, 560, 90, 60, .05), (380, 640, 640, 150, 22, .06),
                                      (1500, 640, 1700, 220, 40, .04)]:
        s.add(f'<path d="M{x0},{y0} L{x1},{y1}" stroke="#eaf4f0" stroke-width="{wdt}" opacity="{op}" '
              f'stroke-linecap="round"/>')

    # --------------------------------------------------------- panel de mandos
    top = []
    for i in range(41):
        xx = i * 48
        top.append((xx, DASH_Y + 26 - 40 * math.sin(math.pi * xx / 1920)))
    dash = top + [(1920, 1080), (0, 1080)]
    shape(s, dash, s.lin([(0, "#8a7a4e"), (.12, "#7d6f47"), (.5, "#5d5236"), (1, "#3a3122")]), INK, 4)
    # moldura de latón del borde
    line(s, top, BRASS, 12, 1, amp=.6)
    line(s, [(p[0], p[1] - 3) for p in top], "#e0b66a", 3, .7, amp=.6)
    line(s, [(p[0], p[1] + 7) for p in top], INK, 3, .8, amp=.6)
    # chapas y remaches del panel
    for x0 in (380, 860, 1060, 1180, 1580):
        line(s, [(x0, DASH_Y + 40), (x0 + rng.uniform(-6, 6), 1080)], INK, 2.5, .45)
    for x0 in range(30, 1920, 95):
        rivet(s, x0, DASH_Y + 50 - 40 * math.sin(math.pi * x0 / 1920) + 14, 4)
    for _ in range(18):
        xx, yy = rng.uniform(20, 1900), rng.uniform(760, 1070)
        g = s.rad([(0, rng.choice([RUST, "#2a2116"]), .45), (1, RUST, 0)])
        s.add(f'<ellipse cx="{xx:.0f}" cy="{yy:.0f}" rx="{rng.uniform(15, 45):.0f}" ry="{rng.uniform(8, 22):.0f}" '
              f'fill="{g}"/>')
    # bisel del indicador de combustible
    cx, cy = GAUGE
    shape(s, ellipse(cx, cy + 6, 132, 132), "#1a130d", None, op=.4)
    shape(s, ellipse(cx, cy, 128, 128), s.rad([(0, BRASS), (.8, BRASS_D), (1, "#5a3f18")], fx=.35, fy=.3), INK, 4)
    # repisa de la pecera
    bx, by = BOWL
    shape(s, rrect(bx - 95, by + 58, 190, 34, 10), s.lin([(0, BRASS), (1, BRASS_D)]), INK, 3)
    # caja del radar
    rx, ry = RADAR
    shape(s, rrect(rx - 118, ry - 118, 236, 236, 34), s.lin([(0, TEAL), (1, TEAL_D)]), INK, 4)
    for dx, dy in [(-100, -100), (100, -100), (-100, 100), (100, 100)]:
        rivet(s, rx + dx, ry + dy, 4.5)
    # base de la palanca de mando (joystick)
    sx, sy = STICK
    shape(s, ellipse(sx, sy + 40, 120, 42), s.rad([(0, "#4a4030"), (1, "#221a12")]), INK, 4)
    shape(s, ellipse(sx, sy + 36, 70, 22), "#15100b", INK, 2.5)
    # placa de los botones
    shape(s, rrect(1222, 840, 346, 130, 26), s.lin([(0, "#6b5d3e"), (1, "#3e3424")]), INK, 3.5)
    for bx2, by2 in BUTTONS:
        shape(s, ellipse(bx2, by2 + 6, 52, 52), "#1d150e", INK, 3)
    # ranura de la palanca
    lx, ly = LEVER
    shape(s, rrect(lx - 26, ly - 20, 52, 90, 14), "#1d150e", INK, 3)
    shape(s, rrect(lx - 55, ly + 50, 110, 30, 10), s.lin([(0, BRASS), (1, BRASS_D)]), INK, 3)
    # soporte del claxon
    hx, hy = HORN
    shape(s, rrect(hx - 18, hy + 30, 36, 110, 8), s.lin([(0, BRASS_D), (.5, BRASS), (1, BRASS_D)], 0, 0, 1, 0), INK, 3)
    s.save("cabina")


# ------------------------------------------------------------- peligros
def _rock(s, cx, cy, r, base, dark, light, n=11, seed_amp=.22):
    rng = s.rng
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + rng.uniform(-seed_amp, seed_amp))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    shape(s, pts, s.rad([(0, light), (.6, base), (1, dark)], fx=.35, fy=.3), INK, 4, amp=2, step=18)
    for _ in range(4):
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(0, r * .55)
        cr = rng.uniform(r * .1, r * .2)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        shape(s, ellipse(x, y, cr, cr * .8), shade(base, -.25), shade(dark, -.2), 2, amp=.8)
        s.add(f'<path d="{arc_d(x, y, cr * .8, 200, 320)}" stroke="{light}" stroke-width="2.5" fill="none" '
              f'opacity=".7"/>')


def meteorito():
    s = Svg(400, 120, seed=211)
    hx, hy = 330, 60
    tail = s.lin([(0, "#e9c46a", 0), (.6, "#f0a050", .55), (1, "#fff1c4", .95)], 0, 0, 1, 0)
    s.add(f'<path d="M20,60 Q180,26 {hx},34 L{hx},86 Q180,94 20,60Z" fill="{tail}"/>')
    s.add(f'<path d="M90,60 Q200,44 {hx},48 L{hx},72 Q200,76 90,60Z" fill="#fff6dc" opacity=".55"/>')
    _rock(s, hx, hy, 34, "#8a5a3a", "#4a2a18", "#d08a52", n=9)
    s.save("meteorito")


def asteroides():
    for i, (base, dark, light, seed) in enumerate([("#8a8070", "#4c4438", "#c2b79c", 212),
                                                   ("#7d6a5a", "#3f3128", "#b8a080", 213)], 1):
        s = Svg(260, 260, seed=seed)
        _rock(s, 130, 130, 112, base, dark, light, n=13)
        s.save(f"asteroide{i}")


def basura():
    # tuerca gigante
    s = Svg(240, 240, seed=214)
    pts = [(120 + 100 * math.cos(math.radians(30 + 60 * k)), 120 + 100 * math.sin(math.radians(30 + 60 * k)))
           for k in range(6)]
    shape(s, pts, s.lin([(0, "#c8cfc8"), (.5, STEEL), (1, "#5d6660")], 0, 0, 1, 1), INK, 4)
    shape(s, ellipse(120, 120, 42, 42), "#14303e", INK, 4)
    s.add(f'<path d="{arc_d(120, 120, 56, 200, 300)}" stroke="#eef2ea" stroke-width="5" fill="none" opacity=".6"/>')
    for k in range(6):
        a = math.radians(60 * k)
        circle(s, 120 + 72 * math.cos(a), 120 + 72 * math.sin(a), 6, RUST, op=.5)
    s.save("basura_tuerca")
    # lavadora vieja
    s = Svg(240, 240, seed=215)
    shape(s, rrect(30, 20, 180, 200, 18), s.lin([(0, "#e8e0cc"), (1, "#a9a089")], 0, 0, 1, 1), INK, 4)
    shape(s, rrect(30, 20, 180, 44, 18), "#c9bfa6", INK, 3)
    for k, col in enumerate(["#c0442e", "#7fb04a", "#e9c46a"]):
        circle(s, 60 + k * 26, 42, 8, col, INK, 2)
    shape(s, ellipse(120, 140, 62, 62), s.lin([(0, BRASS), (1, BRASS_D)]), INK, 4)
    shape(s, ellipse(120, 140, 46, 46), s.rad([(0, "#7fb7c4"), (1, "#2f5a68")], fx=.35, fy=.3), INK, 3)
    s.add(f'<path d="{arc_d(120, 140, 34, 200, 290)}" stroke="#eaf4f0" stroke-width="5" fill="none" opacity=".7"/>')
    for _ in range(6):
        x, y = s.rng.uniform(40, 200), s.rng.uniform(70, 210)
        g = s.rad([(0, RUST, .55), (1, RUST, 0)])
        s.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="16" ry="10" fill="{g}"/>')
    s.save("basura_lavadora")
    # satélite viejo
    s = Svg(240, 240, seed=216)
    for x0 in (8, 160):
        shape(s, rrect(x0, 92, 72, 56, 4), s.lin([(0, "#3e6a8a"), (1, "#1d3a52")]), INK, 3)
        for k in range(1, 3):
            line(s, [(x0 + k * 24, 94), (x0 + k * 24, 146)], "#9cc4d8", 1.5, .6)
        line(s, [(x0 + 2, 120), (x0 + 70, 120)], "#9cc4d8", 1.5, .6)
    line(s, [(80, 120), (160, 120)], INK, 6)
    shape(s, ellipse(120, 120, 44, 44), s.rad([(0, "#e0b66a"), (.7, BRASS), (1, BRASS_D)], fx=.35, fy=.3), INK, 4)
    line(s, [(120, 76), (120, 34)], INK, 4)
    shape(s, ellipse(120, 30, 26, 10), "#c9bfa6", INK, 3)
    circle(s, 120, 30, 5, "#c0442e", INK, 1.5)
    s.save("basura_satelite")


def polvo():
    """Nube de polvo suave (tormenta y golpes). Sin contorno: es niebla."""
    s = Svg(256, 256, seed=217)
    rng = s.rng
    for _ in range(9):
        x, y, r = rng.uniform(70, 186), rng.uniform(80, 176), rng.uniform(40, 70)
        g = s.rad([(0, "#f3dcb4", .55), (.6, "#d9a97a", .25), (1, "#c98fa0", 0)])
        s.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{g}"/>')
    s.save("polvo")


def estacion_servicio():
    s = Svg(640, 420, seed=218)
    rng = s.rng
    # asteroide plano que sirve de base
    pts = [(40, 300), (120, 262), (300, 250), (520, 260), (610, 298), (560, 350), (380, 382), (200, 376), (80, 344)]
    shape(s, pts, s.rad([(0, "#a59a84"), (.7, "#6f6658"), (1, "#3f382e")], fx=.4, fy=.2), INK, 4, amp=2)
    for x, y, r in [(150, 330, 16), (420, 345, 12), (510, 310, 9)]:
        shape(s, ellipse(x, y, r, r * .6), "#5a5246", "#3a332a", 2)
    # edificio de la tienda
    shape(s, rrect(250, 150, 260, 110, 10), s.lin([(0, "#e8d2a0"), (1, "#b89a60")]), INK, 4)
    shape(s, rrect(232, 128, 296, 34, 12), s.lin([(0, "#c0442e"), (1, "#8a2c1e")]), INK, 4)
    for k in range(3):
        shape(s, rrect(272 + k * 70, 178, 46, 42, 8), s.rad([(0, "#2f5a68"), (1, "#14303e")]), INK, 3)
    shape(s, rrect(470, 186, 30, 74, 6), "#5e3420", INK, 3)
    # cartel: gota de combustible dentro de un círculo
    line(s, [(150, 250), (150, 120)], INK, 8)
    line(s, [(150, 250), (150, 120)], STEEL, 4)
    shape(s, ellipse(150, 92, 54, 54), s.rad([(0, "#f2d78a"), (1, "#e9c46a")]), INK, 4)
    drop = [(150, 58), (170, 92), (172, 104), (164, 118), (150, 124), (136, 118), (128, 104), (130, 92)]
    shape(s, drop, s.lin([(0, "#7fb04a"), (1, "#4e7a2c")]), INK, 3)
    # marquesina y surtidores
    shape(s, rrect(20, 182, 220, 18, 6), "#ead9b0", INK, 3)
    for x0 in (40, 214):
        line(s, [(x0, 200), (x0, 262)], INK, 7)
        line(s, [(x0, 200), (x0, 262)], STEEL, 3)
    for k, col in enumerate(["#7fb04a", "#e9c46a"]):
        x0 = 76 + k * 82
        shape(s, rrect(x0, 210, 46, 54, 8), s.lin([(0, shade(col, .2)), (1, shade(col, -.3))]), INK, 3)
        shape(s, rrect(x0 + 9, 218, 28, 16, 4), "#14303e", INK, 2)
        line(s, [(x0 + 46, 230), (x0 + 58, 236), (x0 + 56, 258)], INK, 3)
    # antenas y luces de posición
    for x0, y0 in [(300, 128), (480, 128)]:
        line(s, [(x0, y0), (x0, y0 - 40)], INK, 3)
        circle(s, x0, y0 - 44, 6, "#e9c46a", INK, 1.5)
    # anillo de amarre
    s.add(f'<ellipse cx="380" cy="300" rx="250" ry="40" fill="none" stroke="{BRASS}" stroke-width="5" opacity=".7"/>')
    for _ in range(30):
        circle(s, rng.uniform(60, 580), rng.uniform(270, 360), 1.5, "#ead9b0", op=.5)
    s.save("estacion_servicio")


# ------------------------------------------------------------- indicadores
def indicador():
    """Esfera del combustible: de rojo (vacío, a la izquierda) a verde (lleno). Sin números."""
    s = Svg(240, 240, seed=219)
    shape(s, ellipse(120, 120, 108, 108), s.rad([(0, "#f4ead0"), (1, "#d8c79c")]), INK, 4)
    for a0, a1, col in [(150, 190, "#c0442e"), (190, 300, "#e9c46a"), (300, 390, "#7fb04a")]:
        s.add(f'<path d="{arc_d(120, 120, 82, a0, a1)}" stroke="{col}" stroke-width="22" fill="none"/>')
    s.add(f'<path d="{arc_d(120, 120, 93, 150, 390)}" stroke="{INK}" stroke-width="2.5" fill="none"/>')
    s.add(f'<path d="{arc_d(120, 120, 71, 150, 390)}" stroke="{INK}" stroke-width="2.5" fill="none"/>')
    for k in range(9):
        a = math.radians(150 + k * 30)
        line(s, [(120 + 71 * math.cos(a), 120 + 71 * math.sin(a)), (120 + 60 * math.cos(a), 120 + 60 * math.sin(a))],
             INK, 3)
    # gota abajo y bidón vacío/lleno a los lados
    drop = [(120, 150), (136, 176), (137, 186), (130, 197), (120, 201), (110, 197), (103, 186), (104, 176)]
    shape(s, drop, "#7fb04a", INK, 2.5)
    s.add(f'<path d="{arc_d(120, 120, 104, 210, 290)}" stroke="#ffffff" stroke-width="5" fill="none" opacity=".4"/>')
    s.save("indicador_combustible")
    # aguja: 30×120, pivote a (15, 105)
    s = Svg(30, 120, seed=220)
    shape(s, [(15, 8), (21, 100), (15, 112), (9, 100)], "#c0442e", INK, 2.5, amp=.5)
    circle(s, 15, 105, 10, BRASS, INK, 2.5)
    s.save("aguja_combustible")


def radar():
    s = Svg(200, 200, seed=221)
    shape(s, ellipse(100, 100, 92, 92), s.rad([(0, "#2f5a68"), (1, "#0e2029")]), INK, 4)
    for r in (30, 60):
        s.add(f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#7fb7a0" stroke-width="2" opacity=".5"/>')
    line(s, [(100, 12), (100, 188)], "#7fb7a0", 2, .4)
    line(s, [(12, 100), (188, 100)], "#7fb7a0", 2, .4)
    # navecita en el centro
    shape(s, [(100, 84), (114, 112), (100, 106), (86, 112)], "#ead9b0", INK, 2.5, amp=.4)
    for x, y in [(100, 30), (100, 170), (30, 100), (170, 100)]:
        shape(s, ellipse(x, y, 17, 17), "#3a2a20", INK, 3)
    s.save("radar")
    # luz del radar (aditiva)
    s = Svg(80, 80, seed=222)
    g = s.rad([(0, "#fff1c4", 1), (.35, "#f0a050", .9), (1, "#c0442e", 0)])
    s.add(f'<circle cx="40" cy="40" r="40" fill="{g}"/>')
    s.save("luz_radar")


def ruta():
    s = Svg(460, 80, seed=223)
    shape(s, rrect(4, 8, 452, 64, 30), s.lin([(0, "#1d3a40"), (1, "#0e2029")]), INK, 3.5)
    for k in range(14):
        circle(s, 70 + k * 23, 40, 3.5, "#ead9b0", op=.7)
    # punto de partida (estrella) y estación (gota)
    s.add(f'<path d="{poly_d(star4(40, 40, 18))}" fill="#e9c46a" stroke="{INK}" stroke-width="2"/>')
    drop = [(418, 18), (432, 40), (433, 50), (426, 60), (418, 63), (410, 60), (403, 50), (404, 40)]
    shape(s, drop, "#7fb04a", INK, 2.5)
    s.save("ruta_vuelo")
    s = Svg(70, 44, seed=224)
    shape(s, [(66, 22), (46, 8), (12, 10), (4, 22), (12, 34), (46, 36)], s.lin([(0, "#ead9b0"), (1, OCHRE)]), INK, 3)
    shape(s, ellipse(44, 20, 8, 6), "#7fb7c4", INK, 2)
    s.save("navecita")


def mando():
    """Palanca de mando (joystick): 110×220, pivote en (55, 205)."""
    s = Svg(110, 220, seed=225)
    shape(s, rrect(47, 70, 16, 140, 6), s.lin([(0, "#3a3a34"), (.5, STEEL), (1, "#3a3a34")], 0, 0, 1, 0), INK, 3)
    shape(s, rrect(22, 16, 66, 74, 26), s.lin([(0, "#e07a2e"), (1, "#a2481a")], 0, 0, 1, 0), INK, 4)
    circle(s, 55, 30, 9, "#c0442e", INK, 2)
    s.add('<path d="M35,40 Q38,70 40,80" stroke="#ffd8a8" stroke-width="5" fill="none" opacity=".6"/>')
    s.save("mando")


# ------------------------------------------------------------- juguetes del panel
def botones():
    for name, col in [("boton_rojo", "#c0442e"), ("boton_verde", "#7fb04a"), ("boton_amarillo", "#e9c46a")]:
        s = Svg(100, 100, seed=226)
        shape(s, ellipse(50, 54, 42, 42), shade(col, -.45), INK, 3)
        shape(s, ellipse(50, 46, 40, 40), s.rad([(0, shade(col, .45)), (.6, col), (1, shade(col, -.3))],
                                                fx=.35, fy=.3), INK, 3.5)
        s.add(f'<path d="{arc_d(50, 46, 28, 200, 270)}" stroke="#ffffff" stroke-width="5" fill="none" opacity=".6"/>')
        s.save(name)


def palanca():
    """Palanca del panel: 70×190, pivote en (35, 175)."""
    s = Svg(70, 190, seed=227)
    shape(s, rrect(29, 40, 12, 140, 5), s.lin([(0, "#3a3a34"), (.5, STEEL), (1, "#3a3a34")], 0, 0, 1, 0), INK, 3)
    shape(s, ellipse(35, 34, 28, 28), s.rad([(0, "#9cd0dc"), (.6, TEAL), (1, TEAL_D)], fx=.35, fy=.3), INK, 4)
    circle(s, 27, 25, 7, "#ffffff", op=.5)
    s.save("palanca_panel")


def claxon():
    """Claxon de pera: 190×130, pivote en el centro de la pera (150, 65)."""
    s = Svg(190, 130, seed=228)
    shape(s, [(10, 20), (70, 50), (110, 54), (110, 76), (70, 80), (10, 110), (4, 65)],
          s.lin([(0, "#e0b66a"), (.5, BRASS), (1, BRASS_D)]), INK, 4)
    shape(s, ellipse(8, 65, 10, 44), "#3a2a20", INK, 3)
    shape(s, ellipse(150, 65, 34, 40), s.rad([(0, "#e86a5a"), (.6, "#c0442e"), (1, "#7a2418")], fx=.35, fy=.3), INK, 4)
    circle(s, 140, 50, 8, "#ffffff", op=.4)
    s.save("claxon")


def muneco():
    """Muñeco de muelle del salpicadero: 110×190, pivote en la base (55, 182)."""
    s = Svg(110, 190, seed=229)
    shape(s, ellipse(55, 178, 34, 10), s.lin([(0, BRASS), (1, BRASS_D)]), INK, 3)
    pts = []
    for i in range(60):
        t = i / 59
        pts.append((55 + 14 * math.sin(t * math.pi * 12), 172 - t * 76))
    line(s, pts, INK, 5, amp=.2, step=4)
    line(s, pts, STEEL, 2.5, amp=.2, step=4)
    # cabeza: un planetita sonriente con antenita
    shape(s, ellipse(55, 58, 40, 40), s.rad([(0, "#f2b76a"), (.6, "#d0742d"), (1, "#8a3f1c")], fx=.35, fy=.3), INK, 4)
    s.add(f'<ellipse cx="55" cy="62" rx="62" ry="12" fill="none" stroke="{BRASS}" stroke-width="5" opacity=".9"/>')
    for x in (42, 68):
        circle(s, x, 50, 6, INK)
        circle(s, x - 2, 48, 2, "#ffffff")
    s.add(f'<path d="M42,68 Q55,80 68,68" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    circle(s, 34, 64, 5, "#c98fa0", op=.7)
    circle(s, 76, 64, 5, "#c98fa0", op=.7)
    line(s, [(55, 18), (60, 6)], INK, 3)
    circle(s, 61, 5, 5, "#e9c46a", INK, 1.5)
    s.save("muneco_muelle")


def pecera():
    """Pecera de Blub: agua (detrás) y cristal (delante), 200×200 con el centro en (100, 100)."""
    s = Svg(200, 200, seed=230)
    shape(s, ellipse(100, 104, 86, 80), s.rad([(0, "#9cd0dc", .55), (1, "#2f5a68", .7)]), None)
    for _ in range(7):
        circle(s, s.rng.uniform(40, 160), s.rng.uniform(60, 170), s.rng.uniform(3, 7), "#eaf4f0", op=.5)
    s.save("pecera_agua")
    s = Svg(200, 200, seed=231)
    shape(s, ellipse(100, 104, 88, 82), "none", INK, 4.5)
    shape(s, ellipse(100, 28, 56, 12), "none", INK, 3.5)
    s.add(f'<path d="{arc_d(100, 104, 70, 200, 250)}" stroke="#ffffff" stroke-width="9" fill="none" opacity=".55" '
          f'stroke-linecap="round"/>')
    s.add(f'<path d="{arc_d(100, 104, 70, 262, 272)}" stroke="#ffffff" stroke-width="9" fill="none" opacity=".55" '
          f'stroke-linecap="round"/>')
    s.save("pecera_cristal")


# ------------------------------------------------------------- ayudas
def flecha():
    s = Svg(240, 160, seed=232)
    pts = [(14, 56), (140, 56), (140, 14), (228, 80), (140, 146), (140, 104), (14, 104)]
    shape(s, pts, s.lin([(0, "#f2a35a"), (1, "#e07a2e")]), INK, 6, amp=1)
    s.add('<path d="M30,70 L140,70" stroke="#fff1c4" stroke-width="8" opacity=".55" stroke-linecap="round"/>')
    s.save("flecha_pista")


def controles():
    """Dibujo de las flechas del teclado y de un ratón, para enseñar a pilotar sin leer."""
    s = Svg(300, 210, seed=233)
    for (x, y), a in [((110, 10), -90), ((110, 110), 90), ((10, 110), 180), ((210, 110), 0)]:
        shape(s, rrect(x, y + 6, 88, 88, 16), "#5e5240", INK, 3)
        shape(s, rrect(x, y, 88, 88, 16), s.lin([(0, "#f4ead0"), (1, "#cdbb8e")]), INK, 4)
        c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        tri = [(x + 44 + 24 * c, y + 44 + 24 * sn), (x + 44 - 16 * c - 18 * sn, y + 44 - 16 * sn + 18 * c),
               (x + 44 - 16 * c + 18 * sn, y + 44 - 16 * sn - 18 * c)]
        shape(s, tri, "#e07a2e", INK, 3, amp=.4)
    s.save("controles_teclas")
    s = Svg(140, 200, seed=234)
    shape(s, rrect(14, 30, 112, 160, 54), s.lin([(0, "#f4ead0"), (1, "#cdbb8e")]), INK, 4)
    line(s, [(70, 32), (70, 96)], INK, 3)
    line(s, [(16, 96), (124, 96)], INK, 3)
    shape(s, rrect(62, 48, 16, 34, 8), "#e07a2e", INK, 2.5)
    line(s, [(70, 30), (74, 14), (90, 6)], INK, 4)
    s.save("controles_raton")


def todo():
    cabina()
    meteorito()
    asteroides()
    basura()
    polvo()
    estacion_servicio()
    indicador()
    radar()
    ruta()
    mando()
    botones()
    palanca()
    claxon()
    muneco()
    pecera()
    flecha()
    controles()
