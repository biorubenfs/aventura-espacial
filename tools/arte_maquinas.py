"""Arte de P1E2, la sala de máquinas.

Posiciones en el mundo (1920x1080) que usa scenes/parte1/maquinas.tscn:
  pared_maquinas, tuberias_fondo   centro (960, 540)
  puerta_puente      centro (160, 600)
  caldera            base   (470, 868)  lienzo 300x560, origen (150, 556); ventanilla del fuego local (0, -150)
  gato / gato_cola   base   (700, 900)  lienzo 220x170, origen (110, 166); cola pivote local (-78, -40)
  estanteria         base   (900, 872)  lienzo 260x420, origen (130, 416); baldas a y local -300 y -170
  aceitera           sobre la balda alta (840, 572)
  pilas              balda media: grande (880, 702), pequeña (940, 702), mediana (995, 702) (origen abajo)
  caja / caja_tapa   base   (1090, 905) lienzo 200x120, origen (100, 116); tapa pivote local (-96, -104)
  panel_botones      centro (1100, 520)
  tuberia (P1)       esquina (1150, 70) -> tubo en x=1300, fuga en y=650, volante en (1300, 470)
  motor              base   (1580, 872) lienzo 460x500, origen (230, 496)
                     huecos (centro inferior, local): (-110, -150) pequeña, (-10, -150) mediana, (105, -150) grande
                     volante_motor local (150, -380)
  pasillo            base   (1850, 868) lienzo 240x540, origen (120, 536)
"""
import math

from arte_base import *  # noqa: F401,F403
from arte_nave import gauge_small

# tamaños de las pilas (ancho, alto): pequeña, mediana, grande
PILAS = {"pequena": (44, 70, "#6f9f45"), "mediana": (56, 96, "#d9a43a"), "grande": (70, 124, "#c0442e")}


def tuberias_fondo():
    """Tuberías, depósitos y relojes sobre la pared (lienzo transparente)."""
    s = Svg(1920, 1080, seed=80)
    copper = cyl_y(s, "#4a2a18", "#a8603a", "#e0a070")
    green = cyl_y(s, "#24403f", TEAL, "#8db3a8")
    # dos tubos horizontales a lo largo de la pared
    for y, h, fill in [(170, 40, copper), (240, 26, green)]:
        shape(s, rrect(-10, y, 1940, h, h / 2), fill, sw=3, amp=.8)
        for x in range(90, 1920, 330):
            shape(s, rrect(x - 9, y - 6, 18, h + 12, 4), s.lin([(0, "#e0b66a"), (1, BRASS_D)], 0, 0, 1, 0), sw=2.2)
    # bajantes
    for x, y0, y1 in [(300, 210, 780), (1500, 266, 520), (1760, 210, 780)]:
        shape(s, rrect(x - 14, y0, 28, y1 - y0, 8), cyl_x(s, "#4a2a18", "#a8603a", "#e0a070"), sw=2.5, amp=.8)
        for yy in range(y0 + 60, y1, 160):
            shape(s, rrect(x - 20, yy, 40, 12, 4), BRASS, sw=2)
    # depósito redondo en la pared
    shape(s, ellipse(1500, 600, 90, 90), s.rad([(0, "#c88a5a"), (.7, "#7a4428"), (1, "#3e2010")], fx=.35, fy=.3), sw=3)
    for a in range(0, 360, 30):
        rivet(s, 1500 + 76 * math.cos(math.radians(a)), 600 + 76 * math.sin(math.radians(a)), 3.5)
    gauge_small(s, 1500, 600, 30)
    # relojes sueltos
    for x, y, r in [(640, 330, 24), (700, 360, 16), (1180, 330, 20)]:
        gauge_small(s, x, y, r)
    # sombras de vapor viejo en el techo
    s.add(f'<ellipse cx="1300" cy="110" rx="260" ry="60" fill="{s.rad([(0, "#000", .25), (1, "#000", 0)])}"/>')
    s.save("tuberias_fondo")


