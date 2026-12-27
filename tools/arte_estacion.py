"""Arte de la estación de servicio (P2E2 por fuera, P2E3 por dentro) y de Gasolin.

Posiciones en el mundo (1920x1080) que usa scenes/parte2/estacion.tscn:
  fondo_estacion   centro (960, 540): espacio, planeta y suelo del asteroide (horizonte y≈790)
  tunel_lavado     base (150, 870)   lienzo 300x400, origen (150, 396); rodillos en x local 70 y 230
  rodillo          lienzo 50x120 (se repite en vertical; se desplaza para que giren)
  cepillo          base (330, 875)   lienzo 70x280, origen (35, 276) (también es el icono)
  muneco           base (440, 890)   lienzo 150x400, origen (75, 396)
  nave             centro (640, 690) la de parte1/nave_exterior; patas_nave debajo, centro (640, 830)
  tapa_deposito    centro (630, 760)
  marquesina       base (1000, 870)  lienzo 320x470, origen (160, 466)
  surtidor         base (1000, 875)  lienzo 170x300, origen (85, 296); pantalla en local (85, 70)
  manguera         arriba (1080, 640) lienzo 70x180, origen (14, 0)
  tanque_<color>   base (1230|1335|1440, 800) lienzo 100x270, origen (50, 266); ventanita local (50, 150)
  edificio         base (1710, 850)  lienzo 420x560, origen (210, 556); puerta local x 70..190, y 360..556
  puerta_hoja      lienzo 60x196 (dos hojas que se apartan)
  panel_solar      centro (1580|1710|1840, 340) lienzo 140x80; polvo_panel encima
  letrero          centro (1820, 560) lienzo 170x120; gota_colgando local (-60, 60), origen (35, 4)

scenes/parte2/tienda.tscn:
  pared_tienda     centro (960, 540); puerta a la calle x 90..290, y 430..880; sala de bombas x 1500..1900
  estante_tienda   centro (500, 600) lienzo 280x380; cable en (520, 720)
  mostrador        base (1000, 885)  lienzo 460x230, origen (230, 226)
  radio_tienda     base (830, 670); campanita base (1170, 672)
  enchufe          centro (1190, 560)
  reloj_cuco       centro (1350, 300) lienzo 160x240; pajarito sale de local (80, 70)
  maquina_chuches  base (1400, 885) lienzo 200x390, origen (100, 386)
  tablero          centro (1700, 560) lienzo 300x300; tapa_tablero encima
  tubo_recto/tubo_codo  lienzo 220x220 (piezas del primer plano del tablero)
"""
import math

from arte_base import *  # noqa: F401,F403

RED = "#c0442e"
YELLOW = "#e9c46a"
BLUE = "#3f7fb8"
GREEN = "#7fb04a"
TANKS = [("rojo", RED, "circulo"), ("amarillo", YELLOW, "estrella"), ("azul", BLUE, "cuadrado")]
CREAM_WALL = "#e8d2a0"


def glyph(s, kind, cx, cy, r, fill="#fff6dc"):
    if kind == "circulo":
        shape(s, ellipse(cx, cy, r, r), fill, sw=2.5)
    elif kind == "cuadrado":
        shape(s, rrect(cx - r * .85, cy - r * .85, r * 1.7, r * 1.7, 3), fill, sw=2.5)
    else:
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r * 1.15 if i % 2 == 0 else r * .5
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        shape(s, pts, fill, sw=2.5, step=8)


def drop_pts(cx, cy, k=1.0):
    return [(cx, cy - 34 * k), (cx + 20 * k, cy), (cx + 22 * k, cy + 12 * k), (cx + 14 * k, cy + 26 * k),
            (cx, cy + 32 * k), (cx - 14 * k, cy + 26 * k), (cx - 22 * k, cy + 12 * k), (cx - 20 * k, cy)]


