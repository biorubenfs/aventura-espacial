# Historia

> Fuente de verdad del argumento. Se completa con el usuario parte a parte; la IA no debe
> inventar contenido de historia para implementarlo sin acordarlo antes aquí.
> Lo marcado como **(propuesta)** aún no está aprobado. Estado: **argumento completo aprobado**
(4 partes, 12 escenarios, 28 puzles); las frases son borrador hasta implementar cada escenario.

## Título provisional

**Blub vuelve a casa**

## Premisa

Duna vive en su vieja nave con Tuerca, su robot, y con Blub, una pequeña criatura que vive en un
tarro de agua. Un día Blub mira triste por el ojo de buey: a lo lejos se ve su planeta. Duna
entiende que Blub no es de un tarro, sino de su casa y de su familia, y decide llevarlo de vuelta.

Idea central: **querer a alguien también es ayudarle a ser libre y feliz.**

Origen de Blub: Duna lo encontró perdido y débil flotando en el espacio y lo cuidó
en el tarro hasta que se recuperó. Así Duna no es quien lo encerró, sino quien lo salvó; ahora toca
el siguiente paso de cuidarlo: devolverlo a casa.

## Personajes

| Personaje | Descripción | Estado |
|---|---|---|
| **Duna** | Protagonista. Niña astronauta de pelo rubio ondulado (media melena con horquilla de estrella), casco de cristal tipo pecera. Carácter: curiosa, valiente y cariñosa; habla con todo el mundo, también con las plantas y las máquinas. | Decidido |
| **Tuerca** | Robot compañero (el del prototipo). Torpe y entrañable, muy servicial. Habla con pitidos y palabras sueltas + subtítulo. Desde que aparece (P1E2), es quien da las pistas de nivel 3. | Decidido |
| **Blub** | Criatura rosa de un solo ojo con antenas; vive en agua. No habla: se expresa con burbujas, colores y risitas. | Decidido |
| Familia de Blub | Criaturas como Blub, con sus mismas manchas. Mamá, papá y hermanitos. Tímidos y asustadizos al principio. | Parte 4 |
| Abuelo Blub | Abuelo de la familia. Desconfía de los visitantes hasta que ve lo que Duna ha hecho por el planeta; entonces pide perdón. | Parte 4 |
| Guardián de la aldea | Criatura grande y tranquila que recibe a los visitantes y explica las costumbres. | Parte 4 |
| Abuela Caracola | Caracola espacial muy viejecita que cuida el faro del cinturón. Habla despacio y con cariño. | Parte 2 |
| Topi y su familia | Topos estelares mineros con casco y linterna. Topi es el más pequeño y se pierde. | Parte 2 |
| Pato-medusa | Criatura del lago de Blub, mitad pato y mitad medusa, que flota y hace «cuac» con eco. Agradecida y parlanchina. | Parte 3 |

## Valores por parte

| Parte | Valor principal |
|---|---|
| 1 | Empatía: darse cuenta de lo que siente el otro y escucharle |
| 2 | Ayudar a los demás |
| 3 | Cuidado de la naturaleza |
| 4 | Respeto a quien es diferente y amistad |

## Estructura

4 partes × ~3 escenarios × 2–3 puzles.

### Parte 1 — La nave
- Valor: empatía.
- Resumen: Duna descubre por qué está triste Blub, decide llevarlo a casa y prepara la vieja nave
  para el viaje hasta despegar.
- Escenarios: P1E1 El puente de mando · P1E2 La sala de máquinas · P1E3 El invernadero y la
  escotilla. Detalle en la sección «Parte 1 en detalle».

### Parte 2 — El cinturón de asteroides
- Valor: ayudar.
- Resumen: una roca golpea la nave al entrar en el cinturón y tienen que aterrizar. Duna ayuda a la
  Abuela Caracola y a la familia de topos; al final, esos amigos les ayudan a cruzar. La ayuda vuelve.
- Escenarios: P2E1 El asteroide del faro · P2E2 La mina de los topos estelares · P2E3 El paso de
  las grandes rocas. Detalle en la sección «Parte 2 en detalle».

### Parte 3 — El planeta de Blub
- Valor: cuidado de la naturaleza.
- Resumen: el planeta de Blub está gris y lleno de la chatarra que tiraron otras naves, y no hay
  rastro de su familia. Duna, Tuerca y Blub reciclan, limpian el río, dan una segunda vida a una nave
  vieja y despiertan el bosque. Mensaje: lo que ensuciamos podemos limpiarlo, y las cosas viejas
  pueden tener otra vida.
- Escenarios: P3E1 La playa de chatarra · P3E2 El río y la nave abandonada · P3E3 El bosque
  dormido. Detalle en la sección «Parte 3 en detalle».

### Parte 4 — La familia
- Valor: respeto a lo diferente y amistad.
- Resumen: la familia de Blub se esconde porque cree que los visitantes son quienes ensuciaron su
  planeta. Duna se gana su confianza con paciencia, hablando a su manera y respetando sus
  costumbres. Blub vuelve con su familia y todos los amigos celebran una gran fiesta.
- Escenarios: P4E1 El claro de los ojitos · P4E2 La aldea de las burbujas · P4E3 La gran fiesta y
  la despedida. Detalle en la sección «Parte 4 en detalle».

## Parte 1 en detalle

La nave está amarrada a una pequeña estación espacial. Sirve también de tutorial: caminar, tocar,
coger, usar y repetir secuencias. Los puzles van de más fácil a menos fácil.

Orden de dependencias:

```
E1·1 Telescopio ──► E1·2 Rumbo (la consola se apaga: sin energía)
                         │
E2·1 Engrasar a Tuerca ──► E2·2 Tubería ──► E2·3 Pilas del motor (vuelve la energía a toda la nave)
                                                   │
                          E3·1 Comida para Blub ◄──┘ (la persiana del invernadero funciona con energía)
                                   │
                          E3·2 Soltar amarras (necesita rumbo, motor y comida) ──► FIN DE LA PARTE 1
```

