"""Arte específico de P1E1, el puente de mando, y piezas de interfaz nuevas.

Posiciones en el mundo (1920x1080) que usa scenes/parte1/puente.tscn:
  puerta_maquinas  centro (160, 600)
  estante          centro (450, 612);   radio  centro (450, 566)
  perchero         base   (360, 872);   trapo  pivote arriba (395, 690)
  telescopio       base   (640, 884);   mancha centro (768, 686)
  planeta_blub     centro (995, 268)  (en la capa del espacio)
  mapa / ruta      esquina (1515, 195), girados 2 grados
"""
import math

from arte_base import *  # noqa: F401,F403
from arte_personajes import draw_blub

GLYPHS = ("circulo", "estrella", "triangulo", "cuadrado", "corazon")


# --------------------------------------------------------------------- objetos
def puerta(name="puerta_maquinas", icon="engranaje"):
    """Puerta entre salas. icon: engranaje (máquinas), estrella (puente), hoja (invernadero)."""
    s = Svg(210, 390, seed=70)
    shape(s, rrect(6, 6, 198, 378, 40), s.lin([(0, "#3a3226"), (1, "#1f1912")]), sw=3.5)
    shape(s, rrect(20, 22, 170, 350, 32), s.lin([(0, "#6f7a5c"), (.6, "#55603f"), (1, "#3c4532")]), sw=3)
    line(s, [(28, 30), (182, 30)], CREAM, 2, .3)
    for y in range(44, 360, 38):
        rivet(s, 34, y, 4)
        rivet(s, 176, y, 4)
    shape(s, ellipse(105, 110, 34, 34), BRASS, sw=3)
    s.add(f'<circle cx="105" cy="110" r="26" fill="{s.rad([(0, "#ffcf7a", .9), (1, "#7a4a1a", .9)])}"/>')
    s.add(f'<path d="{arc_d(105, 110, 18, 200, 250)}" fill="none" stroke="#fff" stroke-width="4" opacity=".5" stroke-linecap="round"/>')
    cx, cy = 105, 236
    for a in range(0, 360, 45):
        line(s, [(cx, cy), (cx + 34 * math.cos(math.radians(a)), cy + 34 * math.sin(math.radians(a)))], "#7a2a1a", 5)
    s.add(f'<path d="{donut_d(cx, cy, 40, 30)}" fill="{s.lin([(0, "#d9604a"), (1, "#7a2a1a")])}" '
          f'fill-rule="evenodd" stroke="{INK}" stroke-width="3"/>')
    circle(s, cx, cy, 9, BRASS, INK, 2)
    # placa con el dibujo de la sala a la que lleva
    shape(s, rrect(62, 300, 86, 50, 8), CREAM, sw=2.5)
    gx, gy = 105, 325
    if icon == "engranaje":
        teeth = []
        for i in range(16):
            a = math.radians(i * 22.5)
            r = 20 if i % 2 == 0 else 14
            teeth.append((gx + r * math.cos(a), gy + r * math.sin(a)))
        s.add(f'<path d="{poly_d(teeth)}" fill="#5e3420" stroke="{INK}" stroke-width="1.5"/>')
        circle(s, gx, gy, 6, CREAM, INK, 1.5)
    elif icon == "estrella":
        s.add(f'<path d="{poly_d(star4(gx, gy, 21, .3))}" fill="#d9a43a" stroke="{INK}" stroke-width="1.5"/>')
    else:
        s.add(f'<path d="M{gx - 18},{gy + 14} C{gx - 20},{gy - 10} {gx + 4},{gy - 20} {gx + 20},{gy - 18} '
              f'C{gx + 20},{gy + 2} {gx + 2},{gy + 16} {gx - 18},{gy + 14}Z" fill="#6f9f45" stroke="{INK}" stroke-width="1.5"/>')
        line(s, [(gx - 18, gy + 14), (gx + 8, gy - 6)], INK, 1.5)
    s.save(name)