# ================================================================ por fuera
def fondo():
    s = Svg(1920, 1080, seed=300)
    rng = s.rng
    s.add(f'<rect width="1920" height="1080" fill="{s.rad([(0, "#2f5a68"), (.55, "#14303e"), (1, "#081119")], cx=.4, cy=.3, r=.85)}"/>')
    for cx, cy, rx, ry, col, op in [(700, 260, 600, 240, "#6b5a7a", .35), (1400, 200, 360, 180, "#4f8a84", .3),
                                    (300, 420, 340, 160, "#8a5a4a", .25)]:
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{s.rad([(0, col, op), (1, col, 0)])}"/>')
    # restos de la tormenta de polvo: velos de colores suaves
    for cx, cy, col in [(500, 600, "#c98fa0"), (1100, 560, "#e9c46a"), (1600, 640, "#7fb04a")]:
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="420" ry="110" fill="{s.rad([(0, col, .14), (1, col, 0)])}"/>')
    for _ in range(420):
        circle(s, rng.uniform(0, 1920), rng.uniform(0, 760), rng.choice([.8, 1.1, 1.5, 2.2]),
               rng.choice(["#f4e8c8", "#d8efe8", "#ffffff"]), op=round(rng.uniform(.3, 1), 2))
    for _ in range(10):
        x, y = rng.uniform(100, 1800), rng.uniform(60, 600)
        s.add(f'<path d="{poly_d(star4(x, y, rng.uniform(5, 10)))}" fill="#fff6dc" opacity=".9"/>')
    # planeta grande a lo lejos (el de Blub sigue lejos: este es otro)
    shape(s, ellipse(1260, 230, 120, 120), s.rad([(0, "#e8b9a0"), (.7, "#b07060"), (1, "#6a3a34")], fx=.35, fy=.3),
          "#2b1d15", 3)
    for dy, op in [(-30, .25), (10, .2), (45, .18)]:
        s.add(f'<ellipse cx="1260" cy="{230 + dy}" rx="{110 - abs(dy)}" ry="10" fill="#fff0e0" opacity="{op}"/>')
    shad = s.rad([(0, "#081119", 0), (.6, "#081119", 0), (1, "#081119", .7)], cx=.3, cy=.3, r=.8)
    circle(s, 1260, 230, 120, shad)
    # suelo del asteroide
    ground = [(-20, 800), (200, 784), (460, 792), (760, 780), (1100, 790), (1400, 778), (1700, 788), (1940, 780),
              (1940, 1100), (-20, 1100)]
    shape(s, ground, s.lin([(0, "#8a7f6c"), (.35, "#6f6658"), (1, "#3f382e")]), INK, 4, amp=2.5)
    # losas de la estación (zona por donde se camina)
    s.add(f'<path d="M40,872 L1880,872 L1940,1030 L-20,1030Z" fill="{s.lin([(0, "#7d7a70"), (1, "#4f4c44")])}" '
          f'stroke="{INK}" stroke-width="3"/>')
    for x in range(40, 1900, 160):
        line(s, [(x, 874), (x + (x - 960) * .06, 1028)], INK, 2, .35)
    line(s, [(10, 940), (1910, 940)], INK, 2, .3)
    # rayas amarillas del aparcamiento (junto al surtidor)
    for x in range(820, 1180, 60):
        s.add(f'<path d="M{x},990 L{x + 30},990 L{x + 36},1010 L{x + 6},1010Z" fill="{YELLOW}" opacity=".55"/>')
    for _ in range(60):
        x, y = rng.uniform(0, 1920), rng.uniform(800, 870)
        r = rng.uniform(3, 12)
        shape(s, ellipse(x, y, r, r * .45), "#5a5246", "#3a332a", 1.5, amp=.6, sketch=False)
    # polvo de colores por el suelo
    for _ in range(90):
        circle(s, rng.uniform(0, 1920), rng.uniform(790, 1030), rng.uniform(1.5, 4),
               rng.choice(["#c98fa0", "#e9c46a", "#7fb04a", "#ead9b0"]), op=.45)
    s.save("fondo_estacion")


def tunel_lavado():
    s = Svg(300, 400, seed=301)
    arch = s.lin([(0, "#2f4c4c"), (.5, "#6f9c95"), (1, "#24403f")], 0, 0, 1, 0)
    # interior oscuro
    shape(s, rrect(40, 60, 220, 336, 20), "#1a1410", sw=3)
    # columnas y arco
    for x in (10, 250):
        shape(s, rrect(x, 70, 40, 326, 8), arch, sw=3)
    shape(s, [(0, 90), (20, 30), (150, 4), (280, 30), (300, 90), (260, 90), (150, 50), (40, 90)], arch, sw=3.5)
    for x in (30, 270):
        for y in range(110, 390, 50):
            rivet(s, x, y, 3.5)
    # cepillos de colores pintados arriba y burbujas
    for i, col in enumerate(["#c98fa0", "#7fb04a", "#e9c46a", "#6fb0c0"]):
        circle(s, 90 + i * 40, 40, 13, col, INK, 2)
    for _ in range(12):
        x, y, r = s.rng.uniform(60, 240), s.rng.uniform(250, 380), s.rng.uniform(4, 10)
        circle(s, x, y, r, "#d8efe8", INK, 1.2, op=.7)
    s.save("tunel_lavado")
    # rodillo: franjas de colores que se repiten en vertical (50x120)
    s = Svg(50, 120, seed=302)
    for i, col in enumerate(["#c98fa0", "#6fb0c0", "#e9c46a", "#7fb04a"]):
        s.add(f'<path d="M0,{i * 30} L50,{i * 30 + 15} L50,{i * 30 + 45} L0,{i * 30 + 30}Z" fill="{col}"/>')
    s.add(f'<rect width="50" height="120" fill="{s.lin([(0, "#000", .35), (.4, "#fff", .15), (1, "#000", .45)], 0, 0, 1, 0)}"/>')
    s.save("rodillo")


def cepillo():
    s = Svg(70, 280, seed=303)
    shape(s, rrect(29, 60, 12, 214, 5), s.lin([(0, "#8a5a32"), (.5, "#d09a5a"), (1, "#5a3820")], 0, 0, 1, 0), sw=2.5)
    shape(s, rrect(8, 20, 54, 46, 10), s.lin([(0, "#e0503a"), (1, "#8a2c1e")]), sw=3)
    for x in range(12, 60, 6):
        line(s, [(x, 18), (x - 2, 4)], "#e9c46a", 3)
    shape(s, rrect(24, 260, 22, 16, 4), BRASS, sw=2, sketch=False)
    s.save("cepillo")


