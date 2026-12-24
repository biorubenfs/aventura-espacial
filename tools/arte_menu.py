"""Botones del menú principal y del menú de pausa.

Todos son ruedas de latón con remaches y un dibujo blanco en el centro, de la misma familia
que boton_jugar. El texto (la palabra) lo pone el juego debajo, así se pueden traducir.

  menu_<nombre>.svg  200x200, centro (100, 100)
  boton_pausa.svg    110x110, el que se ve siempre arriba a la derecha durante el juego
"""
import math

from arte_base import INK, Svg, circle, line, poly_d, rivet, rrect, shape, star4

WHITE = "#fff6e0"


def _rueda(s, size, inner, rivets=10):
    c = size / 2
    R = c - 8
    circle(s, c, c + 5, R, "#000", op=.3)
    circle(s, c, c, R, s.lin([(0, "#e8c07a"), (1, "#5e3f1c")], 0, 0, 1, 1), INK, 5)
    circle(s, c, c, R * .8, s.rad([(0, inner[0]), (1, inner[1])], fx=.4, fy=.35), INK, 4)
    for i in range(rivets):
        a = 2 * math.pi * i / rivets
        rivet(s, c + R * .9 * math.cos(a), c + R * .9 * math.sin(a), size / 55)


def _icono(s, d):
    s.add(f'<path d="{d}" fill="{WHITE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')


def _play(s):
    _icono(s, "M82,64 L142,100 L82,136Z")


def _estrella(s):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = 46 if i % 2 == 0 else 20
        pts.append((100 + r * math.cos(a), 104 + r * math.sin(a)))
    _icono(s, poly_d(pts))
    s.add(f'<path d="{poly_d(star4(146, 58, 16, .28))}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')


def _engranaje(s):
    teeth = []
    for i in range(32):
        a = math.radians(i * 360 / 32)
        r = 48 if (i // 2) % 2 == 0 else 37
        teeth.append((100 + r * math.cos(a), 100 + r * math.sin(a)))
    _icono(s, poly_d(teeth))
    circle(s, 100, 100, 15, "#4a525a", INK, 4)


def _puerta(s):
    # marco y puerta entreabierta con una flecha que sale
    shape(s, rrect(62, 52, 58, 98, 6), "#3a2a1e", INK, 5, amp=.6)
    _icono(s, "M62,52 L100,62 L100,144 L62,150Z")
    circle(s, 92, 104, 4.5, INK)
    line(s, [(112, 100), (150, 100)], WHITE, 12, amp=.2)
    _icono(s, "M140,82 L162,100 L140,118Z")


def _casa(s):
    _icono(s, "M100,52 L152,98 L138,98 L138,148 L62,148 L62,98 L48,98Z")
    shape(s, rrect(88, 114, 24, 34, 4), "#3a2a1e", INK, 4, amp=.4)


def _si(s):
    line(s, [(66, 104), (92, 132), (140, 72)], INK, 26, amp=.2)
    line(s, [(66, 104), (92, 132), (140, 72)], WHITE, 14, amp=.2)


def _no(s):
    for a, b in (((70, 70), (130, 130)), ((130, 70), (70, 130))):
        line(s, [a, b], INK, 26, amp=.2)
        line(s, [a, b], WHITE, 14, amp=.2)


VERDE = ("#a8d870", "#4f7a2a")
AZUL = ("#8cc6ec", "#2f5f8f")
GRIS = ("#b9c2bd", "#56605a")
ROJO = ("#e88a6a", "#9a3220")
OCRE = ("#f0cf7a", "#9a6a22")


def todo():
    for name, inner, icon, seed in (
            ("menu_continuar", VERDE, _play, 90),
            ("menu_nueva", AZUL, _estrella, 91),
            ("menu_opciones", GRIS, _engranaje, 92),
            ("menu_salir", ROJO, _puerta, 93),
            ("menu_inicio", OCRE, _casa, 94),
            ("menu_si", VERDE, _si, 95),
            ("menu_no", ROJO, _no, 96)):
        s = Svg(200, 200, seed=seed)
        _rueda(s, 200, inner)
        icon(s)
        s.save(name)

    # botón de pausa: dos barras sobre latón
    s = Svg(110, 110, seed=97)
    _rueda(s, 110, OCRE, rivets=8)
    for x in (42, 60):
        shape(s, rrect(x, 36, 12, 38, 4), WHITE, INK, 3.5, amp=.3, sketch=False)
    s.save("boton_pausa")
