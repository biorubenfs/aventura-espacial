# Estilo visual

## Dirección de arte

Chatarra espacial entrañable: naves y planetas hechos de chapa remachada, tuberías de latón,
óxido, cables colgando y plantas raras. Todo parece dibujado a mano, gastado y acogedor, nunca
frío ni amenazante. Inspiración de **atmósfera** (Machinarium), con mundo, personajes y temática
propios: espacio, planetas y criaturas.

Referencia del aspecto actual: el prototipo (`./jugar.sh`).

## Paleta

| Uso | Colores |
|---|---|
| Contorno (tinta) | `#2b1d15` |
| Óxido | `#8b4a2b`, `#5e3420` |
| Ocres y chapa | `#b8894f`, `#8a7a4e`, `#7d6f47`, `#6f6c4c` |
| Latón | `#c79a4a`, `#8a6428`, brillo `#e0b66a` |
| Crema (papel, brillos) | `#ead9b0` |
| Verde azulado (metal pintado) | `#4e7774`, `#2f4c4c` |
| Espacio | `#2f5a68` → `#14303e` → `#081119` |
| Acentos (pocos, para lo interactivo e importante) | rojo `#c0442e`, verde `#7fb04a`, amarillo `#e9c46a`, rosa `#c98fa0` |

Regla: el fondo es apagado y terroso; **lo interactivo y los personajes llevan los acentos** para
que destaquen sin necesidad de flechas ni textos.

## Trazo y acabado

- Contorno oscuro de 3–4 px (a 1920×1080), ligeramente tembloroso; un segundo trazo fino y más
  transparente encima da el aspecto de boceto (ver `shape()` en `tools/generar_arte.py`).
- Volumen con degradados suaves; brillos de color crema; manchas de óxido y suciedad.
- Shader `grime` sobre las superficies grandes de metal para variar el color.
- Iluminación con sprites aditivos (lámparas, pantallas, luces de estado).

## Composición de un escenario

Capas, de atrás adelante:
1. **Exterior** (espacio, cielo de un planeta) con elementos lentos (planetas, estrellas que titilan).
2. **Pared o fondo** del escenario (una imagen grande).
3. **Objetos** interactivos y decorativos como sprites independientes.
4. **Personajes y objetos de suelo** ordenados por `y`.
5. **Luz** aditiva y partículas (polvo, vapor).
6. **Primer plano** oscuro en las esquinas (no tapar zonas de juego).
7. **Viñeta**.

Zona caminable: franja inferior de la pantalla (aprox. `y` 880–1010). El horizonte del suelo
alrededor de `y = 800`. Las cosas interactivas a la altura que alcanza la protagonista o
justificadas (escalera, palanca larga...).

## Personajes por piezas recortadas

Cada personaje se compone de piezas separadas (`assets/art/personajes/<nombre>/`), cada una en su
propio archivo con el **punto de giro documentado**:

| Pieza | Pivote |
|---|---|
| cuerpo | centro de la cadera |
| cabeza | base del cuello |
| pelo (detrás, delante y 2 mechones) | mechones: unión con la cabeza, para que se balanceen al andar |
| brazo superior / antebrazo / mano | hombro / codo / muñeca |
| pierna / pie | cadera / tobillo |
| ojos, pupilas, párpados, bocas | centro (para parpadear, mirar y hablar) |

**Protagonista**: niña astronauta, pelo rubio ondulado (media melena hasta la barbilla, raya a un
lado con flequillo en ola y una horquilla de estrella) que se ve a través de un casco de cristal
tipo pecera y **mono naranja de exploradora** de tela (cremallera, cuello vuelto crema, bolsillos
con solapa, parche de estrella en el hombro, puños remangados, cinturón de herramientas y guantes
de cuero), botella de aire verde azulada a la espalda con tubo hasta el casco y botas verdes con
cordones. Debe parecer una astronauta, no un robot: nada de paneles de luces, rótulas ni piezas
rígidas en el cuerpo (eso es de Tuerca). Ojos grandes y expresivos. Altura en pantalla ≈ 300 px en primer plano.
Bocas para hablar: al menos cerrada, abierta y "o" (sincronización básica con la voz).

Animaciones mínimas: reposo (respirar, parpadear), caminar, coger (alto, medio, bajo), usar
objeto, pensar, negar con la cabeza, celebrar, hablar, sorpresa.

## Arte provisional y arte final

- Mientras no haya ilustraciones, el arte se genera con `tools/generar_arte.py` siguiendo esta guía.
- El arte final puede ser SVG o PNG. Basta con sustituir el archivo **manteniendo nombre,
  tamaño de lienzo y pivote**. Si cambian, hay que actualizar la escena correspondiente.
- Nunca usar arte, personajes ni logotipos de otros juegos o marcas.