def muneco():
    s = Svg(150, 400, seed=304)
    tube = s.lin([(0, "#8a2c1e"), (.4, "#e0603a"), (.6, "#ff9a6a"), (1, "#8a2c1e")], 0, 0, 1, 0)
    # ventilador de la base
    shape(s, rrect(30, 350, 90, 46, 10), s.lin([(0, "#6f9c95"), (1, "#2f4c4c")]), sw=3)
    for x in (52, 75, 98):
        line(s, [(x, 360), (x, 388)], INK, 2, .5)
    # cuerpo de tela con brazos hacia arriba
    shape(s, [(50, 352), (40, 240), (48, 120), (60, 60), (90, 60), (102, 120), (110, 240), (100, 352)], tube, sw=3)
    shape(s, [(52, 170), (14, 110), (4, 60), (18, 56), (32, 104), (56, 140)], tube, sw=2.5)
    shape(s, [(98, 170), (136, 110), (146, 60), (132, 56), (118, 104), (94, 140)], tube, sw=2.5)
    # cara sonriente y pelo de flecos
    for x in (66, 86):
        circle(s, x, 96, 7, "#fff", INK, 1.5)
        circle(s, x + 1, 97, 3, INK)
    s.add(f'<path d="M64,114 Q76,126 88,114" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    for x in range(56, 98, 8):
        line(s, [(x, 62), (x - 4, 40)], YELLOW, 4)
    for y in (200, 270, 320):
        line(s, [(46, y), (104, y)], "#fff", 3, .35)
    s.save("muneco")


def nave_extra():
    s = Svg(420, 110, seed=305)  # patas de aterrizaje
    for x0, x1 in [(90, 40), (330, 380)]:
        shape(s, [(x0 - 8, 0), (x0 + 8, 0), (x1 + 8, 92), (x1 - 8, 92)], cyl_x(s, "#3a4044", "#8a949a", "#c8d0d4"),
              sw=2.5)
        shape(s, rrect(x1 - 30, 90, 60, 16, 6), "#2f4c4c", sw=2.5)
    s.save("patas_nave")
    s = Svg(56, 56, seed=306)  # tapa del depósito con gota
    shape(s, ellipse(28, 28, 24, 24), s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), sw=3)
    shape(s, drop_pts(28, 28, .45), GREEN, sw=2)
    s.save("tapa_deposito")


def marquesina():
    s = Svg(320, 470, seed=307)
    for x in (30, 290):
        shape(s, rrect(x - 9, 60, 18, 406, 6), cyl_x(s, "#3a4044", "#8a949a", "#c8d0d4"), sw=2.5)
    shape(s, rrect(4, 20, 312, 48, 12), s.lin([(0, "#e0503a"), (1, "#8a2c1e")]), sw=3.5)
    shape(s, rrect(4, 60, 312, 16, 6), CREAM, sw=2.5, sketch=False)
    for x in range(30, 300, 40):
        circle(s, x, 44, 7, "#f4ead0", INK, 1.5)
    s.save("marquesina")


