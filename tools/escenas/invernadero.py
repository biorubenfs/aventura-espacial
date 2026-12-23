"""Primera versión de scenes/parte1/invernadero.tscn (P1E3). Posiciones: tools/arte_invernadero.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tscn import C, SUELO_NAVE, V, Escena  # noqa: E402

FRUITS = [(-70, -250), (10, -300), (80, -230)]

e = Escena("Invernadero", "res://scripts/parte1/invernadero.gd")
e.sprite("EstrellaCercana", "parte1/estrella_cercana", (1000, 380), unique=True)
e.sprite("Pared", "parte1/pared_invernadero", (960, 540), material=e.grime())
e.sprite("Persiana", "parte1/persiana", (1000, 180), origin=(270, 0), unique=True)
e.sprite("Ventana", "parte1/ventana", (1000, 380))
e.sprite("BotonPersiana", "parte1/boton_persiana", (1340, 470), unique=True)
e.sprite("PasilloMaquinas", "parte1/pasillo_maquinas", (100, 868), origin=(120, 536), scale=V(0.85, 0.85),
         unique=True)
e.sprite("Escalera", "parte1/escalera", (360, 872), origin=(70, 796), unique=True)
e.sprite("EstanteFlores", "parte1/estante_flores", (640, 655))
e.node("Flores", "Node2D", unique=True)
for i in range(5):
    e.sprite(f"Flor{i}", f"parte1/flor{i + 1}", (520 + 60 * i, 648), "Flores", origin=(35, 116))
e.sprite("PanelPalancas", "parte1/panel_palancas", (1520, 560), unique=True)
for i in range(3):
    e.sprite(f"Palanca{i}", "parte1/palanca", (1450 + 70 * i, 580), origin=(25, 120), unique=True)
e.sprite("Escotilla", "parte1/escotilla", (1770, 470), unique=True)
e.node("Profundidad", "Node2D", y_sort_enabled="true")
e.sprite("Regadera", "parte1/regadera", (860, 900), "Profundidad", origin=(75, 106), unique=True)
e.node("Planta", "Node2D", "Profundidad", unique=True, position=V(1030, 900))
e.sprite("Mustia", "parte1/planta_mustia", (0, 0), "Profundidad/Planta", origin=(150, 416), unique=True)
e.sprite("Crecida", "parte1/planta_crecida", (0, 0), "Profundidad/Planta", origin=(150, 416), unique=True,
         visible="false")
for i, (x, y) in enumerate(FRUITS):
    e.sprite(f"Fruta{i}", "parte1/fruta", (x, y), "Profundidad/Planta", unique=True, visible="false")
e.sprite("RegaderaVieja", "parte1/regadera_vieja", (1210, 912), "Profundidad", origin=(75, 106), unique=True)
e.node("Helecho", "Node2D", "Profundidad", unique=True, position=V(1330, 890))
e.sprite("Sprite", "parte1/helecho", (0, 0), "Profundidad/Helecho", origin=(110, 256))
e.sprite("Mariquita", "parte1/mariquita", (-40, -150), "Profundidad/Helecho", unique=True)
e.sprite("Hoja", "parte1/hoja", (-30, -140), "Profundidad/Helecho", unique=True, visible="false")
e.inst("Duna", "res://scenes/comun/duna.tscn", "Profundidad", unique=True, position=V(500, 940))
e.sprite("RayoLuz", "parte1/rayo_luz", (1000, 380), origin=(260, 0), unique=True, material=e.additive(),
         visible="false")
e.sprite("PrimerPlanoIzq", "comun/primer_plano_izq", (0, 820), origin=(0, 0))
e.sprite("PrimerPlanoDer", "comun/primer_plano_der", (1620, 820), origin=(0, 0))
e.sprite("Vineta", "comun/vineta", (960, 540))
e.node("Luz", "CanvasModulate", unique=True, color=C(0.62, 0.62, 0.7))
e.walk_area(SUELO_NAVE)
e.entries({"Inicio": ((500, 940), 1), "DesdeMaquinas": ((240, 940), 1), "DesdePuente": ((420, 945), 1)})
e.node("Puntos", "Node2D")
P = "../../"
e.spot("Pasillo", (100, 640), ("rect", 200, 460), P + "PasilloMaquinas", (220, 940), -1)
e.spot("Escalera", (360, 480), ("rect", 150, 780), P + "Escalera", (420, 935), -1)
for i in range(5):
    e.spot(f"Flor{i}", (520 + 60 * i, 585), ("rect", 60, 120), P + f"Flores/Flor{i}", None, 1,
           pick_priority="1", instant="true")
e.spot("Regadera", (860, 850), ("rect", 160, 120), P + "Profundidad/Regadera", (770, 935), 1, pick_priority="1")
e.spot("Planta", (1030, 700), ("rect", 280, 400), P + "Profundidad/Planta", (900, 940), 1)
e.spot("Ventana", (1000, 380), ("rect", 560, 420), P + "Persiana", (1000, 925), 1)
e.spot("BotonPersiana", (1340, 470), ("rect", 110, 150), P + "BotonPersiana", (1280, 925), 1, pick_priority="1")
e.spot("RegaderaVieja", (1210, 860), ("rect", 160, 110), P + "Profundidad/RegaderaVieja", (1110, 948), 1,
       pick_priority="1")
e.spot("Helecho", (1330, 760), ("rect", 210, 260), P + "Profundidad/Helecho", None, 1, instant="true")
for i in range(3):
    e.spot(f"Palanca{i}", (1450 + 70 * i, 520), ("rect", 66, 220), P + f"Palanca{i}", (1500, 930), 1,
           pick_priority="1")
e.spot("Escotilla", (1770, 470), ("circle", 160), P + "Escotilla", (1700, 930), 1)
e.save("scenes/parte1/invernadero.tscn")