Las puertas entre las tres salas están siempre abiertas; si se intenta algo antes de tiempo, Duna
o Tuerca reaccionan con una pista de qué falta.

> Las frases son un borrador para revisar al implementar cada escenario. Al implementarlo pasan a
> `data/textos/textos.csv` con la clave indicada, que se convierte en su fuente de verdad.

### P1E1 — El puente de mando
- **Lugar y ambiente**: la sala del prototipo. Es por la mañana en la nave: luz cálida de la
  lámpara, el planeta anillado por el ojo de buey grande.
- **Qué cuenta**: Blub está triste, Duna descubre que echa de menos su casa y decide llevarlo.
- **Personajes**: Duna, Blub (en su tarro).
- **Juguetes**: la lámpara (se balancea), los ojos de buey (pasa un cometa), la radio (música para
  bailar; Duna y Blub bailan), el propio Blub cuando ya está contento.
- **Escena de entrada**: Duna se despierta y saluda; Blub no responde, pegado al cristal mirando fuera.
- **Puzles**:
  1. **¿Qué mira Blub?** · Coger el trapo del perchero → usarlo en el telescopio (está sucio) →
     mirar por el telescopio: primer plano del planeta lejano lleno de criaturas como Blub.
     · Pistas: (1) brilla el telescopio; (2) Duna piensa en el trapo; (3) Blub señala el trapo con
     las antenas y hace burbujas. · Recompensa: escena corta de la revelación.
  2. **Poner rumbo** · Tocar a Blub: brilla en una secuencia de 3 colores (cada color con su forma
     y su nota): **rojo ● → amarillo ★ → azul ■**. La consola tiene 5 botones (rojo ●, amarillo ★,
     verde ▲, azul ■, morado ♥). Repetirla en los botones de la consola. Si se falla, Blub la repite despacio.
     · Pistas: (1) Blub parpadea suave; (2) Duna piensa en Blub con colores; (3) Blub vuelve a
     mostrar la secuencia más despacio. · Recompensa: la ruta se dibuja en el mapa de la pared…
     y la consola se apaga con un «piuuu»: no hay energía.
- **Salidas**: puerta a la sala de máquinas (P1E2); escotilla hacia el invernadero (P1E3).
- **Frases**:
  - `P1_PUENTE_BUENOS_DIAS` — Duna: «¡Buenos días, Blub! ¿Jugamos?»
  - `P1_PUENTE_BLUB_TRISTE` — Duna: «¿Qué te pasa, Blub? Estás muy callado.»
  - `P1_PUENTE_QUE_MIRA` — Duna: «¿Qué estás mirando por la ventana?»
  - `P1_PUENTE_TELESCOPIO_SUCIO` — Duna: «¡Uy! No se ve nada. El cristal está sucio.»
  - `P1_PUENTE_REVELACION` — Duna: «¡Hay criaturas como tú! ¡Ese es tu planeta!»
  - `P1_PUENTE_ECHA_DE_MENOS` — Duna: «Echas de menos a tu familia, ¿verdad?»
  - `P1_PUENTE_DECISION` — Duna: «¡Ya sé! Te llevaré a casa. ¡Prometido!»
  - `P1_PUENTE_CODIGO` — Duna: «¿Me enseñas el camino con tus colores?»
  - `P1_PUENTE_SIN_ENERGIA` — Duna: «¡Oh, no! Se ha ido la luz. Necesitamos energía.»
  - `P1_PUENTE_BUSCAR_TUERCA` — Duna: «Tuerca sabe mucho de motores. ¡Voy a buscarle!»

### P1E2 — La sala de máquinas
- **Lugar y ambiente**: calderas, tuberías de latón, manómetros y un gran motor dormido. Más oscura
  y con vapor.
- **Qué cuenta**: Duna ayuda a Tuerca y, juntos, vuelven a poner en marcha la nave.
- **Personajes**: Duna, Tuerca.
- **Juguetes**: un gato mecánico que ronronea y se estira, una fila de botones que hacen ruidos
  graciosos, una caldera que eructa, el volante rojo de una tubería que hace sonar un silbato.
- **Puzles**:
  1. **Tuerca está atascado** · Tuerca tiene el brazo oxidado y chirría. Coger la aceitera de la
     estantería → usarla en Tuerca. · Pistas: (1) brilla la aceitera; (2) Duna piensa en la
     aceitera; (3) Tuerca mira la aceitera y hace «¿mmm?». · Recompensa: Tuerca se mueve, da las
     gracias y se une a Duna (desde aquí la sigue por la nave).
  2. **La tubería que pierde vapor** · La caja de herramientas está atascada: tocarla con Tuerca
     cerca hace que él la abra con su fuerza → coger la llave inglesa → usarla en la tubería
     (como en el prototipo). · Pistas: (1) brilla la caja; (2) Duna piensa en la llave inglesa;
     (3) Tuerca señala la caja. · Recompensa: el manómetro pasa a verde; Tuerca aplaude.
  3. **Las pilas del motor** · Tres pilas de tamaños distintos están desordenadas en una
     estantería. Colocarlas en los huecos del motor, que tienen el contorno de cada tamaño, de la
     pequeña a la grande. Si una no encaja, el hueco la rechaza con un «boing» simpático.
     · Pistas: (1) brillan los huecos; (2) Duna piensa en una pila pequeña; (3) Tuerca cuenta
     «pequeña, mediana, grande». · Recompensa: el motor arranca con un concierto de ruidos y
     vuelve la luz a toda la nave.
