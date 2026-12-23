"""Interfaz, efectos y piezas comunes a todos los escenarios."""
import math

from arte_base import *  # noqa: F401,F403


# ------------------------------------------------------------- interfaz y fx
def misc():
    s = Svg(64, 64)
    s.add(f'<circle cx="32" cy="32" r="32" fill="{s.rad([(0, "#fff", 1), (.4, "#fff", .5), (1, "#fff", 0)])}"/>')
    s.save("brillo")

    s = Svg(48, 48)
    s.add(f'<circle cx="24" cy="24" r="22" fill="{s.rad([(0, "#fff", .6), (1, "#fff", 0)])}"/>')
    s.add(f'<path d="{poly_d(star4(24, 24, 22, .22))}" fill="#ffffff"/>')
    s.add(f'<path d="{poly_d(star4(24, 24, 10, .3))}" fill="#fff8d8"/>')
    s.save("chispa")

    s = Svg(120, 120)
    s.add('<circle cx="60" cy="60" r="50" fill="none" stroke="#ead9b0" stroke-width="6" opacity=".9"/>')
    s.save("anillo")

    s = Svg(320, 60)
    s.add(f'<path d="M0,29 L282,16 L282,44 L0,31Z" fill="{s.lin([(0, "#fff", 0), (1, "#e8fbff", .85)], 0, 0, 1, 0)}"/>')
    s.add(f'<circle cx="290" cy="30" r="26" fill="{s.rad([(0, "#fff", .8), (1, "#bdf4ff", 0)])}"/>')
    s.add('<circle cx="290" cy="30" r="9" fill="#ffffff"/>')
    s.save("cometa")

    s = Svg(1920, 1080)
    s.add(f'<rect width="1920" height="1080" fill="{s.rad([(0, "#000", 0), (.62, "#000", 0), (1, "#120a05", .62)], cx=.5, cy=.45, r=.72)}"/>')
    s.save("vineta")

    # bocadillo de pensamiento: 230x200
    s = Svg(230, 200, seed=40)
    lumps = [(115, 80, 62), (60, 90, 44), (170, 88, 46), (85, 48, 40), (148, 46, 42), (115, 118, 40)]
    for x, y, r in lumps:
        circle(s, x, y, r, INK)
    for x, y, r in lumps:
        circle(s, x, y, r - 4, "#f6ecd2")
    for x, y, r in [(52, 160, 14), (30, 184, 9)]:
        circle(s, x, y, r, "#f6ecd2", INK, 3.5)
    s.save("bocadillo")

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
    s.save("hueco_inventario")

    # cursores
    arrow = [(6, 4), (6, 46), (17, 36), (25, 54), (33, 50), (25, 33), (40, 33)]
    for name, fill in (("cursor", "#f3e6c4"), ("cursor_activo", "#ffd66b")):
        s = Svg(64, 64, seed=42)
        s.add(f'<path d="{poly_d([(x + 2, y + 3) for x, y in arrow])}" fill="#000" opacity=".35"/>')
        s.add(f'<path d="{poly_d(arrow)}" fill="{fill}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
        if name == "cursor_activo":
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
    s.save("primer_plano_izq")
    s = Svg(300, 260, seed=44)
    shape(s, rrect(90, 120, 230, 160, 6), s.lin([(0, "#3e2d1e"), (1, "#1a120c")]), "#0d0906", 4)
    line(s, [(100, 130), (310, 270)], "#0d0906", 5, .8)
    line(s, [(310, 130), (100, 270)], "#0d0906", 5, .8)
    line(s, [(96, 126), (310, 126)], "#d6ad6b", 2.5, .3)
    for r in (46, 34, 22):
        s.add(f'<ellipse cx="70" cy="232" rx="{r + 14}" ry="{r * .45:.0f}" fill="none" stroke="#120c08" stroke-width="9"/>')
    s.add('<ellipse cx="70" cy="226" rx="60" ry="20" fill="none" stroke="#6b3a24" stroke-width="3" opacity=".5"/>')
    s.save("primer_plano_der")
