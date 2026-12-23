# Arquitectura técnica

## Plataforma

- **Godot 4.8 estable**, GDScript, renderizador **GL Compatibility** (OpenGL 3.3), también para móvil.
- Resolución lógica **1920×1080**, `stretch/mode = canvas_items`, `aspect = keep`.
- Destino principal: **Linux x86_64** (este portátil). No cerrar la puerta a Windows, Android y web:
  nada de dependencias nativas, rutas absolutas ni APIs exclusivas de escritorio.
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
  menu/                 menú principal, opciones (adultos)
  comun/                componentes reutilizables (.tscn)
  parte1/<escenario>.tscn
scripts/
  autoload/             singletons (ver abajo)
  componentes/          hotspot, personaje, inventario, bocadillo, subtítulos
  parte1/<escenario>.gd lógica de cada escenario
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
| `Dialogue` | `await Dialogue.say(&"NINA", "P1_NAVE_HOLA")`: reproduce la voz, muestra el subtítulo y espera a que acabe o a que se toque. |
| `Scenes` | Cambio de escenario con transición y pantalla de carga; coloca a la protagonista en el punto de entrada. |
| `Hints` | Temporizador de inactividad y pistas escalonadas; cada escenario registra sus pistas según su estado. |
| `Settings` | Opciones de adultos (volúmenes, subtítulos sí/no, idioma). Guardado en `user://ajustes.cfg`. |

## Componentes

- **`Hotspot`** (`Area2D` con forma de colisión): `display_name_key`, `stand_point` (`Marker2D`),
  `facing`, `required_item`, señal `activated`. Gestiona resaltado y cursor.
  Los escenarios conectan la señal y escriben su lógica con `await`.
- **`Character`**: personaje por piezas recortadas (`Skeleton2D` o jerarquía de `Sprite2D`) con
  `AnimationPlayer` para animaciones dibujadas en el editor (caminar, coger, celebrar, pensar...)
  y API `await walk_to(punto)`, `await play(&"coger")`, `look_at_point()`.
- **Navegación**: `NavigationRegion2D` con el polígono del suelo de cada escenario; caminar con
  `NavigationAgent2D`. Escala por profundidad según `y`.
- **Profundidad**: personajes y objetos de suelo dentro de un nodo con `y_sort_enabled`.
- **Inventario**, **Bocadillo de pensamiento**, **Subtítulos**: escenas en `scenes/comun/`.

## Lógica de un escenario

```gdscript
extends Scenario  # escena base común: protagonista, capas, navegación, pistas

func _on_tuberia_activated() -> void:
	if not GameState.has_item(&"llave"):
		await player.think(&"llave")       # bocadillo con dibujo
		await Dialogue.say(&"NINA", "P1_NAVE_TUBERIA_SIN_LLAVE")
		return
	await player.play(&"usar_herramienta")
	GameState.use_item(&"llave")
	GameState.set_flag(&"p1_tuberia_arreglada")
	_update_visuals()
```

- El **estado visual de un escenario se deriva siempre de `GameState`** (`_update_visuals()`), para
  que cargar partida reconstruya la escena correctamente.
- Las banderas se nombran `p<parte>_<cosa>_<estado>`: `p1_tuberia_arreglada`.
- Lógica pura (reglas de inventario, guardado, pistas) separada de la presentación y cubierta por
  pruebas en `tests/`.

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
- Cada escenario admite `--demo=<pasos>` para recorrer su solución automáticamente y
  `--shot=<png> --shot-delay=<s>` para capturas. Ver `docs/flujo-de-trabajo.md`.