- **Salidas**: puerta al puente (P1E1); pasillo al invernadero (P1E3).
- **Frases**:
  - `P1_MAQUINAS_HOLA_TUERCA` — Duna: «¡Tuerca! ¿Estás bien?»
  - `P1_MAQUINAS_TUERCA_OXIDADO` — Tuerca: «Bip… brazo… no… ñiiic.»
  - `P1_MAQUINAS_ACEITE` — Duna: «Un poco de aceite y estarás como nuevo.»
  - `P1_MAQUINAS_TUERCA_GRACIAS` — Tuerca: «¡Bip, bip! ¡Gracias, Duna!»
  - `P1_MAQUINAS_PLAN` — Duna: «Vamos a llevar a Blub a su casa. ¿Me ayudas?»
  - `P1_MAQUINAS_TUERCA_SI` — Tuerca: «¡Sí! ¡Tuerca ayuda!»
  - `P1_MAQUINAS_VAPOR` — Duna: «Esta tubería pierde vapor. Hay que apretarla.»
  - `P1_MAQUINAS_PILAS` — Duna: «Las pilas van de la más pequeña a la más grande.»
  - `P1_MAQUINAS_MOTOR` — Duna: «¡El motor funciona! ¡Bravo, Tuerca!»

### P1E3 — El invernadero y la escotilla
- **Lugar y ambiente**: un pequeño jardín de la nave con macetas hechas de latas, una persiana
  grande hacia la estrella cercana y, al fondo, la escotilla con las palancas de los amarres.
- **Qué cuenta**: preparan la comida de Blub para el viaje y despegan.
- **Personajes**: Duna, Tuerca; Blub aparece en la escena final.
- **Juguetes**: flores que cantan una nota distinta cada una al tocarlas, una mariquita espacial
  que se esconde debajo de una hoja y vuelve a salir, una regadera de más que salpica a Tuerca.
- **Puzles**:
  1. **Comida para el viaje** · La planta de algas-fruta que come Blub está mustia. Coger la
     regadera → regar la planta → tocar el botón de la persiana para que entre la luz de la
     estrella (necesita la energía de P1E2). La planta crece y da tres frutas; cogerlas.
     · Pistas: (1) brilla la regadera, luego la persiana; (2) Duna piensa en agua y luego en el
     sol; (3) Tuerca dice «agua… luz…». · Recompensa: frutas en el inventario.
  2. **¡Soltar amarras!** · Tres palancas numeradas 1, 2 y 3 (número y puntos). Bajarlas en orden
     mientras Tuerca cuenta. Si se baja una fuera de orden, todas vuelven arriba y Tuerca empieza
     a contar otra vez. Solo funcionan con rumbo, motor y comida listos; si falta algo, Tuerca lo
     dice. · Pistas: (1) brilla la palanca 1; (2) Duna piensa en el número que toca; (3) Tuerca
     cuenta despacio señalando cada palanca. · Recompensa: escena de despegue: cuenta atrás,
     Blub en su tarro en la cabina, la nave sale de la estación y se enciende la primera estrella
     del mapa. **Fin de la Parte 1.**
- **Salidas**: escalera al puente (P1E1; arriba sale por una trampilla del suelo del puente); pasillo
  a la sala de máquinas (P1E2).
- **Frases**:
  - `P1_INVERNADERO_PLANTA_MUSTIA` — Duna: «Pobre planta. Tiene sed y está a oscuras.»
  - `P1_INVERNADERO_REGAR` — Duna: «Un poco de agua…»
  - `P1_INVERNADERO_LUZ` — Duna: «…y un poco de luz.»
  - `P1_INVERNADERO_FRUTAS` — Duna: «¡Mira, Blub! ¡Tu comida favorita!»
  - `P1_INVERNADERO_FALTA_ALGO` — Tuerca: «Bip… falta algo.»
  - `P1_INVERNADERO_CONTAR` — Tuerca: «Uno… dos… ¡tres!»
  - `P1_INVERNADERO_DESPEGUE` — Duna: «¡Agárrate, Blub! ¡Nos vamos a casa!»

## Parte 2 en detalle

Al salir de la estación, la nave entra en el cinturón de asteroides. Una roca pequeña le da un
golpe y Duna aterriza en el asteroide del faro. Nuevos tipos de reto: escuchar, encajar por forma,
equilibrar y contar hasta cinco. Eco con la historia principal: Topi, perdido, vuelve con su
familia, como volverá Blub.

Orden de dependencias:

```
E1·1 Luciérnagas ──► E1·2 Ascensor del faro (el faro se enciende)
                                │
E2·1 ¿Por dónde fue Topi? ──► E2·2 Rocas y vagoneta ──► E2·3 Topi tiene miedo (familia reunida)
                                │                                   │
                                └──────────► E3·1 Radio ◄───────────┘ (hay que haber ayudado a ambos)
                                                 │
                                        E3·2 Une las luces ──► FIN DE LA PARTE 2
```

La nave hace de «mapa»: desde la cabina se puede viajar entre los tres lugares. El paso de las
grandes rocas solo se intenta tras ayudar a la Abuela Caracola y a los topos; antes, Tuerca dice
que es muy peligroso ir solos.

### P2E1 — El asteroide del faro
- **Lugar y ambiente**: una roca gris azulada con un faro hecho de chatarra y latón. Es de noche y
  todo está apagado; solo brillan las estrellas.
- **Qué cuenta**: Duna conoce a la Abuela Caracola y le devuelve la luz a su faro.
- **Personajes**: Duna, Tuerca, Abuela Caracola.
- **Juguetes**: la Abuela Caracola (si la tocas se esconde en su concha y vuelve a asomar), un
  buzón espacial que escupe cartas de colores, piedras que rebotan como pelotas.
