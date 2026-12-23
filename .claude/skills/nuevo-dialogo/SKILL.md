---
name: nuevo-dialogo
description: Cómo añadir o cambiar frases del juego (texto en textos.csv, subtítulo y voz). Úsala siempre que un personaje o el narrador diga algo nuevo.
---

# Añadir frases

1. Lee `docs/audio-y-textos.md` (reglas de estilo y formato).
2. Escribe la frase con el estilo acordado: longitud libre pero estructura sencilla (sin
   subordinadas encadenadas ni incisos), mayúsculas y minúsculas normales, vocabulario sencillo
   y signos de apertura y cierre. Las frases de historia deben coincidir
   con `docs/historia.md`.
3. Añádela a `data/textos/textos.csv` con clave `P<parte>_<ESCENARIO>_<QUE>` (o `COMUN_<QUE>`),
   entrecomillando el texto si lleva comas.
4. En el código: `await Dialogue.say(&"<PERSONAJE>", "<CLAVE>")`. Nunca texto literal.
5. Voz: `assets/voz/es/<CLAVE>.ogg` si existe. Si no, el juego reparte el tiempo por longitud;
   apunta la clave como pendiente de grabar en el resumen al usuario.
6. Ejecuta las pruebas (`test_textos` valida el CSV).