def surtidor():
    s = Svg(170, 300, seed=308)
    shape(s, rrect(14, 30, 142, 264, 18), s.lin([(0, "#9adb6a"), (.5, GREEN), (1, "#4e7a2c")], 0, 0, 1, 0), sw=3.5)
    shape(s, rrect(4, 16, 162, 34, 12), CREAM, sw=3)
    shape(s, drop_pts(85, 33, .32), GREEN, sw=1.5, sketch=False)
    # pantalla apagada
    shape(s, rrect(40, 52, 90, 48, 10), "#14303e", sw=3)
    # aguja de llenado (dibujo: bidón vacío → lleno)
    shape(s, rrect(40, 116, 90, 60, 8), "#f4ead0", sw=2.5)
    s.add(f'<path d="{arc_d(85, 168, 36, 200, 340)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    circle(s, 56, 160, 5, RED)
    circle(s, 114, 160, 5, GREEN)
    # gancho de la manguera
    shape(s, rrect(150, 100, 18, 26, 5), "#3a3326", sw=2.5, sketch=False)
    shape(s, rrect(30, 250, 110, 30, 8), "#2f4c4c", sw=2.5, sketch=False)
    for x in (54, 85, 116):
        rivet(s, x, 265, 3.5)
    s.save("surtidor")
    s = Svg(90, 48, seed=309)  # pantalla encendida (encima de la apagada)
    shape(s, rrect(2, 2, 86, 44, 10), s.rad([(0, "#c8f0a0"), (1, "#5a9a3a")]), sw=2.5)
    shape(s, drop_pts(45, 24, .42), "#f4ffe0", sw=1.5, sketch=False)
    s.save("pantalla_surtidor")
    s = Svg(70, 180, seed=310)  # manguera colgada con su boquerel
    line(s, [(14, 4), (18, 60), (40, 110), (46, 140)], INK, 14)
    line(s, [(14, 4), (18, 60), (40, 110), (46, 140)], "#3d3a30", 9)
    shape(s, [(30, 136), (60, 136), (64, 150), (58, 176), (44, 176), (36, 150)], s.lin([(0, "#e0503a"), (1, "#8a2c1e")]),
          sw=2.5)
    shape(s, rrect(40, 160, 30, 10, 4), "#9aa39c", sw=2, sketch=False)
    s.save("manguera")


def tanques():
    for name, col, kind in TANKS:
        s = Svg(100, 270, seed=311 + len(name))
        body = s.lin([(0, shade(col, -.45)), (.3, col), (.45, shade(col, .35)), (.75, shade(col, -.2)),
                      (1, shade(col, -.5))], 0, 0, 1, 0)
        for x in (18, 82):
            shape(s, rrect(x - 6, 220, 12, 46, 3), "#3a3326", sw=2, sketch=False)
        shape(s, rrect(6, 24, 88, 206, 40), body, sw=3.5)
        shape(s, rrect(36, 6, 28, 24, 6), "#5a5246", sw=2.5)
        for y in (70, 200):
            line(s, [(10, y), (90, y)], INK, 2, .5)
            for x in (20, 50, 80):
                rivet(s, x, y, 3)
        # placa con su forma
        shape(s, ellipse(50, 98, 22, 22), "#f4ead0", sw=2.5)
        glyph(s, kind, 50, 98, 13, col)
        # ventanita (vacía: se ve el fondo oscuro)
        shape(s, rrect(34, 124, 32, 56, 12), BRASS, sw=2.5)
        shape(s, rrect(39, 129, 22, 46, 9), "#1a2226", sw=1.5, sketch=False)
        s.save("tanque_" + name)
    s = Svg(22, 46, seed=320)  # líquido que se mueve en la ventanita del tanque bueno
    s.add(f'<path d="M0,16 Q6,10 11,16 Q16,22 22,16 L22,46 L0,46Z" fill="{s.lin([(0, "#bfe870"), (1, "#5a9a2a")])}"/>')
    circle(s, 8, 30, 2.5, "#f4ffe0", op=.8)
    circle(s, 15, 38, 1.8, "#f4ffe0", op=.7)
    s.save("liquido")


def edificio():
    s = Svg(420, 560, seed=321)
    # paneles solares: patas en el tejado
    for x in (70, 210, 340):
        line(s, [(x - 30, 96), (x - 20, 60)], INK, 5)
        line(s, [(x + 30, 96), (x + 20, 60)], INK, 5)
    # fachada
    shape(s, rrect(10, 130, 400, 426, 8), s.lin([(0, CREAM_WALL), (1, "#b89a60")]), sw=4)
    shape(s, rrect(0, 90, 420, 50, 12), s.lin([(0, "#e0503a"), (1, "#8a2c1e")]), sw=4)
    for x in range(20, 410, 48):
        circle(s, x, 115, 6, "#f4ead0", INK, 1.5)
    # puerta automática: hueco (las hojas son otros sprites)
    shape(s, rrect(66, 356, 128, 200, 6), "#3a3326", sw=3.5)
    shape(s, rrect(74, 364, 112, 192, 4), s.lin([(0, "#2a3a3a"), (1, "#141a1a")]), sw=2, sketch=False)
    # ventanas
    for x in (230, 320):
        shape(s, rrect(x, 200, 70, 80, 10), s.rad([(0, "#2f5a68"), (1, "#14303e")]), sw=3)
        s.add(f'<path d="M{x + 12},{268} L{x + 40},{210}" stroke="#fff" stroke-width="6" opacity=".15"/>')
    shape(s, rrect(40, 200, 150, 120, 10), s.rad([(0, "#2f5a68"), (1, "#14303e")]), sw=3)
    # suciedad de la tormenta
    for _ in range(26):
        circle(s, s.rng.uniform(20, 400), s.rng.uniform(140, 550), s.rng.uniform(4, 14),
               s.rng.choice(["#c98fa0", "#e9c46a", "#7fb04a"]), op=.25)
    s.save("edificio")
    s = Svg(60, 196, seed=322)  # hoja de la puerta automática
    shape(s, rrect(2, 2, 56, 192, 4), s.lin([(0, "#8fc9bd", .85), (1, "#4e7774", .9)]), sw=3)
    line(s, [(14, 170), (40, 30)], "#fff", 5, .25)
    shape(s, rrect(4, 96, 52, 10, 3), "#9aa39c", sw=1.5, sketch=False)
    s.save("puerta_hoja")


def panel_solar():
    s = Svg(140, 80, seed=323)
    shape(s, [(10, 6), (130, 6), (138, 74), (2, 74)], "#9aa39c", sw=3)
    for r in range(3):
        for c in range(4):
            x0, y0 = 12 + c * 30 + r * 1.5, 10 + r * 21
            s.add(f'<path d="M{x0},{y0} L{x0 + 27},{y0} L{x0 + 28.5},{y0 + 18} L{x0 - 1.5},{y0 + 18}Z" '
                  f'fill="{s.lin([(0, "#3f7fb8"), (1, "#1c3a5a")])}" stroke="{INK}" stroke-width="1.2"/>')
    s.add('<path d="M20,66 L60,12" stroke="#fff" stroke-width="6" opacity=".25"/>')
    s.save("panel_solar")
    s = Svg(140, 80, seed=324)  # polvo de colores que lo tapa
    rng = s.rng
    s.add(f'<path d="M8,4 L132,4 L140,76 L0,76Z" fill="#b8a08a" opacity=".92"/>')
    for _ in range(40):
        circle(s, rng.uniform(8, 132), rng.uniform(6, 74), rng.uniform(4, 11),
               rng.choice(["#c98fa0", "#e9c46a", "#7fb04a", "#ead9b0", "#a8907a"]), op=.85)
    s.save("polvo_panel")


def letrero():
    s = Svg(170, 120, seed=325)
    line(s, [(30, 0), (30, 14)], INK, 4)
    line(s, [(140, 0), (140, 14)], INK, 4)
    shape(s, rrect(4, 12, 162, 100, 16), s.lin([(0, "#2f4c4c"), (1, "#1c2b28")]), sw=3.5)
    shape(s, drop_pts(85, 60, .9), GREEN, sw=3)
    circle(s, 78, 48, 5, "#f4ffe0", op=.7)
    for i in range(9):  # bombillas del borde
        circle(s, 16 + i * 17.5, 22, 5, "#5a5246", INK, 1.2)
        circle(s, 16 + i * 17.5, 102, 5, "#5a5246", INK, 1.2)
    s.save("letrero")
    s = Svg(170, 120, seed=326)  # luces encendidas (aditivo)
    s.add(f'<rect x="4" y="12" width="162" height="100" rx="16" fill="{s.rad([(0, "#fff0b0", .35), (1, "#fff0b0", 0)])}"/>')
    for i in range(9):
        for y in (22, 102):
            circle(s, 16 + i * 17.5, y, 9, s.rad([(0, "#fff8d0", 1), (1, "#ffd070", 0)]))
    s.save("letrero_luces")
    s = Svg(70, 90, seed=327)  # estrellita que cuelga torcida del letrero
    line(s, [(35, 0), (35, 30)], INK, 2.5)
    glyph(s, "estrella", 35, 56, 24, YELLOW)
    s.save("estrella_colgando")


# ================================================================ por dentro
def pared_tienda():
    s = Svg(1920, 1080, seed=330)
    rng = s.rng
    # pared: crema arriba, zócalo verde azulado
    s.add(f'<rect width="1920" height="1080" fill="{s.lin([(0, "#d8c08c"), (1, "#b8a070")])}"/>')
    for x in range(0, 1920, 120):
        line(s, [(x, 0), (x, 600)], INK, 1.5, .12)
    s.add(f'<rect y="600" width="1920" height="230" fill="{s.lin([(0, "#4e7774"), (1, "#2f4c4c")])}"/>')
    line(s, [(0, 600), (1920, 600)], INK, 4)
    for x in range(30, 1920, 80):
        rivet(s, x, 616, 4)
    # suelo de baldosas
    s.add(f'<path d="M0,820 L1920,820 L1920,1080 L0,1080Z" fill="#cdbb90"/>')
    for r in range(5):
        y0 = 820 + r * 52
        for c in range(-2, 26):
            if (r + c) % 2 == 0:
                x0 = c * 90 + (c * 90 - 960) * r * .06
                x1 = (c + 1) * 90 + ((c + 1) * 90 - 960) * r * .06
                x2 = (c + 1) * 90 + ((c + 1) * 90 - 960) * (r + 1) * .06
                x3 = c * 90 + (c * 90 - 960) * (r + 1) * .06
                s.add(f'<path d="M{x0:.0f},{y0} L{x1:.0f},{y0} L{x2:.0f},{y0 + 52} L{x3:.0f},{y0 + 52}Z" fill="#8a7a5a" opacity=".55"/>')
    line(s, [(0, 820), (1920, 820)], INK, 4)
    # ventana grande al espacio
    shape(s, rrect(560, 150, 380, 270, 30), s.rad([(0, "#2f5a68"), (1, "#081119")]), sw=4)
    for _ in range(40):
        circle(s, rng.uniform(580, 920), rng.uniform(170, 400), rng.uniform(.8, 2), "#fff", op=rng.uniform(.4, 1))
    shape(s, ellipse(840, 230, 34, 34), s.rad([(0, "#e8b9a0"), (1, "#6a3a34")], fx=.35, fy=.3), "#2b1d15", 2)
    line(s, [(750, 150), (750, 420)], BRASS_D, 8)
    s.add(f'<path d="M560,180 Q560,150 590,150 L910,150 Q940,150 940,180 L940,390 Q940,420 910,420 L590,420 Q560,420 560,390Z" '
          f'fill="none" stroke="{BRASS}" stroke-width="14"/>')
    # puerta a la calle (abierta: se ve el exterior)
    shape(s, rrect(90, 430, 200, 450, 10), s.lin([(0, "#14303e"), (.7, "#2a3a44"), (1, "#6f6658")]), sw=4)
    for _ in range(14):
        circle(s, rng.uniform(100, 280), rng.uniform(440, 700), rng.uniform(.8, 2), "#fff", op=.7)
    s.add(f'<path d="M90,800 L290,790 L290,880 L90,880Z" fill="#6f6658"/>')
    shape(s, rrect(70, 410, 240, 30, 8), BRASS_D, sw=3)
    for x in (70, 290):
        shape(s, rrect(x, 430, 20, 450, 4), "#3a3326", sw=3)
    # sala de bombas: hueco más oscuro con tuberías
    shape(s, rrect(1500, 220, 420, 610, 14), s.lin([(0, "#3a3024"), (1, "#241c14")]), sw=4)
    for y, col in [(300, RED), (360, YELLOW), (420, BLUE)]:
        shape(s, rrect(1500, y, 420, 20, 8), s.lin([(0, shade(col, .2)), (1, shade(col, -.4))]), sw=2.5)
    for x in (1560, 1860):
        shape(s, rrect(x - 10, 220, 20, 610, 6), cyl_x(s), sw=2.5)
    # fotos de naves clientes en la pared
    for i, (x, y) in enumerate([(380, 200), (420, 330), (1080, 190), (1210, 260)]):
        shape(s, rrect(x, y, 90, 70, 4), "#f4ead0", sw=2.5)
        shape(s, rrect(x + 8, y + 8, 74, 54, 2), ["#6fb0c0", "#c98fa0", "#e9c46a", "#7fb04a"][i], sw=1.5, sketch=False)
        shape(s, [(x + 18, y + 40), (x + 45, y + 28), (x + 72, y + 40), (x + 45, y + 50)], "#f4ead0", sw=1.5,
              sketch=False)
    s.save("pared_tienda")


def estante_tienda():
    s = Svg(280, 380, seed=331)
    for x in (10, 262):
        shape(s, rrect(x, 0, 10, 380, 3), "#5a3820", sw=2.5, sketch=False)
    rng = s.rng
    for y in (90, 200, 320):
        shape(s, rrect(0, y, 280, 16, 4), s.lin([(0, "#8a5a32"), (1, "#5a3820")]), sw=3)
    # latas y repuestos (no el cable, que es otro sprite)
    for y in (90, 200):
        x = 26
        while x < 250:
            w = rng.uniform(28, 40)
            h = rng.uniform(40, 70)
            col = rng.choice([RED, YELLOW, "#6fb0c0", "#9aa39c", GREEN])
            shape(s, rrect(x, y - h, w, h, 5), cyl_x(s, shade(col, -.5), col, shade(col, .4)), sw=2, step=10)
            x += w + rng.uniform(4, 12)
    s.save("estante_tienda")
    s = Svg(110, 90, seed=332)  # cable de cargar: rollo con enchufe (también icono)
    s.add(f'<path d="{donut_d(48, 50, 34, 18)}" fill="#e0603a" fill-rule="evenodd" stroke="{INK}" stroke-width="3"/>')
    for r in (22, 28):
        s.add(f'<circle cx="48" cy="50" r="{r}" fill="none" stroke="#8a2c1e" stroke-width="2"/>')
    line(s, [(78, 40), (96, 30), (100, 16)], "#e0603a", 6)
    shape(s, rrect(86, 2, 22, 20, 4), "#f4ead0", sw=2.5)
    for x in (92, 102):
        line(s, [(x, 2), (x, -6)], BRASS_D, 3)
    s.save("cable")


def mostrador():
    s = Svg(460, 230, seed=333)
    shape(s, rrect(20, 40, 420, 186, 10), s.lin([(0, RED), (1, "#7a281a")]), sw=4)
    shape(s, rrect(0, 20, 460, 34, 10), s.lin([(0, "#e8d2a0"), (1, "#b89a60")]), sw=3.5)
    for x in range(60, 420, 80):
        shape(s, drop_pts(x, 140, .6), "#f4ead0", sw=2, sketch=False)
    s.save("mostrador")
    s = Svg(130, 90, seed=334)  # radio pequeña
    shape(s, rrect(6, 20, 118, 66, 14), s.lin([(0, "#6f9c95"), (1, "#2f4c4c")]), sw=3)
    for x in range(20, 64, 8):
        line(s, [(x, 34), (x, 72)], INK, 2, .6)
    shape(s, ellipse(94, 52, 16, 16), BRASS, sw=2.5)
    line(s, [(100, 20), (120, 0)], INK, 3)
    s.save("radio_tienda")
    s = Svg(70, 60, seed=335)  # campanita del mostrador
    shape(s, [(10, 52), (16, 30), (35, 14), (54, 30), (60, 52)], s.lin([(0, "#ffe080"), (1, BRASS_D)], 0, 0, 1, 0),
          sw=3)
    circle(s, 35, 10, 6, BRASS, INK, 2)
    shape(s, rrect(4, 50, 62, 8, 3), "#3a3326", sw=2, sketch=False)
    s.save("campanita")
    s = Svg(70, 90, seed=336)  # enchufe de la pared
    shape(s, rrect(4, 4, 62, 82, 12), "#f4ead0", sw=3)
    for x in (24, 46):
        shape(s, rrect(x - 4, 30, 8, 18, 3), INK, sw=1, sketch=False)
    s.add(f'<path d="M36,58 L30,70 L38,70 L32,82" fill="none" stroke="{YELLOW}" stroke-width="3.5"/>')
    s.save("enchufe")


def reloj_cuco():
    s = Svg(160, 240, seed=337)
    shape(s, [(10, 70), (80, 4), (150, 70)], s.lin([(0, "#8a5a32"), (1, "#5a3820")]), sw=3.5)
    shape(s, rrect(20, 66, 120, 120, 8), s.lin([(0, "#c08a4f"), (1, "#7a4628")]), sw=3.5)
    shape(s, rrect(62, 46, 36, 30, 6), "#1a1410", sw=2.5)  # puertecita
    shape(s, ellipse(80, 130, 40, 40), "#f4ead0", sw=3)
    for k in range(12):
        a = k * math.pi / 6
        line(s, [(80 + 32 * math.cos(a), 130 + 32 * math.sin(a)), (80 + 36 * math.cos(a), 130 + 36 * math.sin(a))], INK, 2)
    line(s, [(80, 130), (80, 104)], INK, 3)
    line(s, [(80, 130), (98, 136)], INK, 3)
    for x in (60, 100):  # pesas con forma de cohete
        line(s, [(x, 186), (x, 214)], INK, 2)
        shape(s, [(x, 212), (x + 8, 224), (x + 8, 236), (x - 8, 236), (x - 8, 224)], BRASS, sw=2)
    s.save("reloj_cuco")
    s = Svg(80, 60, seed=338)  # pajarito-cohete
    shape(s, [(4, 30), (24, 14), (62, 18), (78, 30), (62, 42), (24, 46)], s.lin([(0, "#ffe080"), (1, "#e9a040")]), sw=2.5)
    shape(s, [(60, 26), (76, 30), (60, 34)], RED, sw=1.5, sketch=False)
    circle(s, 52, 26, 4, INK)
    shape(s, [(8, 22), (0, 12), (16, 18)], RED, sw=1.5, sketch=False)
    shape(s, [(8, 38), (0, 48), (16, 42)], RED, sw=1.5, sketch=False)
    s.save("pajarito")


def maquina_chuches():
    s = Svg(200, 390, seed=339)
    shape(s, rrect(20, 170, 160, 216, 12), s.lin([(0, RED), (1, "#7a281a")], 0, 0, 1, 0), sw=4)
    shape(s, ellipse(100, 100, 90, 90), s.rad([(0, "#d8efe8", .55), (1, "#8fc9bd", .7)]), sw=3.5)
    rng = s.rng
    for _ in range(26):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(0, 70)
        y = 100 + abs(r * math.sin(a)) * .9 + 10
        circle(s, 100 + r * math.cos(a), min(y, 172), 10, rng.choice([RED, YELLOW, GREEN, "#c98fa0", "#6fb0c0"]),
               INK, 1.5)
    s.add(f'<path d="{arc_d(100, 100, 70, 200, 250)}" fill="none" stroke="#fff" stroke-width="8" opacity=".5"/>')
    shape(s, rrect(70, 4, 60, 20, 6), RED, sw=2.5)
    shape(s, ellipse(100, 240, 30, 30), s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), sw=3)
    line(s, [(80, 240), (120, 240)], INK, 4)
    shape(s, rrect(70, 300, 60, 44, 8), "#1a1410", sw=3)
    s.save("maquina_chuches")
    s = Svg(80, 80, seed=340)  # burbuja de chicle
    s.add(f'<circle cx="40" cy="40" r="36" fill="{s.rad([(0, "#ffd0e0"), (1, "#e88ab0")], fx=.35, fy=.3)}" '
          f'stroke="{INK}" stroke-width="2.5" opacity=".9"/>')
    s.add(f'<path d="{arc_d(40, 40, 26, 200, 250)}" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>')
    s.save("chicle")