- **Puzles**:
  1. **Llamar a las luciérnagas** · Cada luciérnaga escondida (detrás de una roca, en una grieta,
     en el buzón) suena con una nota al tocarla. Hay que repetir en las campanas del faro el orden
     en que suenan (3 notas; cada campana tiene un color y suena igual que su luciérnaga).
     · Pistas: (1) brillan las campanas; (2) Duna piensa en una luciérnaga con una nota musical;
     (3) Tuerca toca la primera campana y señala la siguiente. · Recompensa: las luciérnagas
     vuelan hacia el faro.
  2. **Subir a la linterna** · Al ascensor le faltan 3 engranajes. Hay que encontrarlos y colocarlos
     en sus ejes, que tienen el contorno de cada tamaño y forma. · Pistas: (1) brillan los ejes
     vacíos; (2) Duna piensa en un engranaje; (3) Tuerca recoge uno y lo acerca a su sitio.
     · Recompensa: el ascensor sube, las luciérnagas entran en la linterna y el faro ilumina el
     cinturón.
- **Salidas**: la nave (viajar a P2E2 o P2E3).
- **Frases**:
  - `P2_FARO_ATERRIZAJE` — Tuerca: «¡Bip! ¡Golpe! Aterrizar… ya.»
  - `P2_FARO_HOLA_ABUELA` — Abuela Caracola: «Hola, pequeña. Hace mucho que no viene nadie.»
  - `P2_FARO_PROBLEMA` — Abuela Caracola: «Mis luciérnagas se asustaron y se fueron. Sin ellas, el faro no da luz.»
  - `P2_FARO_AYUDO` — Duna: «¡Yo te ayudo, Abuela Caracola!»
  - `P2_FARO_CAMPANAS` — Abuela Caracola: «Cada luciérnaga tiene su canción. Las campanas las llaman.»
  - `P2_FARO_ENGRANAJES` — Duna: «Al ascensor le faltan piezas.»
  - `P2_FARO_LUZ` — Abuela Caracola: «¡Qué luz tan bonita! Muchas gracias, Duna.»
  - `P2_FARO_REGALO` — Abuela Caracola: «Si alguna vez te pierdes, mi faro te enseñará el camino.»

### P2E2 — La mina de los topos estelares
- **Lugar y ambiente**: un asteroide hueco lleno de túneles, raíles, vagonetas y cristales que
  brillan. Luz cálida de farolillos.
- **Qué cuenta**: la familia de topos busca a Topi; Duna lo encuentra y le da su luz.
- **Personajes**: Duna, Tuerca, Mamá Topo y los hermanos, Topi.
- **Juguetes**: la vagoneta vacía (da un paseíto), un topo que ronca en una hamaca, cristales que
  suenan como un xilófono.
- **Puzles**:
  1. **¿Por dónde se fue Topi?** · Hay 3 túneles. Mamá Topo enseña el silbido de Topi. Al acercarse
     a cada túnel se oye un sonido distinto (goteo, viento y el silbido). Hay que elegir el del
     silbido. Si se elige otro, Duna escucha y dice lo que oye. · Pistas: (1) brillan las bocas de
     los túneles; (2) Duna piensa en una oreja; (3) Tuerca repite el silbido y gira la cabeza hacia
     el túnel correcto. · Recompensa: se oye a Topi más cerca.
  2. **Las rocas que tapan el túnel** · Hay que cargar las rocas en una vagoneta con dos cestos;
     solo arranca si los dos pesan lo mismo (una roca grande = dos pequeñas). La balanza dibujada
     en la vagoneta muestra si está equilibrada. Tuerca empuja. · Pistas: (1) brilla la balanza;
     (2) Duna piensa en una roca grande frente a dos pequeñas; (3) Tuerca pone la roca grande y
     señala las pequeñas. · Recompensa: el túnel queda libre.
  3. **Topi tiene miedo** · Topi está a oscuras al fondo y no quiere salir. Tocar a Topi con la
     linterna del casco de Duna (está en el inventario desde el principio de la parte): se la
     presta y Topi sale. · Pistas: (1) brilla el icono de la linterna; (2) Duna piensa en una
     linterna; (3) Tuerca dice «oscuro… miedo… ¿luz?». · Recompensa: la familia se reúne.
- **Salidas**: la nave.
- **Frases**:
  - `P2_MINA_MAMA_TOPO` — Mamá Topo: «¡Mi pequeño Topi se ha perdido en los túneles!»
  - `P2_MINA_SILBIDO` — Mamá Topo: «Topi silba así cuando está asustado.»
  - `P2_MINA_ESCUCHAR` — Duna: «Escucha, Tuerca… ¿Eso es Topi?»
  - `P2_MINA_GOTEO` — Duna: «Esto es agua que gotea.»
  - `P2_MINA_VIENTO` — Duna: «Esto es el viento.»
  - `P2_MINA_ROCAS` — Duna: «La vagoneta tiene que estar igual de llena por los dos lados.»
  - `P2_MINA_TOPI_MIEDO` — Topi: «Está muy oscuro… Tengo miedo.»
  - `P2_MINA_LINTERNA` — Duna: «Toma mi linterna, Topi. Te la presto.»
  - `P2_MINA_REUNIDOS` — Mamá Topo: «¡Topi! ¡Gracias, gracias, Duna!»
  - `P2_MINA_ECO_BLUB` — Duna: «¿Ves, Blub? Tú también volverás con los tuyos.»
  - `P2_MINA_PROMESA` — Mamá Topo: «Si necesitas ayuda, llámanos. Somos buenos cavando.»

### P2E3 — El paso de las grandes rocas
- **Lugar y ambiente**: la cabina de la nave frente a la zona más densa del cinturón; una roca
  gigante tapa el paso. Por la ventana se ven rocas flotando despacio.
- **Qué cuenta**: los amigos que Duna ha ayudado le devuelven la ayuda.
- **Personajes**: Duna, Tuerca, Blub; por radio y en pantalla, la Abuela Caracola y los topos.
- **Juguetes**: los muñequitos del salpicadero, que se balancean; Blub, que hace burbujas de
  nervios; un claxon que hace «mec-mec».
