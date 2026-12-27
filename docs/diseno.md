# Documento de diseño

## Visión

Una aventura espacial tierna y divertida en la que una niña astronauta viaja por planetas
hechos de chatarra, plantas extrañas y criaturas amables. Se juega solo con clics (o toques) y
enseña, sin sermones, que ayudar, cuidar y cooperar hace que las cosas salgan bien.

## Público

- Niños y niñas de **4 a 6 años** (objetivo: 5). Muchos no leen todavía; algunos empiezan.
- Se juega solo o acompañado de una persona adulta.
- Sesiones cortas: un escenario debe poder completarse en **5–10 minutos**.

## Pilares

1. **Tocar todo es divertido**: cualquier objeto llamativo reacciona (sonido, animación, gracia),
   aunque no sirva para el puzle. Proporción orientativa: 1 objeto necesario por cada 2–3 "de juguete".
2. **Entender sin leer**: pistas visuales (bocadillos con dibujos, objetos que se menean,
   brillos), voz para todo y subtítulos que acompañan.
3. **Siempre adelante**: sin fallos, sin castigo, sin tiempo límite. Equivocarse provoca una
   reacción simpática y, si hace falta, una pista.
4. **Valores en la acción**: el jugador practica los valores, no los escucha.

## Personajes

- **Protagonista**: niña astronauta de pelo rubio ondulado. Casco tipo pecera para que se vean el
  pelo y la cara (expresividad). Nombre y personalidad: pendiente (`docs/historia.md`).
- **Compañero**: propuesta, mantener al robot del prototipo como ayudante. Pendiente de decidir.
- **Personajes secundarios**: criaturas amables y diferentes entre sí. Ningún villano malvado;
  como mucho alguien enfadado, triste o asustado por un motivo que se entiende y se resuelve.

## Estructura

- **4 partes**, cada una cuenta un tramo de la historia y se centra en uno o dos valores.
- **~3 escenarios por parte** (≈12 en total).
- **2–3 puzles por escenario** (≈30 en total).
- Al terminar cada parte, una escena de transición corta (animación + narración) y un "regalo"
  visible (por ejemplo, una pegatina en el álbum de la nave) que da sensación de progreso.
- Los escenarios de una parte pueden estar conectados (ir y volver) para puzles entre salas,
  pero sin perderse: como mucho 3 salas abiertas a la vez.

## Diseño de puzles

Reglas:
- **1 a 3 pasos** por puzle. Cadena máxima: coger → usar, o coger → combinar → usar.
- Lógica del mundo real o de dibujos animados: lo que encaja por forma, color, tamaño, música,
  secuencia u orden. Nada de lógica absurda de aventura clásica.
- La solución siempre está **en pantalla o en el inventario**; nunca hace falta recordar algo de
  otra parte del juego.
- Cada puzle debe poder describirse con un dibujo (lo que mostrará el bocadillo de pista).
- Variedad de tipos: objeto + destino, secuencia de colores o sonidos, emparejar formas, ordenar
  por tamaño, contar (hasta 5), ayudar a un personaje a cambio de algo, mover piezas, repetir un ritmo.
- Ningún puzle de reflejos o habilidad motora fina.

Sistema de pistas (escalonado, automático):
1. Tras **20 s** sin avanzar: brilla suavemente algo relevante.
2. Tras **40 s** o al usar algo mal: la protagonista piensa en voz alta + bocadillo con dibujo.
3. Tras **70 s**: pista casi directa (el objeto necesario se menea o el compañero lo señala).

## Interacción e interfaz

- **Un único botón**: clic izquierdo o toque. Clic en el suelo para caminar; clic en un objeto para
  ir e interactuar.
- **Uso automático del inventario**: si el jugador toca un destino y lleva el objeto correcto, se usa
  solo. No hay que arrastrar ni seleccionar. Opción futura de arrastrar para los más mayores.
- **Inventario**: máximo 4 huecos, arriba a la izquierda, iconos grandes. Tocar un objeto del
  inventario hace que la protagonista lo describa (voz + subtítulo).
- **Zonas táctiles** de al menos **90×90 px** (en 1920×1080). El cursor cambia y el objeto brilla al
  pasar por encima.
- **Menús con dibujos y palabra**: cada botón es un dibujo grande (se entiende sin leer) con su
  palabra debajo (acompaña a quien empieza a leer y orienta a las personas adultas).
  - **Menú principal**: Jugar / Continuar (botón grande; continúa la partida guardada si la hay),
    Nueva partida (solo si hay partida guardada), Opciones y Salir.
  - **Menú de pausa**: botón ‖ arriba a la derecha en todo momento durante el juego (o Esc). Para
    el juego y ofrece Seguir jugando, Opciones, Menú principal y Salir.
  - Lo que no se puede deshacer (**Salir** y **Nueva partida** con partida guardada) pide
    confirmación: el dibujo de la acción, la pregunta escrita y dos botones grandes ✔ / ✖.
  - **Opciones** (volúmenes y subtítulos) se abren directamente desde ambos menús.
- **Guardado automático** al entrar en cada escenario y al resolver cada puzle. **Una sola ranura**,
  sin partidas manuales. Volver al menú o salir no pierde nada importante.
- Pantalla de carga breve con una animación, nunca en negro sin más.

## Diálogos y subtítulos

Detalle técnico en `docs/audio-y-textos.md`. Reglas de diseño:
- La longitud no es un problema, pero las frases deben tener **estructuras sencillas**: sujeto, verbo y
  complemento, sin subordinadas encadenadas ni incisos.
- Vocabulario sencillo y concreto. Humor amable y onomatopeyas.
- **Subtítulos siempre visibles** por defecto, con **mayúsculas y minúsculas** según la ortografía
  normal. Sin resaltado palabra a palabra por ahora.
- **Las frases avanzan con un clic**: cada una se queda en pantalla el tiempo que haga falta para
  leerla. Cuando el personaje termina de hablar, una flecha que bota en la esquina del subtítulo
  avisa de que se puede seguir. Sin subtítulos, las frases pasan solas al acabar la voz.
- Tocar el retrato de quien habla repite la frase; tocar en cualquier otro sitio pasa a la siguiente
  (también se puede adelantar mientras habla).

## Accesibilidad y bienestar

- Sin destellos rápidos ni parpadeos de pantalla completa.
- Volumen de música bajo por defecto respecto a voces.
- Sin compras, anuncios, enlaces externos ni recogida de datos.
- Contraste suficiente en todo lo interactivo; nada importante se comunica solo por color
  (en secuencias de colores, cada color tiene también forma o sonido propio).

## Fuera del alcance (por ahora)

Multijugador, compras, niveles de dificultad, editor de niveles, móvil y web (posibles más adelante:
Godot exporta a Android y web, así que no se debe hacer nada que lo impida).
