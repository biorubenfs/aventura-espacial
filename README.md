# Blub vuelve a casa

Aventura gráfica point-and-click para peques de ~5 años, con estética de chatarra
espacial dibujada a mano. Hecha con Godot 4.8 (GDScript, renderizador *Compatibility*
para que funcione en GPUs integradas).

## Ejecutar

```bash
./jugar.sh                 # jugar (F11: pantalla completa)
.tools/godot -e --path .   # abrir el editor de Godot
```

`.tools/godot` es un enlace duro al ejecutable de `../laberinto-3d/.tools/godot`
(Godot 4.8 estable para Linux).

## Qué hay ## Qué hay ahora

Una demo jugable del primer escenario: **el puente de mando**. Duna se despierta y ve que Blub,
la criatura del tarro, está triste mirando por la ventana.

1. Coge el trapo del perchero y limpia el telescopio: al mirar, descubre el planeta de Blub.
2. Blub enseña un código de colores; repítelo en la consola para poner rumbo a su casa.
3. Se va la luz… hay que buscar a Tuerca en la sala de máquinas (¡continuará!).

También hay juguetes (radio para bailar, cometas, la lámpara) y pistas si pasa un rato sin avanzar.
Las opciones para adultos se abren manteniendo pulsado el engranaje del menú 3 segundos.

Toda la documentación para el desarrollo está en `CLAUDE.md` y `docs/`.

onido provisionales

Todo se genera por código; no hacen falta programas externos:

```bash
python3 tools/generar_arte.py      # assets/art/**/*.svg
python3 tools/generar_sonidos.py   # assets/sfx/*.wav
```

Para usar arte real basta con sustituir los archivos manteniendo nombre y tamaño.

## Estructura

```
scenes/                 Escenas (.tscn): menú, Duna, escenarios por parte
scripts/autoload/       Estado de partida, ajustes, audio, diálogo, cambio de escena, pistas
scripts/componentes/    Hotspot, Character, Scenario, InventoryBar
scripts/parte1/         Lógica de cada escenario
data/textos/textos.csv  Todas las frases (subtítulos y voces)
tools/                  Generadores de arte y sonido provisionales
tests/                  Pruebas de lógica
```

## Versión web

Cada push a `main` exporta el juego a web y lo publica en GitHub Pages
(`.github/workflows/pages.yml`). Funciona en navegadores de escritorio (Chrome, Firefox, Edge).

## Pruebas

```bash
.tools/godot --headless --path . --script res://tests/test_runner.gd
./jugar.sh res://scenes/parte1/puente.tscn -- --demo=Perchero,Telescopio,Blub,consola:0-1-3 --shot=/tmp/captura.png --shot-delay=50
./jugar.sh --print-fps     # medir rendimiento
```