- **Puzles**:
  1. **Pedir ayuda por radio** · La radio tiene una rueda con dibujos. Hay que girarla hasta el
     símbolo de la caracola y pulsar el botón, y luego hasta el del topo. · Pistas: (1) brilla la
     rueda; (2) Duna piensa en la Abuela Caracola y en Topi; (3) Tuerca dice «¡Radio! ¡Amigos!».
     · Recompensa: los amigos responden y acuden.
  2. **Une las luces del camino** · El faro ilumina 5 rocas con números del 1 al 5 (número y
     puntos). Hay que tocarlas en orden; al tocar cada una se dibuja el camino. Mientras, los topos
     excavan un túnel en la roca gigante. · Pistas: (1) brilla la roca que toca; (2) Duna piensa en
     ese número; (3) Tuerca cuenta despacio y señala. · Recompensa: la nave cruza el túnel, todos
     se despiden y se enciende la segunda estrella del mapa. **Fin de la Parte 2.**
- **Salidas**: ninguna; al terminar se pasa a la Parte 3.
- **Frases**:
  - `P2_PASO_ROCA_GIGANTE` — Duna: «¡Una roca enorme! No podemos pasar.»
  - `P2_PASO_PELIGRO` — Tuerca: «Bip… peligroso… solos no.»
  - `P2_PASO_IDEA` — Duna: «¡Ya sé! Vamos a llamar a nuestros amigos.»
  - `P2_PASO_ABUELA_RADIO` — Abuela Caracola: «Enciendo el faro para ti, Duna.»
  - `P2_PASO_TOPOS_RADIO` — Mamá Topo: «¡Allá vamos! ¡A cavar!»
  - `P2_PASO_CRUZAR` — Duna: «¡Lo conseguimos! ¡Gracias, amigos!»
  - `P2_PASO_LECCION` — Duna: «Cuando ayudas a alguien, luego te ayudan a ti.»

## Parte 3 en detalle

La nave aterriza en la orilla del lago donde nació Blub. Todo está gris y en silencio. Nuevos retos:
clasificar, deshacer nudos en orden, seguir un dibujo paso a paso y reutilizar objetos.

Decisiones de esta parte:
- El reciclaje usa los **colores de los contenedores de España** (amarillo: envases y latas; azul:
  papel y cartón; verde: vidrio). Cada contenedor lleva además un dibujo en la tapa. Si algún día se
  traduce el juego, habrá que adaptarlo.
- **No hay culpables**: la nave abandonada solo es una nave vieja que se estrelló hace tiempo.

Orden de dependencias:

```
E1·1 Contenedores ──► E1·2 Pato-medusa enredado (la red vieja se guarda: será la cuerda)
                              │
E2·1 Cerrar fugas ──► E2·2 Filtro ──► E2·3 De chatarra a molino (aspas y rueda aquí; cuerda de E1)
                                              │
E3·1 Despertar a las abejas (dan semillas) ──► E3·2 Sembrar (necesita el agua del molino) ──► FIN DE LA PARTE 3
```

### P3E1 — La playa de chatarra
- **Lugar y ambiente**: un lago de aguas turbias con una orilla de arena gris llena de latas,
  botellas, papeles y trozos de naves. Cielo apagado, sin pájaros.
- **Qué cuenta**: llegan al hogar de Blub, lo encuentran sucio y empiezan a limpiarlo.
- **Personajes**: Duna, Tuerca, Blub (en su tarro, luego chapoteando), Pato-medusa.
- **Juguetes**: cangrejos que se esconden en latas y asoman, conchas que suenan al tocarlas, Blub
  chapoteando en la zona de agua ya limpia.
- **Escena de entrada**: Blub sale del tarro ilusionado, pero se para frente al agua sucia y se
  pone triste. Duna lo vuelve a meter con cuidado.
- **Puzles**:
  1. **Cada cosa a su contenedor** · 6 residuos repartidos por la playa (2 latas o envases, 2
     papeles, 2 botellas de vidrio). Coger cada uno y tocar el contenedor correcto. Si se elige mal,
     el contenedor lo devuelve con un «¡ups!» y su tapa enseña el dibujo de lo que admite.
     · Pistas: (1) brilla un residuo que queda; (2) Duna piensa en ese residuo junto al contenedor de
     su color; (3) Tuerca señala el contenedor correcto. · Recompensa: la orilla queda limpia y el
     agua de la orilla se aclara un poco.
  2. **El pato-medusa enredado** · Atrapado en una red vieja con 3 nudos. Hay que tocar los nudos
     en el orden en que brillan (uno brilla cada vez); si se toca otro, no pasa nada malo y el que
     toca brilla más fuerte. · Pistas: (1) el nudo que toca brilla; (2) Duna piensa en unas manos
     deshaciendo un nudo; (3) Tuerca dice «despacio… este». · Recompensa: el pato-medusa queda libre;
     Duna guarda la red vieja («no se tira: se puede usar»).
- **Salidas**: camino río arriba (P3E2); camino al bosque (P3E3), que al principio está tapado por
  la niebla gris y se abre tras arreglar el río.
