#!/usr/bin/env python3
"""Genera el arte vectorial (SVG) provisional del juego.

Todo se dibuja por código con trazos ligeramente temblorosos para imitar un
estilo hecho a mano: chapa oxidada, remaches, tuberías y tonos ocres.
El arte final puede sustituir cualquier archivo manteniendo nombre, lienzo y pivote
(ver docs/estilo-visual.md).

Módulos:
  arte_base.py        paleta, clase Svg y trazos a mano
  arte_comun.py       interfaz y efectos comunes
  arte_personajes.py  Duna, Tuerca y Blub por piezas
  arte_nave.py        interior de la nave (paredes, muebles, objetos)
  arte_puente.py      objetos de P1E1 y piezas de interfaz nuevas
  arte_menu.py        botones del menú principal y de pausa
  arte_vuelo.py       simulador de vuelo (P2E1)
  arte_estacion.py    estación de servicio (P2E2, P2E3) y Gasolin

Uso (desde la raíz del proyecto):  python3 tools/generar_arte.py
"""
import os

import arte_base
import arte_comun
import arte_nave
import arte_personajes
import arte_puente
import arte_maquinas
import arte_invernadero
import arte_menu
import arte_vuelo
import arte_estacion
from arte_base import BIG_PORT, SMALL_PORT, set_folder


def main():
    set_folder("comun")
    arte_comun.misc()
    arte_puente.interfaz()
    arte_menu.todo()

    set_folder("personajes/duna")
    arte_personajes.duna()
    set_folder("personajes/tuerca")
    arte_personajes.tuerca()
    set_folder("personajes/blub")
    arte_personajes.blub()
    set_folder("personajes/retratos")
    arte_personajes.portraits()

    set_folder("parte1")
    arte_nave.space()
    arte_nave.planet()
    arte_nave.wall("pared_puente", poster=False, pegboard=False)
    arte_nave.porthole("ojo_buey_grande", BIG_PORT[2], 45, 16, 6)
    arte_nave.porthole("ojo_buey_peque", SMALL_PORT[2], 26, 10, 7)
    arte_nave.console()
    arte_nave.btn()
    arte_nave.screens()
    arte_nave.lamp()
    arte_nave.jar()
    # sala de máquinas (P1E2), del prototipo
    arte_nave.pipe()
    arte_nave.needle()
    arte_nave.bulb()
    arte_nave.patch()
    arte_nave.wrench()
    # puente de mando (P1E1)
    arte_puente.puerta()
    arte_puente.puerta("puerta_puente", "estrella")
    arte_puente.puerta("puerta_invernadero", "hoja")
    arte_puente.estante_radio()
    arte_puente.perchero_trapo()
    arte_puente.telescopio()
    arte_puente.planeta_blub()
    arte_puente.vista_telescopio()
    arte_puente.mapa_ruta()
    # sala de máquinas (P1E2)
    arte_nave.wall("pared_maquinas", poster=False, pegboard=False, ports=False, gauges=False, seed=21,
                   tint=("#2e2a22", "#463c2c", "#3a3024"))
    arte_maquinas.todo()
    # invernadero (P1E3), trampilla del puente y despegue
    arte_invernadero.todo()
    # simulador de vuelo (P2E1)
    set_folder("parte2")
    arte_vuelo.todo()
    # estación de servicio (P2E2, P2E3) y Gasolin
    arte_estacion.todo()
    print("Arte generado en", os.path.normpath(arte_base.OUT))


if __name__ == "__main__":
    main()