def tablero():
    s = Svg(300, 300, seed=341)
    shape(s, rrect(4, 4, 292, 292, 18), s.lin([(0, "#6f9c95"), (1, "#2f4c4c")]), sw=4)
    for x, y in [(22, 22), (278, 22), (22, 278), (278, 278)]:
        rivet(s, x, y, 5)
    shape(s, rrect(40, 40, 220, 220, 10), "#1a1410", sw=3)
    for k in range(3):  # tuberías que entran desde los tanques
        col = [RED, YELLOW, BLUE][k]
        shape(s, rrect(0, 70 + k * 30, 40, 14, 5), col, sw=2, sketch=False)
    for r in range(2):
        for c in range(2):
            line(s, [(56 + c * 100, 90 + r * 100), (144 + c * 100, 90 + r * 100)], "#9aa39c", 10, .8)
    s.save("tablero")
    s = Svg(300, 300, seed=342)  # tapa cerrada (con tornillos y una gota)
    shape(s, rrect(30, 30, 240, 240, 14), s.lin([(0, "#b8bcb4"), (1, "#6a726c")]), sw=4)
    for x, y in [(50, 50), (250, 50), (50, 250), (250, 250)]:
        rivet(s, x, y, 7)
    shape(s, drop_pts(150, 150, 1.4), GREEN, sw=3)
    s.save("tapa_tablero")
    # piezas del primer plano: 220x220, recto (arriba-abajo) y codo (arriba-derecha)
    for name, path in [("tubo_recto", [(110, -10), (110, 230)]), ("tubo_codo", None)]:
        s = Svg(220, 220, seed=343)
        shape(s, rrect(6, 6, 208, 208, 22), s.lin([(0, "#4a3a2a"), (1, "#2a1d15")]), sw=4)
        for x, y in [(24, 24), (196, 24), (24, 196), (196, 196)]:
            rivet(s, x, y, 5)
        if path:
            d = "M110,0 L110,220"
        else:
            d = "M110,0 L110,60 Q110,110 160,110 L220,110"
        s.add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="66" stroke-linecap="butt"/>')
        s.add(f'<path d="{d}" fill="none" stroke="#9aa39c" stroke-width="56"/>')
        s.add(f'<path d="{d}" fill="none" stroke="#e0e4dc" stroke-width="14" opacity=".55" transform="translate(-12 -6)"/>')
        s.save(name)
    # combustible que corre por un tubo (mismo dibujo, verde y brillante; se pone encima)
    for name, d in [("tubo_recto_lleno", "M110,0 L110,220"),
                    ("tubo_codo_lleno", "M110,0 L110,60 Q110,110 160,110 L220,110")]:
        s = Svg(220, 220, seed=344)
        s.add(f'<path d="{d}" fill="none" stroke="#bfe870" stroke-width="34"/>')
        s.add(f'<path d="{d}" fill="none" stroke="#f4ffe0" stroke-width="10" opacity=".8"/>')
        s.save(name)
    s = Svg(260, 260, seed=345)  # dibujo del surtidor (salida del tablero)
    shape(s, rrect(70, 30, 120, 210, 16), s.lin([(0, "#9adb6a"), (1, "#4e7a2c")], 0, 0, 1, 0), sw=4)
    shape(s, rrect(92, 60, 76, 44, 8), "#14303e", sw=3)
    shape(s, drop_pts(130, 160, .8), "#f4ffe0", sw=2.5)
    line(s, [(190, 100), (230, 120), (236, 190)], INK, 8)
    s.save("salida_surtidor")