- **Frases**:
  - `P3_PLAYA_LLEGADA` — Duna: «¡Ya hemos llegado, Blub! Este es tu lago.»
  - `P3_PLAYA_SUCIO` — Duna: «Oh… Está todo lleno de basura.»
  - `P3_PLAYA_BLUB_TRISTE` — Duna: «No te preocupes, Blub. Lo vamos a limpiar entre todos.»
  - `P3_PLAYA_CONTENEDORES` — Duna: «Las latas van al amarillo, el papel al azul y el vidrio al verde.»
  - `P3_PLAYA_UPS` — Duna: «¡Ups! Ese no es su sitio.»
  - `P3_PLAYA_LIMPIA` — Duna: «¡Mucho mejor! Mira qué brillante está la arena.»
  - `P3_PLAYA_PATO_AYUDA` — Pato-medusa: «¡Cuac! ¡Ayuda! ¡Estoy enredado!»
  - `P3_PLAYA_PATO_LIBRE` — Pato-medusa: «¡Libre! Muchas gracias, niña astronauta.»
  - `P3_PLAYA_RED` — Duna: «Esta red vieja no la tiro. Seguro que sirve para algo.»
  - `P3_PLAYA_PATO_RIO` — Pato-medusa: «El agua sucia baja por el río, desde una nave rota.»

### P3E2 — El río y la nave abandonada
- **Lugar y ambiente**: un río entre rocas; río arriba, una nave vieja medio hundida en la orilla
  pierde un líquido negro. Tuberías oxidadas y musgo gris.
- **Qué cuenta**: paran la suciedad, limpian el agua y convierten la nave vieja en un molino útil.
- **Personajes**: Duna, Tuerca, Blub; el pato-medusa viene nadando.
- **Juguetes**: una rana de chatarra que croa, piedras para saltar por el río (Duna hace equilibrio),
  la bocina de la nave vieja.
- **Puzles**:
  1. **Cerrar las fugas** · 3 tuberías de colores pierden líquido; cada volante tiene el mismo color
     y dibujo que su tubería. Tocar cada volante. · Pistas: (1) brilla un volante abierto; (2) Duna
     piensa en el volante del color de la fuga; (3) Tuerca señala la pareja. · Recompensa: deja de
     salir líquido negro.
  2. **Un filtro para el agua** · Junto al río hay un barril y un cartel con el dibujo de las capas.
     Poner, de abajo arriba: piedras grandes, piedras pequeñas, arena y plantas (cada material está
     en un montón cerca). · Pistas: (1) brilla el material que toca; (2) Duna piensa en el dibujo del
     cartel; (3) Tuerca señala el cartel y el montón. · Recompensa: el agua sale clara del filtro y
     el río se aclara.
  3. **De chatarra a molino** · Tuerca propone reutilizar la nave vieja. Hay que llevarle 3 piezas:
     las aspas (el ventilador roto de la nave), una rueda (de un carrito volcado) y una cuerda (la
     red vieja de P3E1). · Pistas: (1) brilla una pieza que falta; (2) Duna piensa en la pieza;
     (3) Tuerca dice el nombre de la pieza y señala. · Recompensa: la nave se convierte en un molino
     que bombea agua limpia hacia el bosque; la niebla del camino al bosque se disipa.
- **Salidas**: camino a la playa (P3E1); camino al bosque (P3E3).
- **Frases**:
  - `P3_RIO_NAVE_ROTA` — Duna: «¡Mira, Tuerca! Esa nave vieja ensucia el río.»
  - `P3_RIO_FUGAS` — Duna: «Hay que cerrar cada tubería con su volante.»
  - `P3_RIO_FILTRO` — Duna: «Con piedras y arena el agua se limpia. ¡Como en el dibujo!»
  - `P3_RIO_AGUA_LIMPIA` — Duna: «¡El agua sale limpia!»
  - `P3_RIO_TUERCA_IDEA` — Tuerca: «¡Bip! Nave vieja… no basura. ¡Molino!»
  - `P3_RIO_PIEZAS` — Duna: «Necesitamos unas aspas, una rueda y una cuerda.»
  - `P3_RIO_RED_CUERDA` — Duna: «¡La red vieja! Ya sabía yo que servía para algo.»
  - `P3_RIO_MOLINO` — Duna: «¡Una nave vieja convertida en molino! ¡Qué buena idea, Tuerca!»

### P3E3 — El bosque dormido
- **Lugar y ambiente**: árboles grises sin hojas, flores cerradas y una colmena dormida. Al regar,
  todo se llena de colores.
- **Qué cuenta**: devuelven la vida al planeta y aparecen, a lo lejos, los primeros indicios de la
  familia de Blub.
- **Personajes**: Duna, Tuerca, Blub; las abejas; al final, unos ojitos tímidos.
- **Juguetes**: setas que botan, un árbol que estornuda hojas secas, un gusano que asoma por un
  agujero y saluda.
- **Puzles**:
  1. **Despertar a las abejas** · Las flores están cerradas. Tocar la colmena con suavidad (un solo
     toque: Duna la acaricia y tararea); las abejas salen, abren las flores y dejan caer semillas de
     tres formas (redonda, alargada, con pinchos). Cogerlas. · Pistas: (1) brilla la colmena;
     (2) Duna piensa en una abeja dormida; (3) Tuerca dice «suave… suave». · Recompensa: 3 semillas.
  2. **Sembrar** · Hay 3 hoyos con la forma de cada semilla dibujada en un cartelito. Poner cada
     semilla en su hoyo y abrir la compuerta del agua del molino. · Pistas: (1) brilla un hoyo vacío;
     (2) Duna piensa en la semilla de esa forma; (3) Tuerca señala la pareja. · Recompensa: el bosque
     florece de golpe. Entre los arbustos aparecen unos ojitos tímidos que miran y desaparecen. Blub
     se pone a brillar de emoción. Se enciende la tercera estrella del mapa. **Fin de la Parte 3.**
- **Salidas**: camino al río (P3E2).
- **Frases**:
  - `P3_BOSQUE_DORMIDO` — Duna: «Los árboles están dormidos. No tienen ni una hoja.»
  - `P3_BOSQUE_COLMENA` — Duna: «Shhh… Hay que despertar a las abejas con cariño.»
  - `P3_BOSQUE_SEMILLAS` — Duna: «¡Semillas! Cada una tiene una forma distinta.»
  - `P3_BOSQUE_SEMBRAR` — Duna: «Cada semilla en su sitio… y ahora, ¡agua!»
  - `P3_BOSQUE_FLORECE` — Duna: «¡Mira, Blub! ¡Tu planeta se ha despertado!»
  - `P3_BOSQUE_OJITOS` — Duna: «¿Has visto eso? ¡Alguien nos está mirando!»
  - `P3_BOSQUE_LECCION` — Duna: «Lo que se ensucia, se puede limpiar. ¡Si lo hacemos juntos!»

