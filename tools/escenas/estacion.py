"""Primera versión de scenes/parte2/estacion.tscn (P2E2). Posiciones: tools/arte_estacion.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tscn import C, V, Escena  # noqa: E402

TANK_X = [1230, 1335, 1440]
TANKS = ["rojo", "amarillo", "azul"]
PANEL_X = [1570, 1710, 1840]
PANEL_Y = 330

e = Escena("Estacion", "res://scripts/parte2/estacion.gd")
e.sprite("Fondo", "parte2/fondo_estacion", (960, 540))
# túnel de lavado con sus rodillos
e.sprite("TunelLavado", "parte2/tunel_lavado", (150, 870), origin=(150, 396), unique=True)
for i, x in enumerate([70, 230]):
    e.sprite(f"Rodillo{i}", "parte2/rodillo", (x, 730), unique=True, region_enabled="true",
             region_rect="Rect2(0, 0, 50, 240)", texture_repeat="2")
# nave aparcada
e.node("Nave", "Node2D", unique=True, position=V(640, 690))
e.sprite("Patas", "parte2/patas_nave", (0, 140), "Nave")
e.sprite("Cuerpo", "parte1/nave_exterior", (0, 0), "Nave")
e.sprite("Tapa", "parte2/tapa_deposito", (-10, 70), "Nave", unique=True)
# surtidor bajo su marquesina
e.sprite("Marquesina", "parte2/marquesina", (1000, 870), origin=(160, 466))
e.sprite("Surtidor", "parte2/surtidor", (1000, 875), origin=(85, 296), unique=True)
e.sprite("PantallaSurtidor", "parte2/pantalla_surtidor", (1000, 649), unique=True, visible="false")
e.sprite("Manguera", "parte2/manguera", (1072, 690), origin=(14, 0), unique=True)
e.sprite("Letrero", "parte2/letrero", (1000, 520), unique=True)
e.sprite("LetreroLuces", "parte2/letrero_luces", (1000, 520), unique=True, material=e.additive(), visible="false")
e.sprite("EstrellaColgando", "parte2/estrella_colgando", (940, 576), origin=(35, 4), unique=True,
         rotation="0.5")
# tanques (el bueno es el amarillo, el del medio)
for i, x in enumerate(TANK_X):
    e.sprite(f"Tanque{i}", f"parte2/tanque_{TANKS[i]}", (x, 800), origin=(50, 266), unique=True)
e.sprite("Liquido", "parte2/liquido", (TANK_X[1], 686), unique=True)
# edificio con la puerta automática y los paneles solares
e.sprite("Edificio", "parte2/edificio", (1710, 850), origin=(210, 556), material=e.grime())
e.sprite("PuertaIzq", "parte2/puerta_hoja", (1602, 754), unique=True)
e.sprite("PuertaDer", "parte2/puerta_hoja", (1658, 754), unique=True, flip_h="true")
for i, x in enumerate(PANEL_X):
    e.sprite(f"Panel{i}", "parte2/panel_solar", (x, PANEL_Y), unique=True)
    e.sprite(f"Polvo{i}", "parte2/polvo_panel", (x, PANEL_Y), unique=True)
e.node("Profundidad", "Node2D", y_sort_enabled="true")
e.sprite("Cepillo", "parte2/cepillo", (330, 875), "Profundidad", origin=(35, 276), unique=True, rotation="0.12")
e.sprite("Muneco", "parte2/muneco", (440, 890), "Profundidad", origin=(75, 396), unique=True)
e.inst("Gasolin", "res://scenes/comun/gasolin.tscn", "Profundidad", unique=True, position=V(1190, 905),
       visible="false")
e.inst("Duna", "res://scenes/comun/duna.tscn", "Profundidad", unique=True, position=V(760, 950))
e.node("Manguerazo", "Line2D", unique=True, visible="false", width="12.0",
       default_color=C(0.24, 0.23, 0.19), joint_mode="2", begin_cap_mode="2", end_cap_mode="2")
e.sprite("Vineta", "comun/vineta", (960, 540))
e.node("Luz", "CanvasModulate", unique=True, color=C(0.78, 0.78, 0.86))
e.walk_area([(60, 880), (1860, 880), (1900, 1010), (20, 1010)])
e.entries({"Inicio": ((760, 950), 1), "DesdeTienda": ((1630, 920), -1)})
e.node("Puntos", "Node2D")
P = "../../"
e.spot("Tunel", (150, 700), ("rect", 260, 330), P + "TunelLavado", (330, 935), -1)
e.spot("Cepillo", (330, 760), ("rect", 100, 260), P + "Profundidad/Cepillo", (420, 930), -1, pick_priority="1")
e.spot("Muneco", (440, 700), ("rect", 150, 380), P + "Profundidad/Muneco", None, 1, instant="true")
e.spot("Blub", (780, 680), ("circle", 60), P + "Nave/Cuerpo", None, 1, pick_priority="1", instant="true")
e.spot("Nave", (640, 720), ("rect", 480, 240), P + "Nave", (700, 935), -1)
e.spot("Surtidor", (1000, 730), ("rect", 170, 290), P + "Surtidor", (900, 935), 1)
e.spot("Manguera", (1078, 770), ("rect", 90, 170), P + "Manguera", (1130, 935), -1, pick_priority="1")
e.spot("Letrero", (1000, 530), ("rect", 190, 140), P + "Letrero", None, 1, instant="true")
for i, x in enumerate(TANK_X):
    e.spot(f"Tanque{i}", (x, 670), ("rect", 100, 260), P + f"Tanque{i}", (x - 70, 925), 1, pick_priority="1")
e.spot("Gasolin", (1190, 760), ("rect", 170, 320), P + "Profundidad/Gasolin", (1060, 935), 1, pick_priority="2")
e.spot("Puerta", (1630, 754), ("rect", 140, 200), P + "PuertaIzq", (1630, 905), 1)
for i, x in enumerate(PANEL_X):
    e.spot(f"Panel{i}", (x, PANEL_Y), ("rect", 140, 100), P + f"Polvo{i}", (x - 130, 935), 1)
e.save("scenes/parte2/estacion.tscn")
