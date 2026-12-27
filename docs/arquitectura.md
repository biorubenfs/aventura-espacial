# Arquitectura técnica

## Plataforma

- **Godot 4.8 estable**, GDScript, renderizador **GL Compatibility** (OpenGL 3.3), también para móvil.
- Resolución lógica **1920×1080**, `stretch/mode = canvas_items`, `aspect = keep`.
- Destino principal: **Linux x86_64** (este portátil). No cerrar la puerta a Windows, Android y web:
  nada de dependencias nativas, rutas absolutas ni APIs exclusivas de escritorio.
- **Web**: se publica en GitHub Pages en cada push a `main` (`.github/workflows/pages.yml`, preset
  «Web» sin hilos). Lo que solo tenga sentido en escritorio se oculta con `OS.has_feature("web")`
  (p. ej. el botón Salir).
- Sin plugins de terceros salvo decisión explícita registrada en `docs/decisiones.md`.

## Estructura de carpetas (objetivo)

```
assets/
  art/comun/            interfaz, cursores, partículas
  art/personajes/<nombre>/   piezas recortadas de cada personaje
  art/parte1/<escenario>/    fondos y objetos de cada escenario
  sfx/                  efectos (.wav cortos)
  musica/               música (.ogg)
  voz/es/               voces (.ogg), un archivo por clave de texto
  fuentes/              tipografías (licencia libre, con su LICENSE)
data/
  textos/textos.csv     todas las frases (clave, es, [en...])
scenes/
  menu/                 menú principal
  comun/                componentes reutilizables (.tscn)
  parte1/<escenario>.tscn
scripts/
  autoload/             singletons (ver abajo)
  componentes/          hotspot, personaje, inventario, bocadillo, subtítulos
  parte1/<escenario>.gd lógica de cada escenario
  parte2/               vuelo (P2E1): vuelo.gd, FlightPlan (reglas puras), StarField;
                        estación (P2E2 estacion.gd, P2E3 tienda.gd) y PipeBoard (reglas del tablero)
shaders/
tests/                  pruebas sin gráficos + pruebas de interfaz
tools/                  generadores y utilidades (Python estándar, sin dependencias)
docs/
```

## Autoloads (singletons)

| Nombre | Responsabilidad |
|---|---|
| `GameState` | Estado persistente: parte/escenario actual, inventario, banderas de puzles (`flags`), pegatinas. Serializable a `Dictionary`. Guardado en `user://partida.json`. |
| `Audio` | Música (con fundidos), efectos (grupo de reproductores), bucles ambientales y volúmenes por bus (`Master`, `Musica`, `Voz`, `Efectos`). |
| `Dialogue` | `await Dialogue.say(&"NINA", "P1_NAVE_HOLA")`: reproduce la voz, muestra el subtítulo y espera a que acabe o a que se toque. Con `say(..., true)` (pasiva, para minijuegos) sale arriba, no bloquea el ratón y pasa sola. |
| `Scenes` | Cambio de escenario con transición y pantalla de carga; coloca a la protagonista en el punto de entrada. |
| `Hints` | Temporizador de inactividad y pistas escalonadas; cada escenario registra sus pistas según su estado. |
| `PauseMenu` | Botón de pausa (arriba a la derecha) en cualquier escena que no sea el menú principal; Esc también lo abre. Pausa el árbol (`get_tree().paused`) y ofrece seguir, opciones, menú principal y salir. Al volver al menú corta la frase en curso (`Dialogue.stop()`). |
| `Settings` | Opciones de adultos (volúmenes, subtítulos sí/no, idioma). Guardado en `user://ajustes.cfg`. |

## Componentes

- **`Hotspot`** (`scripts/componentes/hotspot.gd`, `Area2D` con `CollisionShape2D` o
  `CollisionPolygon2D`): `highlight` (nodo que se resalta), `stand` (hijo `Marker2D` donde se coloca
  la protagonista), `facing`, `pick_priority` (si se solapan gana el mayor) e `instant` (juguetes que
  responden sin caminar). La detección es geométrica (`contains()`), sin físicas. `pulse()` lo hace
  brillar (pistas de nivel 1).
