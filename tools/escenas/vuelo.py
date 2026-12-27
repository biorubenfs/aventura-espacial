"""Primera versión de scenes/parte2/vuelo.tscn (P2E1, simulador de vuelo).

Las posiciones del panel coinciden con tools/arte_vuelo.py (GAUGE, BOWL, RADAR...).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tscn import C, V, Escena  # noqa: E402

e = Escena("Vuelo", "res://scripts/parte2/vuelo.gd")
# exterior: lo lejano apenas se mueve
e.sprite("Fondo", "parte1/espacio", (960, 540), unique=True, scale=V(1.08, 1.08))
e.sprite("Planeta", "parte1/planeta", (1550, 470), unique=True, scale=V(0.3, 0.3), modulate=C(0.85, 0.85, 0.9))
e.sprite("Estacion", "parte2/estacion_servicio", (960, 360), unique=True, scale=V(0.06, 0.06))
e.sprite("Cometa", "comun/cometa", (-200, 200), unique=True, visible="false", material=e.additive())
# lo que viene hacia la pantalla; origen en el centro de la ventana
e.node("Mundo", "Node2D", unique=True, position=V(960, 380))
e.node("Estrellas", "Node2D", "Mundo", unique=True, script=e.res("Script", "res://scripts/parte2/starfield.gd"))
e.node("Peligros", "Node2D", "Mundo", unique=True)
e.node("Niebla", "ColorRect", unique=True, offset_right="1920.0", offset_bottom="720.0", mouse_filter="2",
       color=C(0.86, 0.66, 0.5, 0))
e.sprite("Flecha", "parte2/flecha_pista", (960, 380), unique=True, visible="false")
# cabina y panel de mandos
e.node("Cabina", "Node2D", unique=True)
e.sprite("Marco", "parte2/cabina", (960, 540), "Cabina")
e.sprite("Indicador", "parte2/indicador_combustible", (250, 900), "Cabina")
e.sprite("Aguja", "parte2/aguja_combustible", (250, 900), "Cabina", origin=(15, 105), unique=True)
e.sprite("LuzReserva", "parte2/luz_radar", (345, 805), "Cabina", unique=True, material=e.additive(),
         modulate=C(1, 0.35, 0.25), scale=V(0.7, 0.7))
e.sprite("PeceraAgua", "parte2/pecera_agua", (500, 935), "Cabina")
e.sprite("Blub", "personajes/blub/blub", (500, 925), "Cabina", unique=True, scale=V(0.8, 0.8))
e.sprite("PeceraCristal", "parte2/pecera_cristal", (500, 935), "Cabina")
e.sprite("Radar", "parte2/radar", (730, 905), "Cabina")
for name, pos in [("LuzArriba", (730, 835)), ("LuzAbajo", (730, 975)), ("LuzIzq", (660, 905)),
                  ("LuzDer", (800, 905))]:
    e.sprite(name, "parte2/luz_radar", pos, "Cabina", unique=True, material=e.additive(), scale=V(0.6, 0.6))
e.sprite("Ruta", "parte2/ruta_vuelo", (960, 778), "Cabina")
e.sprite("Navecita", "parte2/navecita", (790, 778), "Cabina", unique=True)
e.sprite("Mando", "parte2/mando", (960, 1020), "Cabina", origin=(55, 205), unique=True)
e.sprite("Muneco", "parte2/muneco_muelle", (1180, 700), "Cabina", origin=(55, 182), unique=True)
for name, art, pos in [("BotonRojo", "boton_rojo", (1290, 905)), ("BotonVerde", "boton_verde", (1395, 905)),
                       ("BotonAmarillo", "boton_amarillo", (1500, 905))]:
    e.sprite(name, "parte2/" + art, pos, "Cabina", unique=True)
e.sprite("Palanca", "parte2/palanca_panel", (1610, 990), "Cabina", origin=(35, 175), unique=True,
         rotation="0.45")
e.sprite("Claxon", "parte2/claxon", (1795, 862), "Cabina", unique=True, scale=V(0.85, 0.85))
# dibujos que enseñan a pilotar (flechas y ratón)
e.node("Controles", "Node2D", unique=True, position=V(960, 400))
e.sprite("Teclas", "parte2/controles_teclas", (-220, 0), "Controles")
e.sprite("Raton", "parte2/controles_raton", (230, 0), "Controles")
e.sprite("Vineta", "comun/vineta", (960, 540))
e.save("scenes/parte2/vuelo.tscn")