## Parte 4 en detalle

La familia de Blub vive en el planeta, pero se esconde: cree que los visitantes son quienes
ensuciaron su hogar. Retos nuevos: esperar con paciencia, comunicarse a su manera, respetar
costumbres y comparar detalles. Cierra los hilos del juego: el código de colores de la Parte 1 era
un saludo, el álbum cuenta todo lo hecho y vuelven todos los amigos.

Detalles que enlazan con partes anteriores:
- **El saludo**: la secuencia de colores que Blub enseñó en P1E1 era su forma de decir «hola». Duna
  contesta con la luz del pecho de Tuerca, que puede cambiar de color (su linterna se la prestó a Topi).
- **La fruta de algas**: queda una en la despensa de la nave desde la Parte 1.
- **El casco de pecera** de Duna le permite bucear: así entra en la aldea bajo el lago.

Orden de dependencias:

```
E1·1 Sin asustar ──► E1·2 Hablar en su idioma ──► E2·1 Costumbres ──► E2·2 La familia de Blub
                                                                               │
                                       E2·3 El abuelo desconfiado ◄────────────┘
                                                │
                     E3·1 Preparar la fiesta ──► E3·2 La canción de todos ──► FINAL
```

### P4E1 — El claro de los ojitos
- **Lugar y ambiente**: un claro del bosque ya florecido, con arbustos grandes, lianas y luz verde
  y dorada.
- **Qué cuenta**: Duna se gana la confianza de las criaturas sin forzarlas.
- **Personajes**: Duna, Tuerca, Blub, criaturitas de la aldea.
- **Juguetes**: criaturitas que hacen burbujas si las miras desde lejos, un caracol con un farolillo,
  un columpio de liana.
- **Puzles**:
  1. **Sin asustar** · Si Duna se acerca a los arbustos, los ojitos se esconden (no cuenta como
     fallo; Duna lo dice en voz alta). Hay que dejar la fruta de algas sobre una hoja grande y tocar
     la roca del otro lado para sentarse a esperar. Las criaturitas salen poco a poco y prueban la
     fruta. · Pistas: (1) brilla la hoja grande; (2) Duna piensa en la fruta sobre la hoja y en ella
     sentada lejos; (3) Tuerca dice «shhh… esperar». · Recompensa: las criaturitas salen.
  2. **Hablar en su idioma** · Una criaturita brilla en una secuencia de colores (la de Blub en
     P1E1). Hay que responder con la misma secuencia tocando los colores en el pecho de Tuerca.
     · Pistas: (1) la criaturita repite la secuencia; (2) Duna piensa en Blub brillando en el puente
     de la nave; (3) Blub la repite despacio junto a Duna. · Recompensa: las criaturas responden
     contentas y llevan a Duna hacia la aldea.
- **Salidas**: camino al lago y a la aldea (P4E2).
- **Frases**:
  - `P4_CLARO_SE_ESCONDEN` — Duna: «¡Se han escondido! Les he asustado.»
  - `P4_CLARO_IDEA` — Duna: «Les dejaré un regalo y esperaré sin hacer ruido.»
  - `P4_CLARO_SALEN` — Duna: «Mira, Tuerca… Están saliendo.»
  - `P4_CLARO_COLORES` — Duna: «¡Esos son los colores de Blub! ¡Era un saludo!»
  - `P4_CLARO_HOLA` — Duna: «Hola, amigos. Venimos en paz.»
  - `P4_CLARO_ACOMPANAR` — Duna: «¡Quieren que les sigamos!»

### P4E2 — La aldea de las burbujas
- **Lugar y ambiente**: el fondo del lago, ya limpio: casas de concha y burbujas, plantas que se
  mecen, peces de luz. Todo en tonos azul verdoso y rosa.
- **Qué cuenta**: Duna respeta las costumbres de la aldea, encuentra a la familia de Blub y convence
  al abuelo de que los visitantes también pueden cuidar el planeta.
- **Personajes**: Duna, Tuerca, Blub, Guardián de la aldea, familia de Blub, Abuelo Blub, vecinos.
- **Juguetes**: peces de luz que siguen el dedo, una concha-tambor, burbujas que explotan con «plop».
- **Escena de entrada**: Duna se pone bien el casco de pecera y bucea con Tuerca, que flota con un
  flotador.
- **Puzles**:
  1. **Costumbres de la aldea** · El guardián explica que en la aldea se entra descalzo y se saluda
     haciendo burbujas. Tocar a Duna para quitarse las botas y tocar al guardián para saludar con
     burbujas. Tuerca no sabe hacer burbujas: coger una pajita de caña y dársela. · Pistas: (1) brilla
     lo que toca (botas, guardián, pajita); (2) Duna piensa en el paso siguiente; (3) el guardián lo
     repite con calma. · Recompensa: pueden entrar en la aldea.
  2. **¿Quién es la familia de Blub?** · 4 familias asoman a sus casas, cada una con un dibujo de
     manchas distinto. Tocar la que tiene las mismas manchas que Blub. Si se elige otra, esa familia
     saluda amable y enseña que sus manchas son diferentes. · Pistas: (1) Blub brilla enseñando sus
     manchas; (2) Duna piensa en las manchas de Blub; (3) Blub nada hacia la casa correcta.
     · Recompensa: se abre la casa de la familia… pero el abuelo se pone delante.
  3. **El abuelo desconfiado** · El abuelo no se fía de los visitantes. Abrir el álbum de la nave y
     enseñarle los dibujos de la playa limpia, el molino y el bosque florecido (tocar las 3 páginas).
     · Pistas: (1) brilla el álbum en el inventario; (2) Duna piensa en el álbum; (3) Tuerca dice
     «¡Álbum! ¡Enseñar!». · Recompensa: el abuelo se emociona y pide perdón. Blub se reúne con su
     familia: abrazos de burbujas.
