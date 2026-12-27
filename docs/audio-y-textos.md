# Audio, diálogos y subtítulos

## Principio

**Toda frase se oye y se lee.** La voz garantiza que se entiende sin saber leer; el subtítulo
invita a relacionar lo que se oye con lo escrito y a querer aprender a leer.

## Textos

- Único archivo de textos: `data/textos/textos.csv` (formato de traducción de Godot).

  ```csv
  keys,es
  P1_NAVE_HOLA,¡Hola! Me llamo ___ y esta es mi nave.
  P1_NAVE_TUBERIA_SIN_LLAVE,Mmm... Necesito algo para apretar esto.
  ```
- Claves: `P<parte>_<ESCENARIO>_<QUE>` en MAYÚSCULAS. Textos comunes: `COMUN_<QUE>`.
- Estilo: la longitud es libre, pero con **estructuras sencillas** (sin subordinadas encadenadas ni
  incisos), preferentemente en presente, vocabulario concreto, signos de exclamación e interrogación
  de apertura y cierre, sin abreviaturas ni números en cifras.
- Ortografía normal con **mayúsculas y minúsculas**: el texto se muestra tal cual está en el CSV.
- Cada clave lleva, en un comentario de `docs/historia.md` o en una columna `notas`, quién la dice y en qué momento.

## Subtítulos

- Siempre visibles por defecto, en la parte inferior centrada, sobre una franja crema
  semitransparente con borde de tinta (coherente con el estilo).
- Tipografía grande (≥ 48 px a 1080p) y muy legible para quienes empiezan a leer.
  Candidata: **Andika** (SIL, licencia OFL, diseñada para alfabetización). Pendiente de
  descargar con el permiso del usuario; guardar con su licencia en `assets/fuentes/`.
- **Mayúsculas y minúsculas** según la ortografía normal; sin conversión al mostrar.
- **Sin resaltado palabra a palabra** por ahora (posible mejora futura: está en `docs/decisiones.md`).
- Retrato pequeño del personaje que habla a la izquierda del subtítulo (identifica sin leer).
- La frase espera a un clic para pasar a la siguiente; al terminar la voz (o al segundo, si no
  hay voz) aparece una flecha naranja que bota en la esquina derecha. Un clic en los primeros
  0,35 s se ignora para no saltar frases sin querer. Sin subtítulos o en las demos
  (`Dialogue.auto_advance`) pasan solas.
- Tocar el retrato repite la frase; tocar en cualquier otro sitio la adelanta.
- Máximo 3 líneas en pantalla; si una frase no cabe, dividirla en dos claves por un punto natural.

## Voces

- Un archivo por clave: `assets/voz/es/<CLAVE>.ogg` (Ogg Vorbis, mono, 44,1 kHz, normalizado a −16 LUFS).
- Si falta el audio de una clave, el juego no falla: el personaje «habla» durante un tiempo
  proporcional a la longitud de la frase y avisa en la consola.
- Voces provisionales: pendiente de decidir (opciones: grabar con voces reales, síntesis de voz).
  En el equipo existe `spd-say`, pero no hay motores de voz de calidad instalados.
  No instalar nada sin preguntar.
- Personajes no humanos (robot, criaturas) pueden hablar con una voz real procesada o con
  "galimatías" musical + subtítulo; la protagonista y la narración siempre con voz clara en español.

## Música

- Una pieza por parte (ambiental, en bucle, tranquila) + temas cortos de celebración y transición.
- Formato `.ogg`, en bucle sin cortes. Volumen por defecto: música −12 dB respecto a voces.
- La música baja automáticamente (*ducking*) mientras alguien habla.

## Efectos

- `.wav` cortos en `assets/sfx/`. Los provisionales salen de `tools/generar_sonidos.py`.
- Cada interacción tiene sonido; la repetición usa variación de tono (±8 %) para no cansar.
- Bucles ambientales (zumbido, vapor) en `Audio` con volumen bajo.

## Buses de audio

`Master` → `Musica`, `Voz`, `Efectos`, `Ambiente`. Volúmenes ajustables en las opciones de adultos.