def estante_radio():
    s = Svg(240, 50, seed=71)
    shape(s, rrect(4, 6, 232, 16, 4), s.lin([(0, "#9a6a40"), (1, "#5e3a22")]), sw=2.5)
    for x in (40, 200):
        shape(s, [(x - 6, 22), (x + 6, 22), (x + 6, 26), (x - 4, 46), (x - 10, 46)], BRASS_D, sw=2, sketch=False)
    s.save("estante")

    s = Svg(170, 120, seed=72)
    line(s, [(130, 40), (160, 4)], "#3d3a30", 3)
    circle(s, 160, 4, 4, "#c0442e", INK, 1.5)
    shape(s, rrect(8, 34, 154, 80, 16), s.lin([(0, "#b07a45"), (.5, "#8a5a30"), (1, "#5e3a1c")]), sw=3)
    shape(s, rrect(18, 44, 134, 60, 10), "#2a1d15", sw=2, sketch=False)
    shape(s, ellipse(58, 74, 26, 26), s.rad([(0, "#c9a56a"), (1, "#6a4a24")]), sw=2.5, sketch=False)
    for r in (8, 15, 21):
        s.add(f'<circle cx="58" cy="74" r="{r}" fill="none" stroke="#3a2614" stroke-width="2"/>')
    shape(s, rrect(94, 52, 50, 20, 4), "#efe0bb", sw=2, sketch=False)
    for i in range(6):
        line(s, [(99 + i * 8, 56), (99 + i * 8, 62)], INK, 1.2)
    line(s, [(118, 54), (118, 70)], "#c0442e", 2)
    for kx in (106, 132):
        circle(s, kx, 88, 8, BRASS, INK, 2)
        line(s, [(kx, 88), (kx + 4, 82)], INK, 2)
    s.save("radio")


def perchero_trapo():
    s = Svg(160, 240, seed=73)
    for x1 in (30, 130, 84):
        line(s, [(80, 200), (x1, 236)], "#3a2416", 7)
    line(s, [(80, 205), (80, 34)], "#5e3a22", 9, amp=.5)
    line(s, [(80, 205), (80, 34)], "#9a6a40", 3, .8, amp=.5)
    circle(s, 80, 28, 9, BRASS, INK, 2)
    for x0, x1 in ((80, 40), (80, 120)):
        s.add(f'<path d="M{x0},48 Q{x1},40 {x1 + (6 if x1 > 80 else -6)},58" fill="none" stroke="{BRASS_D}" '
              f'stroke-width="5" stroke-linecap="round"/>')
    # bufanda de Duna, de rayas
    pts = [(36, 52), (52, 52), (56, 130), (40, 150), (30, 130)]
    shape(s, pts, "#c0442e", sw=2.6)
    for y in (70, 92, 114):
        line(s, [(36, y), (54, y + 2)], "#ead9b0", 5, .9)
    s.save("perchero")

    s = Svg(70, 84, seed=74)
    pts = [(22, 4), (48, 4), (58, 50), (62, 78), (40, 70), (24, 80), (8, 72), (14, 40)]
    shape(s, pts, s.lin([(0, "#6f9fc0"), (1, "#3f6f8f")]), sw=2.6)
    for x in (20, 34, 48):
        line(s, [(x, 8), (x + 4, 74)], "#ffffff", 2, .45)
    for y in (24, 44, 62):
        line(s, [(14, y), (58, y + 4)], "#ffffff", 2, .45)
    s.save("trapo")


def telescopio():
    s = Svg(320, 300, seed=75)
    for x1 in (86, 236, 166):
        line(s, [(160, 172), (x1, 296)], "#3a2416", 7)
        line(s, [(160, 172), (x1, 296)], "#8a5a30", 3, .8)
    s.add('<g transform="rotate(-30 190 140)">')
    shape(s, rrect(70, 124, 90, 30, 8), cyl_y(s, "#4a3418", "#b0823f", "#e8c07a"), sw=3)
    shape(s, rrect(150, 118, 150, 42, 10), cyl_y(s, "#4a3418", "#c49a5a", "#f0cf8a"), sw=3)
    shape(s, rrect(290, 112, 22, 54, 6), s.lin([(0, "#e0b66a"), (1, BRASS_D)]), sw=3)
    shape(s, rrect(52, 128, 22, 22, 6), "#2a1d15", sw=2.5, sketch=False)
    for x in (180, 240):
        shape(s, rrect(x, 114, 12, 50, 3), BRASS_D, sw=2, sketch=False)
    s.add('</g>')
    circle(s, 160, 172, 12, BRASS, INK, 2.5)
    s.save("telescopio")

    s = Svg(50, 50, seed=76)
    for x, y, r in [(22, 24, 14), (30, 18, 9), (16, 30, 8), (31, 31, 7)]:
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8:.1f}" fill="#5e4026" opacity=".85"/>')
    s.save("mancha")


def planeta_blub():
    s = Svg(80, 80, seed=77)
    shape(s, ellipse(40, 40, 26, 26), s.rad([(0, "#f7c6d4"), (.6, "#d98fac"), (1, "#8f4f6c")], fx=.35, fy=.3), sw=2.5)
    for x, y, rx, ry in [(32, 36, 9, 6), (48, 48, 7, 5)]:
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5fb3a6" opacity=".85"/>')
    s.add(f'<circle cx="40" cy="40" r="38" fill="{s.rad([(0, "#ffc6e0", .0), (.65, "#ffc6e0", .0), (.7, "#ffc6e0", .35), (1, "#ffc6e0", 0)])}"/>')
    s.save("planeta_blub")