def caldera():
    s = Svg(300, 560, seed=81)
    body = cyl_x(s, "#3e2010", "#9a5a34", "#e0a070")
    # chimenea
    shape(s, rrect(120, 0, 60, 120, 10), cyl_x(s, "#2a2018", "#6a5a48", "#a89880"), sw=3)
    shape(s, rrect(110, 0, 80, 18, 6), BRASS, sw=2.5)
    # cuerpo con tapa redonda
    pts = rrect(20, 90, 260, 450, 120)
    shape(s, pts, body, sw=4)
    for y in (190, 330, 470):
        line(s, [(26, y), (274, y)], INK, 2.5, .6)
        for x in range(44, 270, 34):
            rivet(s, x, y + 8, 3.5)
    # puerta del fuego
    shape(s, rrect(90, 340, 120, 110, 14), s.lin([(0, "#3a2a20"), (1, "#1a120c")]), sw=3)
    s.add(f'<rect x="102" y="352" width="96" height="86" rx="10" fill="{s.rad([(0, "#ffd070"), (.5, "#f07a2a"), (1, "#7a2a10")], cy=.7)}"/>')
    for x in range(112, 196, 16):
        line(s, [(x, 352), (x, 438)], "#2a1a10", 5)
    shape(s, rrect(206, 382, 16, 26, 5), BRASS, sw=2)
    # manómetro y válvula
    gauge_small(s, 150, 210, 30)
    shape(s, rrect(232, 260, 46, 20, 6), BRASS, sw=2.5)
    # patas
    for x in (50, 250):
        shape(s, rrect(x - 14, 530, 28, 26, 4), "#2a2018", sw=2.5)
    s.add(f'<ellipse cx="96" cy="200" rx="22" ry="80" fill="#fff" opacity=".12"/>')
    s.save("caldera")


def gato():
    """Gato mecánico sentado, de hojalata (lienzo 220x170, origen abajo al centro)."""
    s = Svg(220, 170, seed=82)
    tin = s.lin([(0, "#d8dcd4"), (.5, "#9aa39c"), (1, "#5a625c")])
    # cuerpo
    shape(s, ellipse(100, 118, 62, 44), tin, sw=3)
    for x in (70, 100, 130):
        rivet(s, x, 100, 3)
    # patas
    for x in (66, 120):
        shape(s, rrect(x - 12, 140, 26, 26, 10), tin, sw=2.5)
    # cabeza
    hx, hy = 156, 70
    shape(s, [(hx - 34, hy - 18), (hx - 30, hy - 52), (hx - 12, hy - 30), (hx + 12, hy - 30), (hx + 30, hy - 52),
              (hx + 34, hy - 18), (hx + 36, hy + 14), (hx, hy + 34), (hx - 36, hy + 14)], tin, sw=3)
    shape(s, [(hx - 27, hy - 38), (hx - 18, hy - 28), (hx - 26, hy - 24)], "#e8a090", sw=1.5, sketch=False)
    shape(s, [(hx + 27, hy - 38), (hx + 18, hy - 28), (hx + 26, hy - 24)], "#e8a090", sw=1.5, sketch=False)
    for ex in (hx - 14, hx + 14):
        circle(s, ex, hy - 2, 9, "#f2e8a0", INK, 2)
        shape(s, rrect(ex - 2.5, hy - 9, 5, 14, 2.5), INK, stroke=None, sketch=False)
    shape(s, [(hx - 5, hy + 10), (hx + 5, hy + 10), (hx, hy + 16)], "#c0442e", sw=1.5, sketch=False)
    for d in (-1, 1):
        for k in (-4, 4):
            line(s, [(hx + d * 12, hy + 14 + k / 2), (hx + d * 40, hy + 10 + k * 1.5)], INK, 1.5, .8)
    # llave de cuerda en la espalda
    shape(s, rrect(46, 66, 10, 24, 3), BRASS, sw=2)
    shape(s, ellipse(40, 62, 12, 8), BRASS, sw=2)
    shape(s, ellipse(62, 62, 12, 8), BRASS, sw=2)
    s.save("gato")
    s = Svg(90, 120, seed=83)
    # cola (pivote en la base, (80,110))
    s.add(f'<path d="M80,110 C40,110 20,80 30,50 C38,26 20,14 10,20" fill="none" stroke="{INK}" '
          f'stroke-width="16" stroke-linecap="round"/>')
    s.add(f'<path d="M80,110 C40,110 20,80 30,50 C38,26 20,14 10,20" fill="none" stroke="#9aa39c" '
          f'stroke-width="10" stroke-linecap="round"/>')
    for y in (90, 60, 34):
        circle(s, 28 if y < 80 else 46, y, 3, BRASS_D)
    s.save("gato_cola")


