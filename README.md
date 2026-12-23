# Aventura Espacial (prototipo)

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

## Qué hay en el prototipo

Una sala: el puente de mando de la nave. El robot camina hasta donde haces clic.

| Objeto | Qué pasa |
|---|---|
| Tubería que pierde vapor | Sin herramienta: el robot duda y piensa en la llave. Con la llave: la arregla y lo celebra |
| Llave inglesa del tablero | El robot la coge y va al inventario (arriba a la izquierda) |
| Ojos de buey | Pasa un cometa |
| Consola | Botones de colores con melodía; la pantalla sonríe |
| Alien en el tarro | Bota, se ríe y hace burbujas |
| Lámpara | Se balancea |

## Arte y sonido provisionales

Todo se genera por código; no hacen falta programas externos:

```bash
python3 tools/generar_arte.py      # assets/art/*.svg
python3 tools/generar_sonidos.py   # assets/sfx/*.wav
```

Para usar arte real basta con sustituir los archivos manteniendo nombre y tamaño.

## Estructura

```
scripts/main.gd    Monta la sala, puntos calientes (hotspots) y acciones
scripts/robot.gd   Robot por piezas recortadas animado por código
scripts/sfx.gd     Efectos de sonido
shaders/grime.gdshader   Suciedad sobre la chapa (barato)
```

## Pruebas

```bash
./jugar.sh -- --demo=wrench,pipe,console --shot=/tmp/captura.png --shot-delay=10
./jugar.sh --print-fps     # medir rendimiento
```
