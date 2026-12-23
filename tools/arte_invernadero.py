"""Arte de P1E3 (el invernadero y la escotilla), de la trampilla del puente y del despegue.

Posiciones en el mundo (1920x1080) que usa scenes/parte1/invernadero.tscn:
  pared_invernadero  centro (960, 540); hueco de la ventana: rect (720,170)-(1280,590)
  estrella_cercana   centro (1000, 360) (detrás de la pared)
  ventana            centro (1000, 380)  lienzo 600x460: marco
  persiana           arriba (1000, 180)  lienzo 540x400, origen (270, 0): se recoge escalando y
  rayo_luz           arriba (1000, 380)  lienzo 520x560, origen (260, 0)
  boton_persiana     centro (1340, 470)
  pasillo_maquinas   base   (100, 868)   (el pasillo de P1E2 visto desde aquí)
  escalera           base   (360, 872)   lienzo 140x800, origen (70, 796); agujero del techo arriba
  estante_flores     centro (640, 650)   lienzo 400x80 (balda); flores en x = 520 + 60*i, base y = 640
  flor               lienzo 70x120, origen (35, 116)
  regadera           base   (860, 900)   lienzo 150x110, origen (75, 106)
  planta_mustia/crecida  base (1030, 900) lienzo 300x420, origen (150, 416); frutas (local): (-70,-250) (10,-300) (80,-230)
  regadera_vieja     base   (1210, 912)
  helecho            base   (1330, 890)  lienzo 220x260, origen (110, 256); mariquita local (-40, -150)
  panel_palancas     centro (1520, 560)  lienzo 280x280; palancas en x = 1450, 1520, 1590, pivote y = 560
  escotilla          centro (1770, 470)  lienzo 340x340
"""
import math

from arte_base import *  # noqa: F401,F403
from arte_maquinas import pasillo

FLOWER_COLORS = ["#e0503a", "#f2c33a", "#ffffff", "#3f8fd8", "#a86ad8"]
WINDOW = (720, 170, 560, 420)