def estanteria():
    s = Svg(260, 420, seed=84)
    wood = s.lin([(0, "#8a5a32"), (1, "#5a3820")])
    for x in (14, 232):
        shape(s, rrect(x, 0, 14, 416, 4), s.lin([(0, "#6a4428"), (1, "#3a2414")], 0, 0, 1, 0), sw=3)
    for y in (110, 240, 380):
        shape(s, rrect(4, y, 252, 18, 4), wood, sw=3)
        s.add(f'<rect x="10" y="{y + 18}" width="240" height="20" fill="#000" opacity=".18"/>')
    # trastos de adorno en la balda de abajo
    shape(s, rrect(40, 330, 60, 50, 6), s.lin([(0, "#5b8580"), (1, "#2e4a47")]), sw=2.5)
    shape(s, rrect(120, 346, 90, 34, 8), s.lin([(0, "#b8894f"), (1, "#6a4428")]), sw=2.5)
    for x in range(132, 200, 16):
        circle(s, x, 362, 4, "#2a1d15", op=.6)
    s.save("estanteria")


def aceitera():
    s = Svg(110, 100, seed=85)
    tin = s.lin([(0, "#e0b66a"), (.5, BRASS), (1, BRASS_D)], 0, 0, 1, 0)
    # pitorro
    shape(s, [(60, 46), (104, 14), (108, 20), (70, 56)], s.lin([(0, "#d8dcd4"), (1, "#7a827c")]), sw=2.5)
    # cuerpo
    shape(s, ellipse(46, 66, 38, 30), tin, sw=3)
    shape(s, rrect(36, 26, 20, 16, 4), BRASS_D, sw=2)
    # asa
    s.add(f'<path d="M14,60 C-2,40 6,22 22,30" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    s.add(f'<path d="M14,60 C-2,40 6,22 22,30" fill="none" stroke="{BRASS}" stroke-width="3.5" stroke-linecap="round"/>')
    # gota
    shape(s, [(106, 24), (110, 34), (106, 38), (102, 34)], "#3a2a10", sw=1.2, sketch=False)
    s.add(f'<ellipse cx="34" cy="58" rx="8" ry="14" fill="#fff" opacity=".35"/>')
    s.save("aceitera")


def pila(name, w, h, color, s=None, x=0, y=0, ghost=False):
    """Pila cilíndrica de pie. Si ghost, solo el contorno (hueco del motor)."""
    own = s is None
    if own:
        s = Svg(w + 8, h + 14, seed=86 + w)
        x, y = 4, 10
    if ghost:
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * .22:.0f}" fill="#120c08" opacity=".7"/>')
        s.add(f'<rect x="{x + w * .3:.0f}" y="{y - 8}" width="{w * .4:.0f}" height="10" rx="3" fill="#120c08" opacity=".7"/>')
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * .22:.0f}" fill="none" stroke="{CREAM}" '
              f'stroke-width="3" stroke-dasharray="8 6" opacity=".7"/>')
        return
    shape(s, rrect(x + w * .3, y - 8, w * .4, 12, 3), BRASS, sw=2, sketch=False)
    shape(s, rrect(x, y, w, h, w * .22), cyl_x(s, shade(color, -.45), color, shade(color, .45)), sw=3)
    shape(s, rrect(x, y + h * .62, w, h * .38, w * .22), cyl_x(s, "#1a1410", "#3a3430", "#6a6460"), sw=2.5, sketch=False)
    s.add(f'<path d="M{x + w / 2 - 6},{y + h * .3} h12 M{x + w / 2},{y + h * .3 - 6} v12" stroke="{CREAM}" '
          f'stroke-width="3.5" stroke-linecap="round"/>')
    if own:
        s.save(name)


