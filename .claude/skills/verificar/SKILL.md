---
name: verificar
description: Verifica que el juego funciona tras un cambio (importación, pruebas de lógica, demo automática, captura de pantalla y FPS). Úsala antes de dar por terminada cualquier tarea que toque código, escenas o assets.
---

# Verificar el juego

Ejecuta los pasos en orden y no sigas si uno falla. Guarda capturas en el directorio temporal de
la sesión (scratchpad), nunca dentro del proyecto.

1. **Importar** (siempre que se hayan añadido o cambiado assets):
   `.tools/godot --headless --import --path . 2>&1 | grep -iE "error|warn"` → no debe salir nada relevante.
2. **Pruebas de lógica**:
   `.tools/godot --headless --path . --script res://tests/test_runner.gd` → `fallos: 0`.
3. **Demo del escenario afectado** (recorre su solución):
   `./jugar.sh -- --demo=<pasos> 2>&1 | grep -E "ERROR|SCRIPT|DEMO"` → debe aparecer `DEMO_OK` y ningún error.
4. **Captura** en el momento relevante y **mírala** con la herramienta de lectura de imágenes:
   `./jugar.sh -- --demo=<pasos> --shot=<scratchpad>/x.png --shot-delay=<segundos>`.
   Para detalles pequeños: `convert x.png -crop WxH+X+Y +repage -resize 300% y.png`.
   Contrasta con `docs/estilo-visual.md`.
5. **Rendimiento**: `./jugar.sh --print-fps -- --demo=<pasos> --shot=<scratchpad>/p.png --shot-delay=15`
   → 60 FPS estables (el fotograma de la captura puede bajar: ignóralo).

Informa al usuario de lo que se ha comprobado y de lo que no (por ejemplo, la demo no sustituye
a probar con el ratón).