- **Salidas**: subir al claro y a la fiesta (P4E3).
- **Frases**:
  - `P4_ALDEA_GUARDIAN` — Guardián: «Bienvenidos. Aquí entramos descalzos y saludamos con burbujas.»
  - `P4_ALDEA_RARO` — Duna: «¡Qué costumbre tan divertida! Vamos a hacerlo como ellos.»
  - `P4_ALDEA_TUERCA_BURBUJAS` — Tuerca: «Bip… Tuerca… no sabe…»
  - `P4_ALDEA_MANCHAS` — Duna: «La familia de Blub tiene las mismas manchas que él.»
  - `P4_ALDEA_OTRA_FAMILIA` — Duna: «Sus manchas son diferentes. ¡Pero son muy bonitas!»
  - `P4_ALDEA_ABUELO` — Abuelo Blub: «Los visitantes solo traen basura. ¡Marchaos!»
  - `P4_ALDEA_ALBUM` — Duna: «Mire, abuelo. Hemos limpiado su planeta entre todos.»
  - `P4_ALDEA_PERDON` — Abuelo Blub: «Me equivoqué contigo. Perdóname, pequeña.»
  - `P4_ALDEA_REUNIDOS` — Duna: «¡Blub está en casa! ¡Con su familia!»

### P4E3 — La gran fiesta y la despedida
- **Lugar y ambiente**: el claro por la noche, con farolillos, un pequeño escenario de raíces y una
  charca. Llegan las naves de los amigos.
- **Qué cuenta**: todos los amigos celebran juntos; Blub y Duna se despiden.
- **Personajes**: todos: Duna, Tuerca, Blub y su familia, Abuelo Blub, Abuela Caracola con sus
  luciérnagas, Topi y su familia, Pato-medusa.
- **Juguetes**: guirnaldas que suenan, un pastel de algas que tiembla, Tuerca bailando.
- **Puzles**:
  1. **Preparar la fiesta** · Colocar a cada amigo en su sitio favorito: las luciérnagas en los
     farolillos, los topos junto al escenario y el Pato-medusa en la charca (tocar al amigo y luego
     su sitio; cada sitio tiene un dibujo del amigo). · Pistas: (1) brilla un sitio vacío; (2) Duna
     piensa en el amigo de ese sitio; (3) Tuerca acompaña al amigo hasta allí. · Recompensa: todo
     listo para la fiesta.
  2. **La canción de todos** · Juego libre de música: cada amigo toca su sonido (campanas, cristales,
     «cuac» y burbujas) en el orden que se quiera; no se puede fallar. Cuando han sonado todos,
     empieza la canción final. · Pistas: (1) brilla un amigo que aún no ha tocado; (2) Duna piensa en
     una nota musical; (3) Tuerca anima: «¡Todos! ¡Música!». · Recompensa: escena final.
- **Escena final**: baile de todos. Blub regala a Duna la semilla que brilla. Abrazos y despedida.
  La nave vuelve a casa; Duna y Tuerca plantan la semilla en el tarro vacío, que se llena de flores.
  Se enciende la cuarta estrella y el mapa queda completo. Créditos con dibujos de todos los amigos.
- **Frases**:
  - `P4_FIESTA_LLEGAN` — Duna: «¡Han venido todos nuestros amigos!»
  - `P4_FIESTA_PREPARAR` — Duna: «Cada amigo en su sitio favorito.»
  - `P4_FIESTA_MUSICA` — Duna: «¡Que suene la música!»
  - `P4_FIESTA_REGALO` — Duna: «¿Una semilla que brilla? ¡Gracias, Blub!»
  - `P4_FIESTA_ADIOS` — Duna: «Te voy a echar de menos. Pero aquí eres feliz.»
  - `P4_FINAL_CASA` — Duna: «Ya estamos en casa, Tuerca.»
  - `P4_FINAL_FLORES` — Duna: «Mira… El tarro de Blub se ha llenado de flores.»
  - `P4_FINAL_LECCION` — Duna: «Querer a alguien es ayudarle a ser feliz.»

## Final

Blub se reúne con su familia y se queda en su planeta, libre. Antes de despedirse le regala a Duna
una **semilla que brilla**. Duna y Tuerca vuelven a casa y plantan la semilla en el tarro vacío,
que se llena de flores. Se enciende la cuarta estrella y el mapa queda completo. Créditos con
dibujos de todos los amigos.

## Hilo visual de progreso

En la pared del puente hay un mapa con la ruta. Al completar cada parte se enciende una estrella en
el mapa.

**Álbum de la nave**: un cuaderno en la cabina que recoge un dibujo de cada logro importante
(uno por escenario como mínimo: la ruta en el mapa, el motor en marcha, el despegue, el faro
encendido, Topi con su familia, la playa limpia, el molino, el bosque florecido…). Se puede abrir en
cualquier momento para mirar los dibujos y oír a Duna contar lo que pasó. En P4E2 sirve para
convencer al Abuelo Blub.

## Plantilla de escenario

```
### P<n>E<m> — Nombre del escenario
- Lugar y ambiente:
- Qué cuenta de la historia:
- Personajes presentes:
- Objetos de juguete (reaccionan sin ser necesarios):
- Puzles:
  1. Objetivo · pasos · pistas (nivel 1/2/3) · recompensa
- Salidas y conexiones:
- Frases clave (claves de textos.csv):
```