def caja():
    s = Svg(200, 120, seed=88)
    red = s.lin([(0, "#d9604a"), (1, "#7a2a1a")])
    shape(s, rrect(6, 18, 188, 98, 8), red, sw=3.5)
    line(s, [(12, 40), (188, 40)], INK, 2.5, .6)
    shape(s, rrect(80, 30, 40, 22, 4), s.lin([(0, "#d8dcd4"), (1, "#7a827c")]), sw=2.5)
    for x in (24, 176):
        rivet(s, x, 30, 4)
        rivet(s, x, 100, 4)
    s.add(f'<rect x="20" y="60" width="160" height="6" rx="3" fill="#fff" opacity=".2"/>')
    s.save("caja")
    s = Svg(210, 50, seed=89)
    red = s.lin([(0, "#d9604a"), (1, "#7a2a1a")])  # cada lienzo necesita sus propios degradados
    shape(s, rrect(4, 8, 202, 34, 8), red, sw=3.5)
    shape(s, rrect(80, 2, 50, 14, 6), s.lin([(0, "#d8dcd4"), (1, "#7a827c")]), sw=2.5)
    s.save("caja_tapa")


def panel_botones():
    s = Svg(240, 100, seed=90)
    shape(s, rrect(6, 10, 228, 82, 14), s.lin([(0, "#45625e"), (1, "#2a3e3c")]), sw=3)
    for i, c in enumerate(["#e0503a", "#f2c33a", "#5fbf4a", "#3f8fd8"]):
        cx = 46 + i * 50
        shape(s, ellipse(cx, 52, 18, 15), s.rad([(0, shade(c, .4)), (1, shade(c, -.35))], fx=.35, fy=.3), sw=2.5)
    for x in (20, 220):
        rivet(s, x, 24, 3.5)
        rivet(s, x, 80, 3.5)
    s.save("panel_botones")


def motor():
    s = Svg(460, 500, seed=91)
    steel = s.lin([(0, "#6a7a74"), (.5, "#3e4a46"), (1, "#24302c")])
    # bloque principal
    shape(s, rrect(20, 140, 420, 350, 26), steel, sw=4)
    # cilindros arriba
    for x in (70, 160, 250):
        shape(s, rrect(x, 40, 70, 120, 14), cyl_x(s, "#3e2010", "#9a5a34", "#e0a070"), sw=3)
        shape(s, rrect(x - 8, 30, 86, 20, 6), BRASS, sw=2.5)
        for yy in (70, 100, 130):
            line(s, [(x + 4, yy), (x + 66, yy)], INK, 2, .5)
    # soporte del volante
    shape(s, rrect(340, 90, 30, 70, 6), "#2a2018", sw=2.5)
    # panel de las pilas
    shape(s, rrect(60, 240, 320, 140, 16), s.lin([(0, "#2a3e3c"), (1, "#16221f")]), sw=3)
    for name, cx in (("pequena", 120), ("mediana", 220), ("grande", 335)):
        w, h, _ = PILAS[name]
        pila(None, w, h, "", s, cx - w / 2, 350 - h, ghost=True)
    # luces apagadas y rejilla
    for i in range(3):
        shape(s, ellipse(110 + i * 50, 420, 14, 14), "#3a3430", sw=2.5)
    for x in range(270, 410, 18):
        line(s, [(x, 400), (x, 460)], "#1a1410", 6)
    for x, y in [(40, 160), (420, 160), (40, 470), (420, 470)]:
        rivet(s, x, y, 5)
    s.add(f'<rect x="34" y="150" width="390" height="12" rx="6" fill="#fff" opacity=".12"/>')
    s.save("motor")
    # volante del motor (gira cuando arranca)
    s = Svg(170, 170, seed=92)
    s.add(f'<path d="{donut_d(85, 85, 78, 62)}" fill="{s.lin([(0, "#e0b66a"), (1, BRASS_D)], 0, 0, 1, 1)}" '
          f'fill-rule="evenodd" stroke="{INK}" stroke-width="3"/>')
    for a in range(0, 360, 60):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        line(s, [(85 + 14 * ca, 85 + 14 * sa), (85 + 64 * ca, 85 + 64 * sa)], INK, 9)
        line(s, [(85 + 14 * ca, 85 + 14 * sa), (85 + 64 * ca, 85 + 64 * sa)], BRASS, 5)
    circle(s, 85, 85, 16, BRASS, INK, 2.5)
    circle(s, 85, 85, 5, INK)
    s.save("volante_motor")
    # luz del motor encendida
    s = Svg(40, 40, seed=93)
    circle(s, 20, 20, 14, s.rad([(0, "#ffffb0"), (.6, "#a8e060"), (1, "#4a8a2a")], fx=.35, fy=.3), INK, 2.5)
    s.save("luz_motor")


