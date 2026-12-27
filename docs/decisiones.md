# Registro de decisiones

Cada decisión: fecha, qué se decide y por qué. Las más recientes, abajo.

| Fecha | Decisión | Motivo |
|---|---|---|
| 2026-12-23 | Motor **Godot 4.8**, GDScript, renderizador **GL Compatibility** | 2D sólido, editor visual, exporta a Linux/Windows/Android/web; Compatibility rinde bien en la GPU integrada del equipo objetivo |
| 2026-12-23 | Estética de chatarra espacial dibujada a mano, inspirada en Machinarium sin copiarlo | Preferencia del usuario; validada con el prototipo |
| 2026-12-23 | Prototipo validado: 60 FPS y ~200 MB de RAM en Intel UHD G1 | Medido con `--print-fps` |
| 2026-12-23 | Protagonista: **niña astronauta de pelo rubio rizado** | Decisión del usuario |
| 2026-12-23 | Estructura: **4 partes × ~3 escenarios × 2–3 puzles** | Decisión del usuario; los detalles se definen durante el desarrollo |
| 2026-12-23 | Valores: naturaleza, ayudar, amistad, compartir, perseverancia, respeto a lo diferente | Decisión del usuario (valores habituales a esta edad) |
| 2026-12-23 | **Voz + subtítulos** en todas las frases | Jugable sin leer y, a la vez, motivar a aprender a leer (petición del usuario) |
| 2026-12-23 | Uso automático del inventario (sin arrastrar ni seleccionar) | Motricidad y comprensión de niños de 5 años |
| 2026-12-23 | Sistema de diálogo propio, sin plugins (p. ej. Dialogic) | Necesidades sencillas y control total sobre subtítulos y voz; menos dependencias |
| 2026-12-23 | Identificadores de código en inglés; documentación, comentarios y assets en español | Coherencia con la API de Godot y con el idioma del proyecto |
| 2026-12-23 | Subtítulos con **mayúsculas y minúsculas** normales; **sin resaltado** palabra a palabra de momento (se descartan el modo MAYÚSCULAS y el karaoke propuestos) | Decisión del usuario. El resaltado queda como posible mejora futura |
| 2026-12-23 | Longitud de las frases libre, siempre que la estructura sea sencilla | Decisión del usuario |
| 2026-12-23 | Premisa **«Blub vuelve a casa»**: llevar a Blub (la criatura del tarro) de vuelta con su familia; partes: La nave, El cinturón de asteroides, El planeta de Blub, La familia | Decisión del usuario entre tres propuestas |
| 2026-12-23 | Protagonista **Duna**; compañero el robot **Tuerca** | Decisión del usuario |
| 2026-12-23 | Parte 1 «La nave» aprobada: P1E1 puente de mando, P1E2 sala de máquinas, P1E3 invernadero y escotilla (7 puzles) | Decisión del usuario |
| 2026-12-23 | Blub fue rescatado por Duna; caracteres de Duna y Tuerca aprobados; una estrella del mapa se enciende al acabar cada parte | Decisión del usuario |
| 2026-12-23 | Parte 2 «El cinturón de asteroides» aprobada: P2E1 faro (Abuela Caracola), P2E2 mina (topos y Topi), P2E3 paso de las grandes rocas (7 puzles) | Decisión del usuario |
| 2026-12-23 | Parte 3 «El planeta de Blub» aprobada: P3E1 playa de chatarra (Pato-medusa), P3E2 río y nave abandonada, P3E3 bosque dormido (7 puzles) | Decisión del usuario |
| 2026-12-23 | Reciclaje con los colores de contenedores de España; sin culpables en la nave abandonada | Decisión del usuario (adaptar el reciclaje si algún día se traduce) |
| 2026-12-23 | Parte 4 «La familia» y final aprobados: P4E1 claro de los ojitos, P4E2 aldea de las burbujas, P4E3 gran fiesta y despedida (7 puzles). Argumento completo: 12 escenarios, 28 puzles | Decisión del usuario |
| 2026-12-23 | El código de colores de P1 es el saludo de la especie de Blub; el casco de pecera permite bucear; álbum de la nave con un dibujo por logro; regalo final: semilla que brilla | Decisión del usuario |
| 2026-12-23 | Animación de personajes **procedural por código** (tweens) en lugar de `AnimationPlayer` | Rápida de ajustar para todas las piezas; se puede añadir `AnimationPlayer` para gestos especiales |
| 2026-12-23 | Suelo con `Polygon2D` y camino en línea recta, sin `NavigationRegion2D` de momento | Las salas no tienen obstáculos en el suelo; menos complejidad |
| 2026-12-23 | Código de colores de Blub: rojo ●, amarillo ★, azul ■ | Tres colores fáciles de nombrar, cada uno con forma y nota distintas (no depende solo del color) |
| 2026-12-23 | Rebanada vertical P1E1 jugable de principio a fin, 60 FPS en el equipo objetivo | Verificado con `--demo` y `--print-fps` |
| 2026-12-23 | Rebanada P1E1 validada jugando: ritmo, dificultad, tamaños y textos adecuados | Valoración del usuario; se continúa con el resto de la historia |
| 2026-12-23 | Las voces serán **sintéticas**; se añadirán más adelante | Decisión del usuario (método por decidir; no instalar nada sin preguntar) |
| 2026-12-23 | El puente está encima del invernadero: se comunican por una trampilla (puente) y una escalera (invernadero) | Deja la escotilla de los amarres solo para el puzle de las palancas |
| 2026-12-23 | Tuerca sigue a Duna automáticamente desde que se une (bandera `tuerca_acompana`, lógica en `Scenario`) — *sustituida el 2026-12-24: ya no la sigue* | Evita repetir código en cada escenario |
| 2026-12-23 | Pilas del motor: se coge una de la estantería y Duna prueba a meterla en el siguiente hueco libre (pequeña → grande) | Sin arrastrar ni elegir hueco; el error es un «boing» y la pila vuelve sola |
| 2026-12-23 | Las frutas de Blub se quedan en el inventario al acabar la Parte 1 | Pueden servir más adelante (dar de comer a Blub) |
| 2026-12-24 | Se descarta la primera implementación de la Parte 2 (faro, mina, paso); el juego se queda de momento solo con la Parte 1 | Al usuario no le convenció cómo quedó. Copia en la rama `parte2-descartada` por si se quiere recuperar algo |
| 2026-12-24 | Menú principal con Jugar/Continuar, Nueva partida, Opciones y Salir; menú de pausa accesible en todo momento (botón ‖ arriba a la derecha o Esc) con Seguir, Opciones, Menú principal y Salir. Una sola ranura de guardado (automático) | Petición del usuario: poder abandonar el juego en cualquier momento y cargar la partida |
| 2026-12-24 | Botones de menú con **dibujo + palabra**; Salir y Nueva partida piden confirmación con ✔ / ✖ | Decisión del usuario: jugable sin leer y a salvo de toques sin querer |
| 2026-12-24 | Las opciones se abren directamente desde los menús: se quita la puerta parental de mantener 3 s | Decisión del usuario de reutilizar el panel de opciones como sección del menú |
| 2026-12-24 | Duna pasa de pelo rizado a **pelo ondulado**: media melena con raya a un lado, flequillo en ola y horquilla de estrella (sustituye a la decisión del pelo rizado) | Decisión del usuario entre tres alternativas (melena, coletas, media melena con horquilla) |
| 2026-12-24 | Tuerca deja de seguir a Duna por la sala: se queda quieto (solo se gira a mirarla) y camina únicamente cuando el puzle o la historia lo necesitan | Al usuario le distraía verlo moverse todo el rato; pensado también para no distraer a los peques |
| 2026-12-24 | Duna lleva un **mono naranja de exploradora** de tela (cremallera, bolsillos, cinturón de herramientas, botella de aire) en lugar del traje crema con panel de luces | Decisión del usuario entre tres propuestas (tela con remiendos, mono naranja, acolchado): el traje anterior la hacía parecer un robot |
| 2026-12-24 | Versión web publicada en **GitHub Pages** con una GitHub Action (`.github/workflows/pages.yml`) en cada push a `main`; exportación web **sin hilos** (preset «Web» en `export_presets.cfg`) | Petición del usuario. Pages no permite las cabeceras COOP/COEP que exige la variante con hilos. No cambia el juego en local ni impide exportar a Linux más adelante |
| 2026-12-27 | Los diálogos **avanzan con un clic** (flecha que bota al terminar de hablar) en lugar de pasar solos; tocar el retrato repite la frase. Sin subtítulos y en las demos siguen pasando solos | Petición del usuario: a algunos peques les cuesta leer y necesitan su tiempo |
| 2026-12-27 | **Nueva Parte 2** «Rumbo a la gasolinera espacial» (sustituye al faro, la mina y el paso de las rocas): P2E1 simulador de vuelo en primera persona hasta una estación de servicio interplanetaria; P2E2/P2E3 la estación por fuera y por dentro (solo idea, sin implementar todavía) | Decisión del usuario: nuevas ideas para la segunda parte |
| 2026-12-27 | Simulador de vuelo: **falso 3D en 2D** (sprites que escalan), **≈2 minutos**, **flechas y además ratón/dedo**, **no se puede perder** (los choques solo sacuden la cabina), indicador de combustible que baja hasta la reserva, peligros: meteoritos, asteroides, basura espacial y tormenta de polvo, con cometas de fondo; el panel tiene juguetes que se tocan pero no afectan al pilotaje | Decisión del usuario. El falso 3D mantiene el estilo dibujado y los 60 FPS en la Intel UHD; el ratón respeta la regla de «sin teclado obligatorio» |
| 2026-12-27 | Durante el vuelo las frases son **pasivas** (`Dialogue.say(..., true)`): salen arriba, no bloquean el ratón y pasan solas. Las de la entrada y la llegada sí esperan el clic | Pilotar con el ratón no puede quedarse bloqueado por un subtítulo ni obligar a hacer clic en mitad del vuelo |
| 2026-12-27 | **Estación de servicio (P2E2/P2E3)**: parece abandonada, pero la cuida el robot **Gasolin**, sin batería desde que la tormenta de polvo tapó los paneles solares. Puzles: limpiar los paneles cooperando con Tuerca, encontrar el tanque con combustible (golpecitos «booong»/«plof» y ventanita), despertar a Gasolin, girar tuberías y repostar. Valor de la Parte 2: **ayudar a los demás**. En agradecimiento, Gasolin da un regalo que sirve más adelante: una luz de colores para el pecho de Tuerca, que se usa en P4E1 | Decisión del usuario sobre la propuesta de la IA |
| 2026-12-27 | Estación implementada: el tanque bueno es el **amarillo ★**; los golpecitos los da Duna y Tuerca dice lo que oye; el tablero de tuberías es un **2×2** (codo, codo, recta y un trozo de más); Gasolin espera detrás del mostrador y, al conectar las tuberías, sale junto al surtidor; Tuerca acompaña siempre en P2E2/P2E3 | Decisiones de la IA al implementar, dentro de lo aprobado. Un tablero pequeño se resuelve tocando sin leer; con Tuerca siempre presente no hay callejón sin salida en los paneles |
| 2026-12-27 | La escena de **despegue** es una sola con `@export` (escena siguiente, estrella del mapa, frases) para todas las partes | Evita copiar el script en cada parte |