def regalo():
    s = Svg(90, 90, seed=346)  # luz de colores para el pecho de Tuerca
    shape(s, ellipse(45, 45, 40, 40), BRASS, sw=3)
    for k, col in enumerate([RED, YELLOW, BLUE]):
        a0, a1 = math.radians(-90 + k * 120), math.radians(30 + k * 120)
        x0, y0 = 45 + 32 * math.cos(a0), 45 + 32 * math.sin(a0)
        x1, y1 = 45 + 32 * math.cos(a1), 45 + 32 * math.sin(a1)
        s.add(f'<path d="M45,45 L{x0:.1f},{y0:.1f} A32,32 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{col}" '
              f'stroke="{INK}" stroke-width="2"/>')
    circle(s, 36, 34, 8, "#fff", op=.6)
    s.save("luz_colores")


# ================================================================ Gasolin
def draw_gasolin_head(s, asleep=False):
    """Cabeza de Gasolin en un lienzo 200x200 (cuello en (100, 196)): pantalla con gorra."""
    shape(s, rrect(80, 170, 40, 28, 6), "#3a3326", sw=2.5, sketch=False)
    shape(s, rrect(16, 56, 168, 120, 30), s.lin([(0, "#e0603a"), (.5, RED), (1, "#7a281a")], 0, 0, 1, 0), sw=3.5)
    shape(s, rrect(32, 70, 136, 92, 20), "#14303e" if asleep else s.rad([(0, "#2a5a50"), (1, "#14302a")]), sw=3)
    for x in (16, 184):
        shape(s, ellipse(x, 116, 10, 16), BRASS, sw=2.5)
    # gorra de visera
    shape(s, [(28, 62), (40, 20), (100, 8), (160, 20), (172, 62)], s.lin([(0, "#f4ead0"), (1, "#c8b080")]), sw=3.5)
    shape(s, [(100, 56), (186, 50), (196, 64), (100, 70)], s.lin([(0, "#6f9c95"), (1, "#2f4c4c")]), sw=3)
    shape(s, drop_pts(84, 38, .45), GREEN, sw=2, sketch=False)
    s.add(f'<path d="M40,150 Q42,84 60,76" fill="none" stroke="#fff" stroke-width="5" opacity=".12"/>')