def vista_telescopio():
    """Lo que se ve por el telescopio: el planeta de Blub de cerca, con criaturas como él."""
    s = Svg(1920, 1080, seed=78)
    s.add('<rect width="1920" height="1080" fill="#050302"/>')
    cp = s.clip('<circle cx="960" cy="540" r="440"/>')
    s.add(f'<g clip-path="{cp}">')
    s.add(f'<rect x="500" y="80" width="920" height="920" fill="{s.lin([(0, "#7a5a9a"), (.55, "#e7a3b8"), (1, "#f6d3b0")])}"/>')
    for i in range(40):
        circle(s, s.rng.uniform(520, 1400), s.rng.uniform(100, 400), s.rng.uniform(1, 2.5), "#fff6dc", op=.8)
    shape(s, [(500, 640), (640, 560), (780, 600), (900, 540), (1060, 590), (1200, 530), (1420, 600),
              (1420, 1000), (500, 1000)], "#8fbf8a", sw=3)
    shape(s, ellipse(960, 780, 330, 90), s.lin([(0, "#7fd0c4"), (1, "#3f8f88")]), sw=3)
    s.add('<ellipse cx="900" cy="760" rx="140" ry="18" fill="#ffffff" opacity=".25"/>')
    for x, h, c in [(600, 150, "#c9739a"), (1310, 180, "#e9c46a"), (700, 110, "#e9c46a"), (1220, 120, "#c9739a")]:
        line(s, [(x, 640), (x + 6, 640 - h)], "#4f7a4a", 6)
        circle(s, x + 6, 640 - h, 18, c, INK, 2.5)
    for x, y, sc in [(760, 720, .9), (880, 700, .7), (1060, 720, .85), (1160, 760, .65), (980, 690, .55)]:
        s.add(f'<g transform="translate({x - 60 * sc:.0f} {y - 60 * sc:.0f}) scale({sc})">')
        draw_blub(s)
        s.add('</g>')
    s.add('</g>')
    s.add(f'<circle cx="960" cy="540" r="440" fill="{s.rad([(0, "#000", 0), (.8, "#000", 0), (1, "#000", .8)])}"/>')
    s.add(f'<path d="{donut_d(960, 540, 470, 440)}" fill="#2a1d15" fill-rule="evenodd"/>')
    s.save("vista_telescopio")


def mapa_ruta():
    """Mapa de la pared (300x230) y la ruta que se dibuja al poner rumbo (mismo lienzo)."""
    s = Svg(300, 230, seed=79)
    shape(s, rrect(10, 10, 280, 205, 4), s.lin([(0, "#efe0bb"), (1, "#d6c090")]), sw=2.5)
    line(s, [(20, 20), (280, 20), (280, 205), (20, 205), (20, 20)], RUST_D, 1.5, .35)
    # la nave de Duna
    shape(s, [(36, 150), (70, 140), (82, 150), (70, 160)], "#c79a4a", sw=2)
    circle(s, 66, 150, 4, "#7fd0c4", INK, 1.2)
    # cinturón de asteroides
    for x, y, r in [(128, 96, 9), (146, 112, 7), (138, 84, 6), (156, 92, 8), (124, 116, 6)]:
        shape(s, ellipse(x, y, r, r * .8), "#8a7a62", sw=1.6, sketch=False)
    # planeta de Blub
    shape(s, ellipse(238, 150, 24, 24), "#d98fac", sw=2.5)
    s.add('<ellipse cx="232" cy="146" rx="8" ry="5" fill="#5fb3a6"/>')
    # cuatro huecos de estrella (una por parte)
    for i in range(4):
        s.add(f'<path d="{poly_d(star4(90 + i * 40, 42, 12, .4))}" fill="none" stroke="{INK}" '
              f'stroke-width="1.6" stroke-dasharray="3 3"/>')
    for px_, py_ in [(20, 20), (280, 20)]:
        circle(s, px_, py_, 6, "#b5452e", INK, 1.5)
    s.save("mapa")
    s = Svg(300, 230, seed=80)
    s.add('<path d="M86,150 C110,140 120,120 138,104 S200,70 214,130" fill="none" stroke="#c0442e" '
          'stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>')
    s.add(f'<path d="M206,124 L216,136 L222,120Z" fill="#c0442e" stroke="{INK}" stroke-width="1.2"/>')
    s.add(f'<circle cx="238" cy="150" r="34" fill="none" stroke="#c0442e" stroke-width="3"/>')
    s.save("ruta")


