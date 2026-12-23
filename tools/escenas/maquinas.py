"""Primera versión de scenes/parte1/maquinas.tscn (P1E2). Posiciones: tools/arte_maquinas.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tscn import C, SUELO_NAVE, V, Escena  # noqa: E402

PILAS = {"pequena": (44, 70), "mediana": (56, 96), "grande": (70, 124)}
SHELF_X = {"grande": 850, "pequena": 905, "mediana": 962}
SLOT_X = {"pequena": -110, "mediana": -10, "grande": 105}

e = Escena("Maquinas", "res://scripts/parte1/maquinas.gd")
e.sprite("Pared", "parte1/pared_maquinas", (960, 540), material=e.grime())
e.sprite("TuberiasFondo", "parte1/tuberias_fondo", (960, 540))
e.sprite("Puerta", "parte1/puerta_puente", (160, 600), unique=True)
e.sprite("Pasillo", "parte1/pasillo", (1860, 868), origin=(120, 536), scale=V(0.85, 0.85), unique=True)
e.sprite("Estanteria", "parte1/estanteria", (900, 872), origin=(130, 416))
e.sprite("Aceitera", "parte1/aceitera", (835, 566), origin=(55, 96), unique=True)
for name, (w, h) in PILAS.items():
    e.sprite(f"Pila_{name}", f"parte1/pila_{name}", (SHELF_X[name], 696), origin=(4 + w / 2, 10 + h), unique=True)
e.sprite("PanelBotones", "parte1/panel_botones", (1100, 520), unique=True)
# tubería del prototipo, con su manómetro y su fuga
e.node("Tuberia", "Node2D", unique=True, position=V(1150, 70))
e.sprite("Sprite", "parte1/tuberia", (0, 0), "Tuberia", origin=(0, 0))
e.sprite("Aguja", "parte1/aguja", (252, 260), "Tuberia", origin=(30, 40), unique=True, rotation="0.7")
e.sprite("Parche", "parte1/parche", (150, 584), "Tuberia", unique=True, visible="false", scale=V(0.8, 0.8))
e.node("VolanteRojo", "Node2D", "Tuberia", unique=True, position=V(150, 400))
# motor
e.node("Motor", "Node2D", unique=True, position=V(1540, 872), scale=V(0.9, 0.9))
e.sprite("Cuerpo", "parte1/motor", (0, 0), "Motor", origin=(230, 496), material=e.grime())
e.sprite("Volante", "parte1/volante_motor", (125, -371), "Motor", unique=True)
for name, (w, h) in PILAS.items():
    e.sprite(f"Hueco_{name}", f"parte1/pila_{name}", (SLOT_X[name], -146), "Motor",
             origin=(4 + w / 2, 10 + h), unique=True, visible="false")
for i in range(3):
    e.sprite(f"Luz{i}", "parte1/luz_motor", (-120 + i * 50, -76), "Motor", unique=True, visible="false")
# fuego de la caldera
e.node("Caldera", "Node2D", unique=True, position=V(470, 868))
e.sprite("Sprite", "parte1/caldera", (0, 0), "Caldera", origin=(150, 556))
e.sprite("Fuego", "comun/brillo", (0, -150), "Caldera", unique=True, material=e.additive(),
         modulate=C(1, 0.55, 0.2, 0.7), scale=V(2.4, 2))
# suelo con profundidad
e.node("Profundidad", "Node2D", y_sort_enabled="true")
e.node("Gato", "Node2D", "Profundidad", unique=True, position=V(690, 900))
e.sprite("Cola", "parte1/gato_cola", (-78, -40), "Profundidad/Gato", origin=(80, 110), unique=True)
e.sprite("Cuerpo", "parte1/gato", (0, 0), "Profundidad/Gato", origin=(110, 166), unique=True)
e.node("Caja", "Node2D", "Profundidad", unique=True, position=V(1010, 905))
e.sprite("Llave", "parte1/llave_inglesa", (10, -112), "Profundidad/Caja", unique=True, visible="false",
         rotation="-0.4", scale=V(0.8, 0.8))
e.sprite("Cuerpo", "parte1/caja", (0, 0), "Profundidad/Caja", origin=(100, 116))
e.sprite("Tapa", "parte1/caja_tapa", (-96, -104), "Profundidad/Caja", origin=(8, 38), unique=True)
e.inst("Duna", "res://scenes/comun/duna.tscn", "Profundidad", unique=True, position=V(300, 940))
e.inst("Tuerca", "res://scenes/comun/tuerca.tscn", "Profundidad", unique=True, position=V(1170, 950))
e.node("Vapor", "Node2D", unique=True, position=V(1310, 650))
e.sprite("PrimerPlanoIzq", "comun/primer_plano_izq", (0, 820), origin=(0, 0))
e.sprite("PrimerPlanoDer", "comun/primer_plano_der", (1620, 820), origin=(0, 0))
e.sprite("Vineta", "comun/vineta", (960, 540))
e.node("Luz", "CanvasModulate", unique=True, color=C(0.6, 0.58, 0.64))
e.walk_area(SUELO_NAVE)
e.entries({"Inicio": ((300, 940), 1), "DesdePuente": ((300, 940), 1), "DesdeInvernadero": ((1700, 935), -1)})
e.node("Puntos", "Node2D")
P = "../../"
e.spot("Puerta", (160, 600), ("rect", 200, 380), P + "Puerta", (250, 940), -1)
e.spot("Pasillo", (1860, 640), ("rect", 200, 460), P + "Pasillo", (1790, 930), 1)
e.spot("Caldera", (470, 620), ("rect", 280, 480), P + "Caldera", (590, 935), -1)
e.spot("Gato", (690, 840), ("rect", 210, 140), P + "Profundidad/Gato", (590, 950), 1, pick_priority="1")
e.spot("Aceitera", (835, 520), ("rect", 120, 110), P + "Aceitera", (860, 925), 1, pick_priority="1")
for name, (w, h) in PILAS.items():
    e.spot(f"Pila_{name}", (SHELF_X[name], 696 - h / 2), ("rect", w + 16, h + 20), P + f"Pila_{name}",
           (900, 925), 1, pick_priority="2")
e.spot("Caja", (1010, 840), ("rect", 210, 140), P + "Profundidad/Caja", (930, 948), 1, pick_priority="1")
e.spot("PanelBotones", (1100, 520), ("rect", 240, 100), P + "PanelBotones", (1080, 925), 1)
e.spot("TuercaSentado", (1170, 860), ("rect", 220, 230), P + "Profundidad/Tuerca/Rig", (1060, 952), 1,
       pick_priority="1")
e.spot("Volante", (1300, 470), ("circle", 50), P + "Tuberia", (1240, 925), 1, pick_priority="1")
e.spot("Tuberia", (1300, 560), ("rect", 110, 560), P + "Tuberia", (1240, 925), 1)
e.spot("Motor", (1540, 680), ("rect", 410, 420), P + "Motor", (1420, 945), 1)
e.save("scenes/parte1/maquinas.tscn")