def pared():
    import arte_nave
    x, y, w, h = WINDOW
    arte_nave.wall("pared_invernadero", poster=False, pegboard=False, ports=False, gauges=False, seed=31,
                   tint=("#33402c", "#4f5c3c", "#3a4630"),
                   holes_extra=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="#000"/>')


def estrella_cercana():
    s = Svg(700, 600, seed=100)
    s.add(f'<rect width="700" height="600" fill="{s.lin([(0, "#16263a"), (1, "#2a3a4a")])}"/>')
    s.add(f'<circle cx="420" cy="230" r="260" fill="{s.rad([(0, "#fff4c0", .9), (.3, "#ffd070", .6), (1, "#ff9a40", 0)])}"/>')
    shape(s, ellipse(420, 230, 90, 90), s.rad([(0, "#fffbe0"), (.7, "#ffe080"), (1, "#f0a030")]), "#c07020", 3)
    for i in range(40):
        rng = s.rng
        circle(s, rng.uniform(0, 700), rng.uniform(0, 600), rng.uniform(1, 2.5), "#fff", op=rng.uniform(.3, .9))
    # la estación espacial asoma por un lado
    shape(s, rrect(40, 420, 200, 40, 10), cyl_y(s, "#3a4044", "#8a949a", "#c8d0d4"), sw=3)
    shape(s, rrect(110, 380, 60, 120, 10), cyl_x(s, "#3a4044", "#8a949a", "#c8d0d4"), sw=3)
    for x in (60, 100, 200):
        circle(s, x, 440, 6, "#ffe080", INK, 1.5)
    s.save("estrella_cercana")


def ventana():
    s = Svg(600, 460, seed=101)
    frame = s.lin([(0, "#e0b66a"), (1, BRASS_D)], 0, 0, 1, 1)
    s.add(f'<path d="M0,30 Q0,0 30,0 L570,0 Q600,0 600,30 L600,430 Q600,460 570,460 L30,460 Q0,460 0,430Z '
          f'M30,40 Q30,30 40,30 L560,30 Q570,30 570,40 L570,420 Q570,430 560,430 L40,430 Q30,430 30,420Z" '
          f'fill="{frame}" fill-rule="evenodd" stroke="{INK}" stroke-width="3.5"/>')
    for x in range(30, 600, 60):
        rivet(s, x, 15, 4)
        rivet(s, x, 445, 4)
    # cristal: reflejos
    s.add('<path d="M60,400 L200,60" stroke="#fff" stroke-width="14" opacity=".12" stroke-linecap="round"/>')
    s.add('<path d="M110,400 L230,110" stroke="#fff" stroke-width="6" opacity=".1" stroke-linecap="round"/>')
    line(s, [(300, 30), (300, 430)], INK, 5, .8)
    line(s, [(30, 230), (570, 230)], INK, 5, .8)
    s.save("ventana")


def persiana():
    s = Svg(540, 400, seed=102)
    slat = s.lin([(0, "#8a9a7a"), (.5, "#5a6a4a"), (1, "#36402c")])
    for i in range(10):
        shape(s, rrect(0, i * 40, 540, 38, 6), slat, sw=2.5, amp=.7)
        line(s, [(10, i * 40 + 8), (530, i * 40 + 8)], CREAM, 1.5, .25)
    shape(s, rrect(250, 370, 40, 26, 6), BRASS, sw=2.5)
    s.save("persiana")


def rayo_luz():
    s = Svg(520, 560, seed=103)
    s.add(f'<path d="M80,0 L440,0 L520,560 L0,560Z" fill="{s.lin([(0, "#fff0b0", .55), (1, "#fff0b0", 0)])}"/>')
    s.save("rayo_luz")


def boton_persiana():
    s = Svg(110, 150, seed=104)
    shape(s, rrect(8, 8, 94, 134, 16), s.lin([(0, "#45625e"), (1, "#2a3e3c")]), sw=3)
    shape(s, ellipse(55, 62, 28, 28), s.rad([(0, "#ffe070"), (1, "#a87a10")], fx=.35, fy=.3), sw=3)
    s.add(f'<path d="{poly_d(star4(55, 62, 16, .4))}" fill="#fff8d0" stroke="{INK}" stroke-width="1.5"/>')
    for i in range(3):  # dibujo de persiana subiendo
        line(s, [(34, 104 + i * 9), (76, 104 + i * 9)], CREAM, 3, .7)
    shape(s, [(55, 92), (64, 100), (46, 100)], CREAM, sw=1, sketch=False)
    s.save("boton_persiana")


def escalera():
    s = Svg(140, 800, seed=105)
    rail = cyl_x(s, "#3e2010", "#9a5a34", "#e0a070")
    s.add(f'<ellipse cx="70" cy="20" rx="80" ry="26" fill="#0e0a06"/>')
    for x in (14, 110):
        shape(s, rrect(x, 10, 16, 786, 6), rail, sw=3, amp=.8)
    for y in range(70, 790, 70):
        shape(s, rrect(24, y, 92, 12, 5), s.lin([(0, "#d8dcd4"), (1, "#6a726c")]), sw=2.5, amp=.6)
    s.save("escalera")


def estante_flores():
    s = Svg(400, 80, seed=106)
    shape(s, rrect(4, 10, 392, 22, 5), s.lin([(0, "#8a5a32"), (1, "#5a3820")]), sw=3)
    for x in (40, 360):
        shape(s, [(x - 6, 32), (x + 6, 32), (x + 2, 72), (x - 2, 72)], "#3a2414", sw=2)
    s.save("estante_flores")


def flor(i, color):
    s = Svg(70, 120, seed=110 + i)
    # maceta de lata
    shape(s, rrect(14, 76, 42, 40, 4), cyl_x(s, "#4a4a44", "#a8aca4", "#e0e4dc"), sw=2.5)
    line(s, [(16, 86), (54, 86)], INK, 1.5, .5)
    # tallo y hojas
    s.add(f'<path d="M35,78 C33,60 38,46 35,30" fill="none" stroke="#3a6a2a" stroke-width="5" stroke-linecap="round"/>')
    shape(s, [(35, 64), (20, 52), (34, 56)], "#6f9f45", sw=1.8, sketch=False)
    shape(s, [(36, 56), (52, 44), (38, 50)], "#6f9f45", sw=1.8, sketch=False)
    # flor con carita
    for k in range(6):
        a = math.radians(k * 60)
        shape(s, ellipse(35 + 13 * math.cos(a), 24 + 13 * math.sin(a), 10, 10), color, sw=2, sketch=False)
    circle(s, 35, 24, 10, "#f0c040", INK, 2)
    circle(s, 31, 22, 1.8, INK)
    circle(s, 39, 22, 1.8, INK)
    s.add(f'<path d="M31,27 Q35,31 39,27" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    s.save(f"flor{i + 1}")


def regadera(name="regadera", vieja=False):
    s = Svg(150, 110, seed=120 if not vieja else 121)
    body = (cyl_x(s, "#5a3a20", "#a8703f", "#d0a066") if vieja else
            cyl_x(s, "#2a5a2a", "#5fa04a", "#a0d080"))
    shape(s, [(96, 60), (140, 22), (146, 28), (104, 74)], body, sw=2.5)
    shape(s, ellipse(142, 24, 9, 7, rot=40), BRASS, sw=2)
    shape(s, rrect(20, 40, 84, 66, 10), body, sw=3)
    s.add(f'<path d="M30,42 C30,6 92,6 92,42" fill="none" stroke="{INK}" stroke-width="8"/>')
    s.add(f'<path d="M30,42 C30,6 92,6 92,42" fill="none" stroke="{BRASS if not vieja else "#7a5a3a"}" stroke-width="4"/>')
    if vieja:
        for x, y in [(40, 70), (70, 86), (86, 60)]:
            circle(s, x, y, 4, "#1a120c")
        s.add(f'<ellipse cx="60" cy="80" rx="20" ry="12" fill="{RUST}" opacity=".5"/>')
    else:
        s.add('<ellipse cx="40" cy="70" rx="8" ry="20" fill="#fff" opacity=".3"/>')
    s.save(name)


def planta(crecida):
    s = Svg(300, 420, seed=130 + crecida)
    # maceta: lata grande
    shape(s, rrect(80, 330, 140, 86, 8), cyl_x(s, "#4a3a24", "#b8894f", "#e0c090"), sw=3)
    line(s, [(84, 350), (216, 350)], INK, 2, .5)
    s.add(f'<rect x="100" y="364" width="100" height="30" rx="4" fill="#c0442e" opacity=".8"/>')
    if not crecida:
        # mustia: tallos caídos, gris verdoso
        for path in ["M150,332 C150,290 140,270 110,280", "M150,332 C155,300 175,285 200,300",
                     "M150,332 C148,300 150,280 160,270"]:
            s.add(f'<path d="{path}" fill="none" stroke="#5a6a4a" stroke-width="7" stroke-linecap="round"/>')
        for x, y, r in [(108, 286, 16), (202, 306, 14), (162, 276, 12)]:
            shape(s, ellipse(x, y + 6, r, r * .6, rot=30), "#7a8a6a", sw=2)
    else:
        green = s.lin([(0, "#8fd060"), (1, "#3a7a2a")])
        for path in ["M150,332 C140,250 90,220 80,160", "M150,332 C160,240 220,230 230,180",
                     "M150,332 C150,220 150,150 160,90"]:
            s.add(f'<path d="{path}" fill="none" stroke="#3a6a2a" stroke-width="10" stroke-linecap="round"/>')
        for x, y, r, rot in [(80, 150, 40, -30), (232, 170, 36, 30), (160, 80, 34, 0), (110, 250, 30, -50),
                             (200, 250, 28, 40), (130, 190, 26, 10)]:
            shape(s, ellipse(x, y, r, r * .55, rot=rot), green, sw=2.5)
            line(s, [(x - r * .7 * math.cos(math.radians(rot)), y - r * .7 * math.sin(math.radians(rot))),
                     (x + r * .7 * math.cos(math.radians(rot)), y + r * .7 * math.sin(math.radians(rot)))],
                 "#2a5a1a", 1.5, .6)
    s.save("planta_crecida" if crecida else "planta_mustia")


def fruta():
    s = Svg(70, 80, seed=140)
    s.add(f'<circle cx="35" cy="44" r="34" fill="{s.rad([(0, "#c0ffe8", .6), (1, "#c0ffe8", 0)])}"/>')
    shape(s, ellipse(35, 46, 22, 26), s.rad([(0, "#ffd0f0"), (.6, "#e070b0"), (1, "#8a3070")], fx=.35, fy=.3), sw=2.5)
    for x, y in [(28, 40), (42, 50), (32, 58)]:
        circle(s, x, y, 3, "#5fb3a6")
    s.add(f'<path d="M35,20 C34,12 40,6 46,8" fill="none" stroke="#3a6a2a" stroke-width="4" stroke-linecap="round"/>')
    circle(s, 28, 36, 5, "#fff", op=.6)
    s.save("fruta")
    s = Svg(130, 100, seed=141)  # icono del inventario: tres frutas
    for cx, cy in [(38, 60), (92, 60), (65, 36)]:
        shape(s, ellipse(cx, cy, 22, 26), s.rad([(0, "#ffd0f0"), (.6, "#e070b0"), (1, "#8a3070")], fx=.35, fy=.3), sw=2.5)
        circle(s, cx - 7, cy - 8, 5, "#fff", op=.6)
    s.save("frutas")


def helecho():
    s = Svg(220, 260, seed=150)
    shape(s, rrect(60, 190, 100, 66, 8), cyl_x(s, "#2a4a4a", "#5b8580", "#9ac0b8"), sw=3)
    for path, w in [("M110,192 C80,140 30,120 10,140", 30), ("M110,192 C130,130 190,110 212,130", 30),
                    ("M110,192 C100,120 110,60 130,20", 26)]:
        s.add(f'<path d="{path}" fill="none" stroke="#3a6a2a" stroke-width="{w}" stroke-linecap="round" opacity=".9"/>')
        s.add(f'<path d="{path}" fill="none" stroke="#6f9f45" stroke-width="{w - 10}" stroke-linecap="round"/>')
    s.save("helecho")
    s = Svg(40, 34, seed=151)  # mariquita espacial (con antenitas)
    shape(s, ellipse(20, 20, 15, 12), "#e0402a", sw=2)
    line(s, [(20, 8), (20, 32)], INK, 1.5)
    for x, y in [(13, 16), (27, 16), (14, 25), (26, 25)]:
        circle(s, x, y, 2.6, INK)
    circle(s, 20, 8, 6, INK)
    line(s, [(17, 4), (13, 0)], INK, 1.5)
    line(s, [(23, 4), (27, 0)], INK, 1.5)
    s.save("mariquita")
    s = Svg(120, 60, seed=152)  # hoja que tapa a la mariquita
    shape(s, ellipse(60, 30, 56, 24, rot=-8), s.lin([(0, "#8fd060"), (1, "#3a7a2a")]), sw=2.5)
    line(s, [(10, 34), (110, 24)], "#2a5a1a", 1.5, .6)
    s.save("hoja")


def panel_palancas():
    s = Svg(280, 280, seed=160)
    shape(s, rrect(6, 6, 268, 268, 20), s.lin([(0, "#5a6a64"), (1, "#2e3a36")]), sw=3.5)
    for i in range(3):
        cx = 70 + i * 70
        shape(s, rrect(cx - 14, 40, 28, 160, 12), "#1a1410", sw=2.5)
        # número y puntos (para quien aún no lee los números)
        shape(s, ellipse(cx, 238, 24, 24), CREAM, sw=2.5)
        digit = {0: "M-4,-9 L2,-13 L2,11", 1: "M-7,-7 C-5,-14 7,-14 7,-6 C7,0 -7,4 -7,11 L8,11",
                 2: "M-7,-11 L7,-11 L0,-2 C9,-2 9,11 0,11 C-4,11 -7,9 -8,7"}[i]
        s.add(f'<path d="{digit}" transform="translate({cx} 232)" fill="none" stroke="{INK}" stroke-width="4" '
              f'stroke-linecap="round" stroke-linejoin="round"/>')
        for k in range(i + 1):
            circle(s, cx - (i * 6) + k * 12, 252, 3.2, "#c0442e")
    for x, y in [(20, 20), (260, 20), (20, 260), (260, 260)]:
        rivet(s, x, y, 4.5)
    s.save("panel_palancas")
    s = Svg(50, 130, seed=161)  # palanca: pivote abajo (25, 120)
    shape(s, rrect(19, 30, 12, 96, 5), s.lin([(0, "#d8dcd4"), (1, "#6a726c")], 0, 0, 1, 0), sw=2.5)
    shape(s, ellipse(25, 26, 20, 20), s.rad([(0, "#ff8a6a"), (1, "#8a2a18")], fx=.35, fy=.3), sw=2.5)
    circle(s, 25, 120, 9, BRASS, INK, 2)
    s.save("palanca")


def escotilla():
    s = Svg(340, 340, seed=170)
    shape(s, ellipse(170, 170, 160, 160), s.lin([(0, "#e0b66a"), (1, BRASS_D)], 0, 0, 1, 1), sw=4)
    shape(s, ellipse(170, 170, 128, 128), s.lin([(0, "#6a7a74"), (1, "#2e3a36")]), sw=3)
    for a in range(0, 360, 30):
        rivet(s, 170 + 144 * math.cos(math.radians(a)), 170 + 144 * math.sin(math.radians(a)), 5)
    # volante de cierre
    for a in range(0, 360, 90):
        line(s, [(170, 170), (170 + 60 * math.cos(math.radians(a + 45)), 170 + 60 * math.sin(math.radians(a + 45)))], INK, 9)
    s.add(f'<path d="{donut_d(170, 170, 66, 54)}" fill="{s.lin([(0, "#d9604a"), (1, "#7a2a1a")])}" fill-rule="evenodd" '
          f'stroke="{INK}" stroke-width="3"/>')
    circle(s, 170, 170, 14, BRASS, INK, 2.5)
    # amarras (cables) que salen hacia la estación
    for y in (110, 170, 230):
        s.add(f'<path d="M300,{y} C320,{y} 330,{y + 10} 340,{y + 6}" stroke="{INK}" stroke-width="10" fill="none"/>')
        s.add(f'<path d="M300,{y} C320,{y} 330,{y + 10} 340,{y + 6}" stroke="#b8894f" stroke-width="5" fill="none"/>')
    s.save("escotilla")


def trampilla():
    """Trampilla del suelo del puente que baja al invernadero (lienzo 260x100)."""
    s = Svg(260, 100, seed=175)
    shape(s, ellipse(130, 52, 124, 44), s.lin([(0, "#e0b66a"), (1, BRASS_D)]), sw=3.5)
    shape(s, ellipse(130, 52, 104, 34), s.lin([(0, "#6a7a64"), (1, "#3a4636")]), sw=3)
    for a in range(0, 360, 40):
        rivet(s, 130 + 114 * math.cos(math.radians(a)), 52 + 39 * math.sin(math.radians(a)), 3.5)
    shape(s, rrect(100, 44, 60, 14, 6), BRASS, sw=2.5)
    # hoja: va al invernadero
    s.add(f'<path d="M190,62 C188,44 206,36 220,38 C220,52 206,62 190,62Z" fill="#6f9f45" stroke="{INK}" stroke-width="1.5"/>')
    s.save("trampilla")


# ------------------------------------------------------------------ despegue
def nave_exterior():
    s = Svg(520, 320, seed=180)
    hull = s.lin([(0, "#e0b070"), (.4, "#b8804a"), (1, "#5a3420")])
    # aletas
    shape(s, [(90, 80), (30, 20), (60, 120)], "#c0442e", sw=3)
    shape(s, [(90, 240), (30, 300), (60, 200)], "#c0442e", sw=3)
    # cuerpo
    shape(s, [(60, 160), (110, 70), (330, 60), (470, 120), (510, 160), (470, 200), (330, 260), (110, 250)], hull, sw=4)
    for x in range(140, 460, 50):
        line(s, [(x, 70), (x - 10, 252)], INK, 2, .4)
    # cabina (con Blub en su tarro)
    shape(s, ellipse(400, 150, 50, 40), s.rad([(0, "#bfe6dd"), (1, "#4e7774")], fx=.4, fy=.3), sw=3)
    shape(s, ellipse(396, 160, 18, 18), "#e88ab0", sw=2)
    circle(s, 396, 156, 7, "#fff", INK, 1.5)
    circle(s, 398, 156, 3, INK)
    # ojos de buey
    for x in (180, 250, 320):
        shape(s, ellipse(x, 140, 20, 20), BRASS, sw=2.5)
        circle(s, x, 140, 13, "#6fb0c0", INK, 2)
    # remiendos de chatarra
    shape(s, rrect(150, 200, 60, 34, 4), "#9aa39c", sw=2)
    for x, y in [(158, 208), (202, 208), (158, 226), (202, 226)]:
        rivet(s, x, y, 3)
    shape(s, rrect(40, 140, 30, 40, 6), "#4a3a2a", sw=3)
    s.save("nave_exterior")
    s = Svg(240, 120, seed=181)  # llama del motor (sale hacia la izquierda)
    s.add(f'<path d="M240,60 C180,10 80,30 0,60 C80,90 180,110 240,60Z" fill="{s.lin([(0, "#ffb040", 0), (.6, "#ff8030"), (1, "#fff0a0")], 0, 0, 1, 0)}"/>')
    s.add(f'<path d="M240,60 C200,36 140,44 90,60 C140,76 200,84 240,60Z" fill="#fffbe0" opacity=".9"/>')
    s.save("llama")


def estacion():
    s = Svg(700, 500, seed=182)
    metal = cyl_y(s, "#3a4044", "#8a949a", "#c8d0d4")
    shape(s, rrect(200, 200, 500, 100, 30), metal, sw=4)
    shape(s, ellipse(260, 250, 140, 140), s.rad([(0, "#c8d0d4"), (1, "#4a5054")], fx=.35, fy=.3), sw=4)
    for a in range(0, 360, 45):
        circle(s, 260 + 100 * math.cos(math.radians(a)), 250 + 100 * math.sin(math.radians(a)), 10, "#ffe080", INK, 2)
    # paneles solares
    for y in (40, 380):
        shape(s, rrect(420, y, 240, 80, 6), s.lin([(0, "#3a5a8a"), (1, "#1a2a4a")]), sw=3)
        for x in range(450, 660, 40):
            line(s, [(x, y + 4), (x, y + 76)], "#8ab0e0", 1.5, .5)
        line(s, [(540, y + 80 if y < 200 else y), (540, 200 if y < 200 else 300)], INK, 6)
    s.save("estacion")


def estrella_mapa():
    s = Svg(40, 40, seed=183)
    s.add(f'<circle cx="20" cy="20" r="19" fill="{s.rad([(0, "#fff0a0", .8), (1, "#fff0a0", 0)])}"/>')
    s.add(f'<path d="{poly_d(star4(20, 20, 13, .4))}" fill="#f2c33a" stroke="{INK}" stroke-width="1.6"/>')
    s.save("estrella_mapa")


def todo():
    pared()
    estrella_cercana()
    ventana()
    persiana()
    rayo_luz()
    boton_persiana()
    pasillo("pasillo_maquinas", interior="naranja")
    escalera()
    estante_flores()
    for i, c in enumerate(FLOWER_COLORS):
        flor(i, c)
    regadera()
    regadera("regadera_vieja", vieja=True)
    planta(False)
    planta(True)
    fruta()
    helecho()
    panel_palancas()
    escotilla()
    trampilla()
    nave_exterior()
    estacion()
    estrella_mapa()
