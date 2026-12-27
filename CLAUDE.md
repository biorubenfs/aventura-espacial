# Aventura Espacial — guía para la IA

Aventura gráfica point-and-click para niños y niñas de ~5 años («Blub vuelve a casa»). Protagonista: Duna, niña
astronauta de pelo rubio ondulado (media melena con horquilla de estrella); compañero: el robot Tuerca.
Estética de chatarra espacial dibujada a mano (inspiración: Machinarium, sin copiarlo). Godot 4.8 +
GDScript, renderizador **GL Compatibility**.

Lee el documento que corresponda **antes** de tocar esa parte:

| Documento | Cuándo leerlo |
|---|---|
| `docs/diseno.md` | Siempre que diseñes jugabilidad, puzles, interfaz o diálogos |
| `docs/historia.md` | Argumento, partes, escenarios y puzles concretos (fuente de verdad) |
| `docs/arquitectura.md` | Antes de escribir o reorganizar código |
| `docs/estilo-visual.md` | Antes de crear o cambiar arte, animación o efectos |
| `docs/audio-y-textos.md` | Diálogos, subtítulos, voces, música y efectos |
| `docs/flujo-de-trabajo.md` | Cómo probar, verificar y dar una tarea por terminada |
| `docs/decisiones.md` | Registro de decisiones tomadas: consúltalo y añade las nuevas |

## Comandos

```bash
./jugar.sh                                   # jugar (F11 pantalla completa)
.tools/godot -e --path .                     # editor
.tools/godot --headless --import --path .    # reimportar recursos (tras añadir/cambiar assets)
.tools/godot --headless --path . --script res://tests/test_runner.gd   # pruebas de lógica
./jugar.sh res://scenes/parte1/puente.tscn -- --demo=Perchero,Telescopio --shot=/ruta.png --shot-delay=20  # demo + captura
./jugar.sh --print-fps                       # rendimiento
python3 tools/generar_arte.py                # arte provisional (SVG)
python3 tools/generar_sonidos.py             # sonidos provisionales (WAV)
```

`.tools/godot` no se versiona (enlace duro a `../laberinto-3d/.tools/godot`, Godot 4.8 estable).

## Reglas que no se negocian

1. **Equipo objetivo modesto**: Intel UHD G1 integrada, 16 GB RAM, 1920×1080. Todo debe ir a
   60 FPS aquí. Respeta el presupuesto de `docs/arquitectura.md#rendimiento` y mide con `--print-fps`.
2. **Jugable sin saber leer**: ninguna acción depende de leer. Toda frase tiene **voz y subtítulo**;
   los subtítulos existen para despertar las ganas de leer, no para informar en exclusiva.
3. **Sin frustración**: no se puede perder, no hay contrarreloj, no hay callejones sin salida,
   no hay clic derecho, doble clic ni teclado obligatorio. Siempre hay una pista disponible.
4. **Valores**: cuidado de la naturaleza, ayudar a los demás, amistad, compartir, perseverancia,
   respeto a quien es diferente. Los puzles se resuelven ayudando, reparando o cooperando, nunca
   haciendo daño. Sin violencia, sustos fuertes ni burlas.
5. **Todo texto visible pasa por traducciones** (`data/textos/textos.csv`, claves en MAYÚSCULAS).
   Nunca escribas frases literales en el código.
6. **Original**: inspiración estética sí; nada de personajes, nombres, arte o música de otros juegos.
7. **No instales paquetes, plugins ni servicios sin preguntar** al usuario primero.
8. Antes de dar algo por hecho, verifícalo ejecutando el juego (ver `docs/flujo-de-trabajo.md`).

## Convenciones de código

- GDScript con tipos estáticos (`var x: int`, `-> void`). Tabuladores. Ancho ~110.
- Identificadores en **inglés** (coherentes con la API de Godot); comentarios, documentación,
  nombres de assets y mensajes de commit en **español**.
- `snake_case` para archivos, funciones y variables; `PascalCase` para `class_name` y nodos.
- Una escena por escenario jugable (`.tscn` editable en el editor); la lógica de cada escenario
  en un script propio que usa los componentes comunes (hotspots, personaje, diálogo).
- Nada de rutas mágicas repetidas: constantes o `@export`.

## Estado actual

**Partes 1 y 2 completas y jugables**: menú principal (jugar/continuar, nueva partida, opciones, salir) →
P1E1 puente → P1E2 sala de máquinas (Tuerca se une) → P1E3 invernadero → despegue (se enciende la
primera estrella) → **P2E1 vuelo** (simulador de pilotaje hasta la estación de servicio) →
**P2E2/P2E3 estación de servicio** (fuera y dentro; el robot Gasolin) → despegue (segunda estrella)
→ pantalla «¡Continuará!». Menú de pausa (`PauseMenu`) accesible en todo momento.
Arquitectura definitiva (autoloads, `Hotspot`, `Character`, `Scenario` con compañero,
`InventoryBar`, componentes de menú). Código de referencia: `scripts/parte1/*.gd`; escenas
generadas con `tools/escenas/*.py`.

La primera versión de la Parte 2 se descartó (rama `parte2-descartada`); no continuar con ella
sin hablarlo antes con el usuario.

Siguiente: Parte 3 (`docs/historia.md`, «Parte 3 en detalle»). Pendiente también: voces sintéticas (más
adelante, decisión del usuario) y el álbum de la nave. Arte y sonidos provisionales (`tools/`).