def pasillo(name="pasillo", interior="verde"):
    """Arco de paso entre salas. interior: verde (se ve el invernadero) o naranja (máquinas)."""
    s = Svg(240, 540, seed=94)
    inner = ([(0, "#2a4a2a"), (.6, "#16261a"), (1, "#0e160e")] if interior == "verde" else
             [(0, "#4a3020"), (.6, "#261810"), (1, "#120c08")])
    s.add(f'<path d="M20,536 L20,120 Q120,10 220,120 L220,536Z" fill="{s.lin(inner)}"/>')
    if interior == "verde":  # hojas que asoman: el invernadero está al otro lado
        for x, y, r, c in [(60, 180, 30, "#6f9f45"), (180, 210, 24, "#5a8a3a"), (90, 300, 20, "#7fb050"),
                           (150, 140, 18, "#5a8a3a")]:
            s.add(f'<path d="M{x},{y} c{-r},{-r * .2} {-r * .6},{-r * 1.2} {r * .3},{-r * 1.1} '
                  f'c{r * .8},{r * .2} {r * .6},{r} {-r * .3},{r * 1.1}Z" fill="{c}" stroke="{INK}" '
                  f'stroke-width="2" opacity=".85"/>')
        glow = "#b8ff90"
    else:  # tuberías y el resplandor de la caldera
        for y in (160, 220):
            shape(s, rrect(20, y, 200, 22, 10), cyl_y(s, "#4a2a18", "#a8603a", "#e0a070"), sw=2.5)
        glow = "#ffb060"
    s.add(f'<ellipse cx="120" cy="440" rx="80" ry="140" fill="{s.rad([(0, glow, .3), (1, glow, 0)])}"/>')
    shape(s, [(20, 536), (20, 120), (120, 20), (220, 120), (220, 536), (244, 536), (244, 110), (120, -4), (-4, 110), (-4, 536)],
          s.lin([(0, "#e0b66a"), (1, BRASS_D)], 0, 0, 1, 0), sw=3.5)
    for y in range(150, 520, 60):
        rivet(s, 8, y, 4)
        rivet(s, 232, y, 4)
    s.save(name)


def vapor():
    s = Svg(64, 64, seed=95)
    s.add(f'<circle cx="32" cy="32" r="30" fill="{s.rad([(0, "#ffffff", .9), (.6, "#e8f0ee", .5), (1, "#ffffff", 0)])}"/>')
    s.save("vapor")


def todo():
    tuberias_fondo()
    caldera()
    gato()
    estanteria()
    aceitera()
    for name, (w, h, c) in PILAS.items():
        pila("pila_" + name, w, h, c)
    caja()
    panel_botones()
    motor()
    pasillo()
    vapor()
