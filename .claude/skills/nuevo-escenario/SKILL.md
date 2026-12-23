---
name: nuevo-escenario
description: Pasos para crear un escenario jugable nuevo (escena, arte, puntos calientes, puzles, textos, pistas y demo). Úsala cuando haya que añadir o rehacer un escenario del juego.
---

# Crear un escenario

Requisito: el escenario debe estar descrito en `docs/historia.md` con la plantilla de escenario.
Si no lo está, propónselo al usuario y espera su visto bueno antes de implementar.

1. Lee `docs/diseno.md`, `docs/arquitectura.md` y `docs/estilo-visual.md`.
2. **Arte**: crea o genera los assets en `assets/art/parte<N>/<escenario>/` (fondo, objetos
   separados, primer plano). Respeta la paleta, las capas y la zona caminable. Importa.
3. **Escena** `scenes/parte<N>/<escenario>.tscn` heredando de la escena base de escenario:
   capas, `NavigationRegion2D` del suelo, nodo con `y_sort_enabled`, `Hotspot` por objeto con su
   `stand_point`, puntos de entrada y salidas.
4. **Lógica** `scripts/parte<N>/<escenario>.gd`: conecta los `activated` de los hotspots; estado
   siempre en `GameState` con banderas `p<N>_<cosa>_<estado>`; `_update_visuals()` reconstruye la
   escena a partir del estado.
5. **Objetos de juguete**: al menos 2 que reaccionen sin ser necesarios.
6. **Textos**: añade las claves a `data/textos/textos.csv` (ver habilidad `nuevo-dialogo`).
7. **Pistas** de 3 niveles por puzle, registradas en `Hints`.
8. **Demo**: añade los pasos de la solución para `--demo`.
9. Repasa la lista de comprobación de `docs/flujo-de-trabajo.md` y ejecuta la habilidad `verificar`.
10. Actualiza `docs/historia.md` si algo cambió durante la implementación.