- **`Character`** (`scripts/componentes/character.gd`): personaje por piezas recortadas, una
  jerarquía de `Sprite2D` con pivotes documentados en `docs/estilo-visual.md`. **Las animaciones son
  procedurales** (tweens y senos en código: andar, respirar, parpadear, mover la boca al hablar,
  mechones de pelo que se balancean). API con `await`: `walk_to()`, `reach("alto"|"medio"|"bajo")`, `lower_arms()`,
  `rub()`, `shake_head()`, `look_up()`, `hop()`, `celebrate()`, `stretch()`, `dance()`,
  `think(icono)` (bocadillo con dibujo) y `hold(textura)`. Escala por profundidad según `y`.
  Escena de Duna: `scenes/comun/duna.tscn`.
- **Suelo**: un `Polygon2D` llamado `WalkArea` por escenario; el destino de un clic se ajusta al
  polígono y se camina en línea recta. Basta para salas sin obstáculos en el suelo; si un escenario
  los necesita, se cambiará a `NavigationRegion2D`.
- **Profundidad**: personajes y objetos de suelo dentro de un nodo con `y_sort_enabled`.
- **`InventoryBar`**: arriba a la izquierda, solo huecos ocupados; `fly_in()` hace volar el objeto.
  La esquina superior derecha queda libre para el botón de pausa (no poner ahí puntos calientes).
- **Menús** (`scripts/componentes/`): `BigButton` (dibujo + palabra; en escenas se fijan `picture`,
  `key`, `icon_size` y `font_size`), `MenuOverlay` (capa que oscurece y bloquea, con panel centrado),
  `OptionsPanel` (volúmenes y subtítulos) y `ConfirmDialog` (`await confirm.ask(dibujo, clave)` → bool).
  Los usan el menú principal y `PauseMenu`.
- **Primeros planos** (consola, vista del telescopio): `CanvasLayer` que crea el propio escenario.
- **Compañero** (Tuerca): si la escena tiene un `%Tuerca` se usa ese; si no y está activa la bandera
  `tuerca_acompana`, `Scenario` lo crea junto a Duna al entrar. **No la sigue por la sala** (distrae):
  se queda quieto y solo se gira para mirarla cuando ella se para (mientras `companion_free` sea true;
  los escenarios lo ponen a false cuando lo dirigen). Solo camina cuando el puzle o la historia lo
  necesitan (abrir la caja, salir con Duna por una puerta); si hace falta algo de él, es Duna quien se
  acerca. Al entrar se coloca cerca de Duna donde su cuerpo tape menos puntos calientes
  (`companion_spot()`), para no esconder puertas ni objetos. Al tocarlo se llama a `touch_companion()`.
- **Escenas nuevas**: la primera versión se genera con `tools/escenas/<escenario>.py` (ayudas en
  `tools/tscn.py`); después se retocan en el editor y ya no se regeneran.

## Lógica de un escenario

Cada escenario es una escena `.tscn` cuya raíz usa un script que hereda de `Scenario`
(`scripts/componentes/scenario.gd`). Necesita los nodos con nombre único `%Duna`, `%WalkArea` y
`%Entradas` (marcadores; «Inicio» por defecto) y sobrescribe estas corrutinas:

```gdscript
extends Scenario

func update_visuals() -> void:        # aspecto según GameState (también al cargar)
	%Trapo.visible = not GameState.has_flag("p1_trapo_cogido")

func enter() -> void:                 # escena de entrada, con el escenario bloqueado
	await say("P1_PUENTE_BUENOS_DIAS")

func interact(h: Hotspot) -> void:    # la protagonista ya está junto al punto
	match h.name:
		"Perchero":
			await pick_up("trapo", %Trapo)
			GameState.set_flag("p1_trapo_cogido")
			progress()                    # reinicia pistas y guarda

func hint(level: int) -> void:        # pistas de nivel 1, 2 y 3 según el estado
	pass
```

Ejemplo completo: `scripts/parte1/puente.gd`.

- El **estado visual de un escenario se deriva siempre de `GameState`** (`_update_visuals()`), para
  que cargar partida reconstruya la escena correctamente.
- Las banderas se nombran `p<parte>_<cosa>_<estado>`: `p1_tuberia_arreglada`.
- Lógica pura (reglas de inventario, guardado, pistas) separada de la presentación y cubierta por
  pruebas en `tests/`.

## Minijuego de vuelo (P2E1)

