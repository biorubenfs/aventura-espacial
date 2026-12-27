"""Primera versión de scenes/parte2/despegue.tscn (fin de la Parte 2). Usa el script del despegue de
la Parte 1 con otros valores en sus @export."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tscn import C, V, Escena  # noqa: E402

e = Escena("Despegue", "res://scripts/parte1/despegue.gd")
e.sprite("Espacio", "parte1/espacio", (960, 540))
e.sprite("Planeta", "parte1/planeta", (300, 260), scale=V(0.6, 0.6))
e.sprite("Estacion", "parte2/estacion_servicio", (640, 600), unique=True, scale=V(1.3, 1.3))
e.node("Nave", "Node2D", unique=True, position=V(1235, 545))
e.sprite("Llama", "parte1/llama", (-220, 0), "Nave", origin=(240, 60), unique=True, visible="false")
e.sprite("Cuerpo", "parte1/nave_exterior", (0, 0), "Nave")
e.sprite("Vineta", "comun/vineta", (960, 540))
e.node("UI", "CanvasLayer", layer="5")
e.node("Mapa", "Node2D", "UI", unique=True, visible="false")
e.node("Fondo", "ColorRect", "UI/Mapa", offset_right="1920.0", offset_bottom="1080.0", color=C(0.05, 0.04, 0.03, 0.8))
e.sprite("Hoja", "parte1/mapa", (960, 520), "UI/Mapa", scale=V(3.2, 3.2))
e.sprite("Ruta", "parte1/ruta", (960, 520), "UI/Mapa", scale=V(3.2, 3.2))
# estrella 0 del mapa: lienzo (90, 42) -> desde el centro (150, 115): (-60, -73) * 3.2
e.sprite("Brillo", "comun/brillo", (768, 286), "UI/Mapa", unique=True, visible="false", material=e.additive(),
         modulate=C(1, 0.9, 0.4, 0.8), scale=V(4, 4))
e.sprite("Estrella", "parte1/estrella_mapa", (768, 286), "UI/Mapa", unique=True, visible="false", scale=V(3.2, 3.2))
e.node("Titulo", "Label", "UI", unique=True, visible="false", offset_left="360.0", offset_top="860.0",
       offset_right="1560.0", offset_bottom="1000.0",
       **{"theme_override_colors/font_color": C(1, 0.94, 0.78), "theme_override_colors/font_outline_color":
          C(0.17, 0.11, 0.08), "theme_override_constants/outline_size": "18",
          "theme_override_font_sizes/font_size": "84"}, text='"P2_DESPEGUE_FIN"', horizontal_alignment="1")
# valores de esta parte en el nodo raíz
e.nodes[0] += "\n" + "\n".join([
    'next_scene = "res://scenes/parte3/playa.tscn"', "star_index = 1", 'part_flag = "parte2_completa"',
    'album_id = "p2_despegue"', 'count_key = "P2_DESPEGUE_CUENTA"', 'bye_key = "P2_DESPEGUE_ADIOS"',
    'star_key = "P2_DESPEGUE_ESTRELLA"'])
e.save("scenes/parte2/despegue.tscn")