def gasolin():
    # rueda (pierna): 70x70, pivote en el centro
    s = Svg(70, 70, seed=350)
    shape(s, ellipse(35, 35, 31, 31), "#2a2420", sw=3)
    shape(s, ellipse(35, 35, 16, 16), s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), sw=2.5)
    for k in range(4):
        a = k * math.pi / 2
        line(s, [(35 + 8 * math.cos(a), 35 + 8 * math.sin(a)), (35 + 14 * math.cos(a), 35 + 14 * math.sin(a))], INK, 2.5)
    s.save("rueda")
    # brazo-manguera: 50x150, hombro en (25, 10)
    s = Svg(50, 150, seed=351)
    line(s, [(25, 10), (24, 70), (26, 112)], INK, 16)
    line(s, [(25, 10), (24, 70), (26, 112)], "#3d3a30", 10)
    shape(s, [(12, 108), (40, 108), (44, 122), (36, 146), (16, 146), (10, 122)], s.lin([(0, "#e0503a"), (1, "#8a2c1e")]),
          sw=2.5)
    circle(s, 25, 10, 12, s.rad([(0, "#f0c880"), (1, BRASS_D)], fx=.35, fy=.3), INK, 2.2)
    s.save("brazo")
    # cuerpo de surtidor: 180x220, cadera (centro inferior) en (90, 216)
    s = Svg(180, 220, seed=352)
    shape(s, rrect(20, 196, 140, 22, 8), "#3a3326", sw=2.5, sketch=False)
    shape(s, rrect(10, 10, 160, 192, 26), s.lin([(0, "#7a281a"), (.3, RED), (.5, "#e86a4a"), (.75, RED),
                                                  (1, "#6a2014")], 0, 0, 1, 0), sw=3.5)
    shape(s, rrect(34, 40, 112, 74, 12), "#f4ead0", sw=3)  # panel con la pantalla del pecho
    shape(s, rrect(48, 52, 84, 50, 8), "#14303e", sw=2.5)
    for x in (54, 90, 126):
        rivet(s, x, 150, 4)
    shape(s, rrect(30, 170, 120, 14, 5), CREAM, sw=2, sketch=False)
    s.add(f'<ellipse cx="140" cy="60" rx="14" ry="10" fill="{s.rad([(0, RUST, .6), (1, RUST, 0)])}"/>')
    s.save("cuerpo")
    # cabeza
    s = Svg(200, 200, seed=353)
    draw_gasolin_head(s)
    s.save("cabeza")
    # ojos de pantalla (120x60, centrados) y pupilas
    s = Svg(120, 60, seed=354)
    for cx in (34, 86):
        shape(s, rrect(cx - 20, 8, 40, 44, 14), s.rad([(0, "#e8ffd0"), (1, "#9adb6a")]), "#1c2b28", 2.5, sketch=False)
    s.save("ojos")
    s = Svg(120, 60, seed=355)
    for cx in (34, 86):
        shape(s, rrect(cx - 8, 22, 16, 18, 6), "#14302a", None, sketch=False)
    s.save("pupilas")
    # pila vacía en la pantalla (dormido) y pila llena (despertando): 120x60
    for name, fill in [("pila_vacia", 0), ("pila_llena", 1)]:
        s = Svg(120, 60, seed=356)
        shape(s, rrect(20, 12, 72, 36, 6), "none", "#c8f0a0" if fill else "#c0442e", 4, sketch=False)
        shape(s, rrect(92, 22, 8, 16, 2), "#c8f0a0" if fill else "#c0442e", None, sketch=False)
        if fill:
            for k in range(3):
                shape(s, rrect(26 + k * 22, 18, 18, 24, 3), "#c8f0a0", None, sketch=False)
        else:
            shape(s, rrect(26, 18, 8, 24, 2), "#c0442e", None, sketch=False)
        s.save(name)
    # «Z» de dormir
    s = Svg(60, 60, seed=357)
    s.add(f'<path d="M12,14 L46,14 L14,46 L48,46" fill="none" stroke="#ead9b0" stroke-width="7" '
          f'stroke-linejoin="round" stroke-linecap="round"/>')
    s.save("zeta")