`scenes/parte2/vuelo.tscn` no es un `Scenario` (no hay protagonista que camine): su raíz usa
`scripts/parte2/vuelo.gd`. Las reglas (tramos, combustible, proyección en falso 3D, choques,
dirección para esquivar) están en `FlightPlan` (`scripts/parte2/flight_plan.gd`), sin gráficos y
con pruebas en `tests/test_vuelo.gd`. Las estrellas y el polvo se dibujan con `_draw`
(`StarField`). Los peligros son `Sprite2D` que escalan según su profundidad; sus SVG se importan a
más resolución (`svg/scale` en los `.import`) para que no se vean borrosos de cerca. Los juguetes del
panel se detectan por el rectángulo del sprite, sin `Hotspot`.

## Estación de servicio (P2E2 y P2E3)

Dos `Scenario` normales unidos por la puerta: `scenes/parte2/estacion.tscn` (fuera) y
`scenes/parte2/tienda.tscn` (dentro). Gasolin es un `Character` (`scenes/comun/gasolin.tscn`, voz
`GASOLIN`): las ruedas hacen de piernas y la pantalla del pecho (`Chest`) parpadea al hablar; además
tiene `PilaVacia`, `PilaLlena` y `Zeta` para cuando duerme. El tablero de tuberías es un primer plano
(`CanvasLayer`) que crea `tienda.gd`; sus reglas están en `PipeBoard`
(`scripts/parte2/pipe_board.gd`, pruebas en `tests/test_tuberias.gd`). En las dos escenas Tuerca
acompaña siempre (activan `tuerca_acompana` al entrar).

El **despegue** del final de cada parte es una sola escena con parámetros: `scripts/parte1/despegue.gd`
tiene `@export` para la escena siguiente, la estrella del mapa que se enciende y las frases. La usan
`scenes/parte1/despegue.tscn` y `scenes/parte2/despegue.tscn`.

## Rendimiento

Presupuesto por escenario, medido en el equipo objetivo (Intel UHD G1):

| Recurso | Límite |
|---|---|
| FPS | **60 estables** (`--print-fps`) |
| Capas a pantalla completa con transparencia | ≤ 4 (fondo, pared, primer plano, viñeta) |
| Shaders | Solo `canvas_item` sencillos (1–2 muestreos de textura). Nada de desenfoques ni post-procesado a pantalla completa |
| Partículas | `CPUParticles2D`, ≤ 200 vivas en total |
| Luces | Sprites con mezcla aditiva; no usar `PointLight2D` con sombras |
| Texturas | Fondos ≤ 1920×1080; personajes por piezas; memoria de vídeo total del escenario ≤ 256 MB |
| Carga de escenario | < 2 s |

El prototipo actual usa unos 200 MB de RAM y va a 60 FPS.

## Arte vectorial e importación

- Los assets pueden ser **SVG** (Godot los rasteriza al importar con ThorVG: admite degradados,
  `clipPath`, `mask`, `fill-rule`; **no** admite filtros `feTurbulence`/`feGaussianBlur`) o **PNG**.
- Tras añadir o cambiar assets: `.tools/godot --headless --import --path .`.
- Los `.import` se versionan; `.godot/` no.

## Textos e idiomas

- Traducciones con CSV de Godot (`data/textos/textos.csv`, columnas `keys,es`). En el código siempre
  `tr("CLAVE")` o claves pasadas a `Dialogue`.
- Idioma base: **español**. Diseñar pensando en que pueda añadirse otro idioma más adelante.

## Pruebas

- `tests/test_runner.gd`: pruebas de lógica sin gráficos (`--headless --script`).
- Cada escenario admite `--demo=<pasos>` para recorrer su solución automáticamente (los pasos son
  nombres de `Hotspot` o pasos propios del escenario, como `consola:0-1-3`), `--hints-fast` para
  ver las pistas diez veces antes y `--shot=<png> --shot-delay=<s>` para capturas.
  Ver `docs/flujo-de-trabajo.md`.
- **Pausa**: con el menú de pausa abierto el árbol está en pausa. Los temporizadores del juego se crean
  con `get_tree().create_timer(s, false)` para que también se paren (por defecto siguen corriendo).
  Los tweens creados con `create_tween()` desde un nodo ya se paran solos.
- **Cuidado con `await tw.finished`**: si entre crear el tween y esperarlo hay otro `await` (una
  frase, por ejemplo), el tween puede haber terminado ya y la espera no vuelve nunca. Usar
  `if tw.is_running(): await tw.finished`.
- Las pruebas se ejecutan sin autoloads: instancian los scripts directamente
  (`load("res://scripts/autoload/game_state.gd").new()`).
