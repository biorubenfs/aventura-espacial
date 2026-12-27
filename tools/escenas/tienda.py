"""Primera versión de scenes/parte2/tienda.tscn (P2E3). Posiciones: tools/arte_estacion.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tscn import C, V, Escena  # noqa: E402

e = Escena("Tienda", "res://scripts/parte2/tienda.gd")
e.sprite("Pared", "parte2/pared_tienda", (960, 540))
e.sprite("Estante", "parte2/estante_tienda", (500, 600))
e.sprite("Cable", "parte2/cable", (520, 702), unique=True, scale=V(0.85, 0.85))
e.sprite("Enchufe", "parte2/enchufe", (1190, 560), unique=True)
e.sprite("Reloj", "parte2/reloj_cuco", (1350, 300), unique=True)
e.sprite("Pajarito", "parte2/pajarito", (1350, 241), unique=True, scale=V(0.1, 0.1), visible="false")
e.sprite("Tablero", "parte2/tablero", (1700, 560), unique=True)
e.sprite("TapaTablero", "parte2/tapa_tablero", (1700, 560), unique=True)
e.node("CableGasolin", "Line2D", unique=True, visible="false", width="8.0", default_color=C(0.88, 0.38, 0.23),
       joint_mode="2", begin_cap_mode="2", end_cap_mode="2")
e.node("Profundidad", "Node2D", y_sort_enabled="true")
e.inst("Gasolin", "res://scenes/comun/gasolin.tscn", "Profundidad", unique=True, position=V(1010, 822))
e.node("Mostrador", "Node2D", "Profundidad", unique=True, position=V(1000, 885))
e.sprite("Sprite", "parte2/mostrador", (0, 0), "Profundidad/Mostrador", origin=(230, 226))
e.sprite("Radio", "parte2/radio_tienda", (-170, -215), "Profundidad/Mostrador", origin=(65, 86), unique=True)
e.sprite("Campanita", "parte2/campanita", (170, -213), "Profundidad/Mostrador", origin=(35, 58), unique=True)
e.sprite("Maquina", "parte2/maquina_chuches", (1400, 885), "Profundidad", origin=(100, 386), unique=True)
e.sprite("Chicle", "parte2/chicle", (1400, 790), "Profundidad", unique=True, visible="false",
         z_index="1")
e.inst("Duna", "res://scenes/comun/duna.tscn", "Profundidad", unique=True, position=V(420, 950))
e.sprite("PrimerPlanoIzq", "comun/primer_plano_izq", (0, 820), origin=(0, 0))
e.sprite("PrimerPlanoDer", "comun/primer_plano_der", (1620, 820), origin=(0, 0))
e.sprite("Vineta", "comun/vineta", (960, 540))
e.walk_area([(60, 880), (1860, 880), (1900, 1010), (20, 1010)])
e.entries({"Inicio": ((420, 950), 1), "DesdeEstacion": ((300, 940), 1)})
e.node("Puntos", "Node2D")
P = "../../"
e.spot("Puerta", (190, 650), ("rect", 200, 440), "", (260, 930), -1)
# El cable es pequeño y Tuerca suele quedarse delante del estante: gana a su zona de toque (3).
e.spot("Cable", (520, 702), ("rect", 120, 100), P + "Cable", (440, 930), 1, pick_priority="4")
e.spot("Gasolin", (1010, 580), ("rect", 210, 250), P + "Profundidad/Gasolin", (880, 935), 1, pick_priority="1")
e.spot("Radio", (830, 630), ("rect", 140, 100), P + "Profundidad/Mostrador/Radio", None, 1, pick_priority="2",
       instant="true")
e.spot("Campanita", (1170, 640), ("rect", 100, 90), P + "Profundidad/Mostrador/Campanita", None, 1,
       pick_priority="2", instant="true")
e.spot("Reloj", (1350, 300), ("rect", 160, 240), P + "Reloj", None, 1, instant="true")
e.spot("Maquina", (1400, 690), ("rect", 200, 380), P + "Profundidad/Maquina", None, 1, instant="true")
e.spot("Tablero", (1700, 560), ("rect", 300, 300), P + "Tablero", (1620, 930), 1)
e.save("scenes/parte2/tienda.tscn")
