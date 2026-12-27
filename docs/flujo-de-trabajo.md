# Flujo de trabajo

## Ciclo de una tarea

1. Leer los documentos que afectan (ver tabla en `CLAUDE.md`) y `docs/decisiones.md`.
2. Si la tarea crea contenido de historia, comprobar que coincide con `docs/historia.md`;
   si no existe aún, proponerlo al usuario antes de implementarlo.
3. Implementar en pasos pequeños.
4. **Verificar** (abajo). No dar nada por terminado sin haberlo visto funcionar.
5. Actualizar la documentación afectada y, si se ha tomado una decisión, `docs/decisiones.md`.

## Verificación

| Qué | Cómo |
|---|---|
| El proyecto importa sin errores | `.tools/godot --headless --import --path . 2>&1 \| grep -iE "error\|warn"` |
| Lógica | `.tools/godot --headless --path . --script res://tests/test_runner.gd` |
| El escenario se resuelve | `./jugar.sh <escena.tscn> -- --demo=<pasos> --shot=<png> --shot-delay=<s> > log 2>&1` y buscar `ERROR`, `SCRIPT` y `DEMO_OK` en el log |
| Pistas | `./jugar.sh <escena.tscn> -- --hints-fast --shot=<png> --shot-delay=20` |
| Se ve bien | `./jugar.sh -- --demo=<pasos> --shot=<scratchpad>/x.png --shot-delay=<s>` y **mirar la imagen** |
| Rendimiento | `./jugar.sh --print-fps -- --demo=<pasos>`: 60 FPS estables |

Notas:
- Las capturas y la demo abren una ventana real (no hay modo sin gráficos para renderizar).
  Se cierran solas al terminar `--shot`; **sin `--shot` no se cierran** (usar `timeout`).
- Redirigir la salida a un archivo: por una tubería Godot no la vuelca hasta salir.
- Menús: `--abrir=pausa|opciones|salir|inicio` abre ese menú al entrar en un escenario
  (`--abrir-tras=<s>`, 1 s por defecto; `inicio` vuelve al menú principal); en el menú principal,
  `--abrir=opciones|nueva|salir`. Sirve para capturas y para probar la pausa a mitad de una frase.
- Probar un escenario a mitad de la historia: `--flags=p1_rumbo_puesto,tuerca_acompana` y
  `--items=llave`. Los argumentos solo se aplican en el primer escenario que se carga; la captura
  (`--shot`) la hace el autoload `Scenes`, así que funciona aunque la demo cambie de escenario.
- La demo imprime `DEMO paso: <paso>` antes de cada paso: si no llega a `DEMO_OK`, el último paso
  impreso es el que se ha quedado bloqueado.
- Ejemplo, P1E1 completo:
  `./jugar.sh res://scenes/parte1/puente.tscn -- --demo=Perchero,Telescopio,Blub,consola:0-1-3 --shot=/tmp/x.png --shot-delay=50`
- Vuelo (P2E1): `--demo` (o `--demo=esquivar`) pilota solo y esquiva; `--demo=quieto` no se mueve
  (prueba los choques); `--demo=raton` pilota con eventos de ratón y toca los juguetes (imprime OK o
  FALLO). Las demos van a ×3; `--rapido=<x>` cambia la velocidad y `--desde=<tramo>` empieza en
  meteoritos, asteroides, basura, tormenta o llegada. Al terminar imprime `DEMO_OK golpes=<n>`.
  Ejemplo: `./jugar.sh res://scenes/parte2/vuelo.tscn -- --desde=tormenta --shot=/tmp/x.png --shot-delay=8`
- Guardar capturas y temporales en el directorio temporal de la sesión, no en el proyecto.
- Para comprobar un detalle pequeño, recortar y ampliar la captura (`convert x.png -crop WxH+X+Y +repage -resize 300% y.png`).

## Lista de comprobación de un escenario terminado

- [ ] Se puede resolver de principio a fin con `--demo`.
- [ ] Ningún paso requiere leer; cada frase tiene clave en `textos.csv` (y voz o aviso de que falta).
- [ ] Hay al menos 2 objetos "de juguete" que reaccionan sin ser necesarios.
- [ ] Pistas escalonadas definidas para cada puzle.
- [ ] Cargar la partida a mitad del escenario reconstruye bien el estado.
- [ ] Zonas táctiles ≥ 90×90 px; nada interactivo tapado por el primer plano.
- [ ] 60 FPS en el equipo objetivo.
- [ ] Captura revisada: la estética respeta `docs/estilo-visual.md`.

## Control de versiones

- Git con commits pequeños, mensaje en español y en imperativo ("Añade el escenario de la nave").
- Commit solo cuando el usuario lo pida. No se versionan `.godot/`, `.tools/` ni exportaciones.
- Los assets generados (`assets/art`, `assets/sfx`) sí se versionan, para que el juego funcione sin
  ejecutar los generadores.