# ------------------------------------------------------------------ interfaz
def glyph_path(kind, cx, cy, r):
    if kind == "circulo":
        return ellipse(cx, cy, r, r, n=28)
    if kind == "estrella":
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * .45
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        return pts
    if kind == "triangulo":
        return [(cx, cy - r), (cx + r * .95, cy + r * .75), (cx - r * .95, cy + r * .75)]
    if kind == "cuadrado":
        return [(cx - r * .8, cy - r * .8), (cx + r * .8, cy - r * .8), (cx + r * .8, cy + r * .8), (cx - r * .8, cy + r * .8)]
    pts = []  # corazón
    for i in range(32):
        t = 2 * math.pi * i / 32
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * r / 17, cy + y * r / 17))
    return pts


def interfaz():
    for kind in GLYPHS:
        s = Svg(80, 80, seed=81)
        s.add(f'<path d="{poly_d(glyph_path(kind, 40, 41, 30))}" fill="#fff6e0" stroke="{INK}" '
              f'stroke-width="4.5" stroke-linejoin="round"/>')
        s.save("glifo_" + kind)

    s = Svg(190, 130, seed=82)
    s.add(f'<ellipse cx="95" cy="72" rx="86" ry="52" fill="#1a140f" stroke="{INK}" stroke-width="3"/>')
    s.add(f'<ellipse cx="95" cy="62" rx="72" ry="44" fill="{s.rad([(0, "#ffffff"), (.7, "#dcdcdc"), (1, "#8f8f8f")], fx=.4, fy=.3)}" '
          f'stroke="{INK}" stroke-width="3.5"/>')
    s.add('<ellipse cx="70" cy="44" rx="22" ry="9" fill="#fff" opacity=".8"/>')
    s.save("boton_grande")

    s = Svg(1240, 420, seed=83)
    shape(s, rrect(10, 10, 1220, 400, 40), s.lin([(0, "#97a07a"), (.5, "#717c5d"), (1, "#3c4532")]), sw=5)
    shape(s, rrect(34, 34, 1172, 352, 28), "none", INK, 2.5, .5)
    for x in range(70, 1200, 90):
        rivet(s, x, 30, 6)
        rivet(s, x, 390, 6)
    s.save("consola_cerca")

    s = Svg(130, 130, seed=84)
    circle(s, 65, 65, 58, s.lin([(0, "#e8c07a"), (1, "#5e3f1c")], 0, 0, 1, 1), INK, 4)
    circle(s, 65, 65, 44, "#c0442e", INK, 3)
    line(s, [(46, 46), (84, 84)], "#fff6e0", 10, amp=.3)
    line(s, [(84, 46), (46, 84)], "#fff6e0", 10, amp=.3)
    s.save("cerrar")

    s = Svg(260, 260, seed=85)
    circle(s, 130, 136, 116, "#000", op=.3)
    circle(s, 130, 130, 116, s.lin([(0, "#e8c07a"), (1, "#5e3f1c")], 0, 0, 1, 1), INK, 5)
    circle(s, 130, 130, 92, s.rad([(0, "#a8d870"), (1, "#4f7a2a")], fx=.4, fy=.35), INK, 4)
    s.add(f'<path d="M108,84 L182,130 L108,176Z" fill="#fff6e0" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    for i in range(12):
        a = 2 * math.pi * i / 12
        rivet(s, 130 + 104 * math.cos(a), 130 + 104 * math.sin(a), 4.5)
    s.save("boton_jugar")

    s = Svg(120, 120, seed=86)
    teeth = []
    for i in range(24):
        a = math.radians(i * 15)
        r = 52 if (i // 2) % 2 == 0 else 42
        teeth.append((60 + r * math.cos(a), 60 + r * math.sin(a)))
    s.add(f'<path d="{poly_d(teeth)}" fill="{s.lin([(0, "#cfd6d0"), (1, "#6a726c")])}" stroke="{INK}" stroke-width="3.5"/>')
    circle(s, 60, 60, 18, "#2a1d15", INK, 3)
    s.save("boton_opciones")

    s = Svg(150, 120, seed=87)
    s.add('<g transform="translate(10 10) scale(.85)">')
    draw_blub(s)
    s.add('</g>')
    for i, (c, k) in enumerate((("#e0503a", "circulo"), ("#f2c33a", "estrella"), ("#3f8fd8", "cuadrado"))):
        s.add(f'<path d="{poly_d(glyph_path(k, 116, 22 + i * 36, 14))}" fill="{c}" stroke="{INK}" stroke-width="2.5"/>')
    s.save("icono_blub_colores")