def retrato_gasolin():
    from arte_personajes import portrait_frame, portrait_ring
    size = 150
    s = Svg(size, size, seed=358)
    cp = portrait_frame(s, size)
    s.add(f'<g clip-path="{cp}"><g transform="translate(-5 10) scale(.8)">')
    draw_gasolin_head(s)
    s.add('<g transform="translate(40 86)">')
    for cx in (34, 86):
        shape(s, rrect(cx - 20, 8, 40, 44, 14), "#c8f0a0", "#1c2b28", 2.5, sketch=False)
        shape(s, rrect(cx - 6, 22, 16, 18, 6), "#14302a", None, sketch=False)
    s.add('</g></g></g>')
    portrait_ring(s, size)
    s.save("retrato_gasolin")


def todo():
    """Se llama con la carpeta parte2 fijada; Gasolin cambia a la suya."""
    fondo()
    tunel_lavado()
    cepillo()
    muneco()
    nave_extra()
    marquesina()
    surtidor()
    tanques()
    edificio()
    panel_solar()
    letrero()
    pared_tienda()
    estante_tienda()
    mostrador()
    reloj_cuco()
    maquina_chuches()
    tablero()
    regalo()
    set_folder("personajes/gasolin")
    gasolin()
    set_folder("personajes/retratos")
    retrato_gasolin()
