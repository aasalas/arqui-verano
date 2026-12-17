<!-- Fuente: docs/context/presentaciones/Semana_11/ejercicios_cap11.pdf | Docling, ocr=True -->
# ejercicios_cap11

## Página 1

## Ejercicios de Práctica

## Capítulo 11: Sistemas de E/S

## Buses de E/S y arbitración

Ejercicio 1 — Ancho de banda de un bus Un bus de E/S opera a 40 MHz y transfiere 64 bits de datos en cada ciclo. Un disco conectado al bus necesita 180 MB/s de ancho de banda sostenido, y una tarjeta de red necesita 100 MB/s. ¿Es posible que ambos dispositivos transfieran datos simultáneamente a su tasa requerida? Justifique con el cálculo del ancho de banda total del bus.

Ejercicio 2 — Arbitración por prioridad fija Un bus tiene cuatro dispositivos conectados, con identificadores (IDs) 1, 2, 3 y 4, donde un ID más alto tiene mayor prioridad. El ancho de banda total del bus es 120 MB/s. El dispositivo 4 necesita 50 MB/s, el dispositivo 3 necesita 60 MB/s, el dispositivo 2 necesita 40 MB/s y el dispositivo 1 necesita el resto que esté disponible. Suponga que cada dispositivo, al perder el arbitraje, vuelve a solicitar el bus inmediatamente. Determine cuánto ancho de banda logra usar efectivamente cada dispositivo.

Ejercicio 3 — Arbitración justa Retome el escenario del Ejercicio 2, pero ahora suponga que el bus usa una política de arbitraje justa, en la que el dispositivo que lleva más tiempo esperando obtiene la siguiente oportunidad de usar el bus. ¿Cómo cambia el reparto de ancho de banda entre los cuatro dispositivos?

Ejercicio 4 — Tiempo de una operación de bus Un protocolo de bus requiere 8 ns para que un dispositivo solicite el uso del bus, 12 ns para completar el proceso de arbitraje, y un promedio de 15 ns para completar la operación una vez que se concede el acceso. ¿Cuántas operaciones por segundo puede completar este bus, en promedio?

## Interrupciones y polling

Ejercicio 5 — Orden de atención de interrupciones Un procesador tiene seis líneas de interrupción (numeradas de 0 a 5), donde el número más bajo tiene mayor prioridad. El procesador inicia sin interrupciones pendientes y ocurre la siguiente secuencia de interrupciones, en este orden: 3, 5, 2, 0, 4, 1, 2. Suponga que atender una interrupción toma el tiempo suficiente para que lleguen dos interrupciones adicionales mientras se atiende la primera, y que las interrupciones no pueden interrumpirse entre sí. ¿En qué orden se atienden las siete interrupciones?

Ejercicio 6 — Polling versus interrupciones Un procesador requiere 800 ciclos para realizar un cambio de contexto y comenzar a ejecutar un manejador de interrupción (y el mismo número de ciclos para regresar al programa original), o bien 400 ciclos para sondear (hacer polling de) un dispositivo de E/S. Un dispositivo conectado a ese procesador genera 120 solicitudes por segundo, cada una de las cuales toma 8,000 ciclos resolver una vez que el manejador ha iniciado. Por defecto, el procesador sondea el dispositivo cada 0.4 ms si no usa interrupciones. a. ¿Cuántos ciclos por segundo dedica el procesador a atender este dispositivo si se usan interrupciones? b. ¿Cuántos ciclos por segundo se dedican a E/S si se usa polling (incluyendo todos los intentos de sondeo)? c. ¿Con qué frecuencia tendría que sondear el procesador para consumir la misma cantidad de ciclos por segundo que con interrupciones?

---

## Página 2

## E/S mapeada a memoria y DMA

Ejercicio 7 — Dirección de un registro de control Un sistema reserva 1,024 bytes de espacio de direcciones para los registros de control de cada dispositivo de E/S conectado a una línea de interrupción. El bloque correspondiente a la línea de interrupción 3 comienza en la dirección 0x4000. Un disco conectado a esa línea tiene sus registros de control organizados así: Command en el offset 0, Cylinder en el offset 4, Head en el offset 8, Sector en el offset 12, Dirección de inicio en el offset 16 y Tamaño en el offset 20. ¿Cuál es la dirección del registro Sector?

Ejercicio 8 — DMA versus copia por el procesador Un dispositivo de E/S transfiere 16 MB/s de datos hacia la memoria a través de un bus de E/S cuyo ancho de banda total es 128 MB/s. Los datos se transfieren en bloques independientes de 8 KB cada uno. El procesador opera a 250 MHz. Sin DMA, el procesador debe copiar cada palabra transferida (puede asumir, para este ejercicio, que el procesador está ocupado durante toda la transferencia de cada bloque). Con DMA, iniciar una transferencia toma 1,200 ciclos y responder a la interrupción de finalización toma 1,800 ciclos por bloque. ¿Qué fracción del tiempo del procesador se dedica a esta transferencia, con y sin DMA?

## Discos duros

Ejercicio 9 — Capacidad de un disco Un disco duro tiene 6 platters, cada uno con 1,800 tracks, 896 sectores por track (número fijo de sectores por track) y sectores de 512 bytes. ¿Cuál es la capacidad total del disco? (Use las definiciones de arquitectura de computadoras: 1 MB = 2² ⁰ bytes, 1 GB = 2³ bytes.) ⁰ ⁰

Ejercicio 10 — Latencia rotacional y tiempo de transferencia Un disco gira a 7,200 rpm y cada track contiene 640 sectores. Calcule: (a) el tiempo de una rotación completa, (b) la latencia rotacional promedio de una solicitud, y (c) el tiempo de transferencia de un solo sector.

Ejercicio 11 — Comparación de algoritmos de planificación La cabeza de un disco se encuentra actualmente en el track 50. Llegan, en este orden, solicitudes para los tracks: 85, 20, 95, 40, 10, 70. Determine el orden en que se atienden las solicitudes, y la distancia total recorrida por la cabeza (en número de tracks), bajo cada uno de los siguientes algoritmos: a. FCFS (firstcome-first-serve) b. SSTF (shortest-seek-time-first) c. LOOK, suponiendo que la cabeza inicia moviéndose hacia los tracks de número más alto

Ejercicio 12 — Starvation en SSTF Explique, con un ejemplo propio de al menos cuatro solicitudes, cómo el algoritmo SSTF puede hacer que una solicitud nunca sea atendida

---

## Página 3

(starvation), y explique por qué el algoritmo LOOK no sufre de este mismo problema.

## Sección 2: Respuestas

## Buses de E/S y arbitración

Respuesta 1 El ancho de banda total del bus es:

<!-- formula-not-decoded -->

El disco necesita 180 MB/s y la tarjeta de red necesita 100 MB/s, para un total de 280 MB/s. Como 280 MB/s &lt; 320 MB/s, sí es posible que ambos dispositivos transfieran simultáneamente a su tasa requerida, con 40 MB/s de margen disponible para otros dispositivos.

Respuesta 2 Con arbitraje de prioridad fija por ID (mayor ID gana siempre que lo solicite):

- El dispositivo 4 (máxima prioridad) obtiene siempre que pide, así que usa sus 50 MB/s completos.
- Quedan 120 − 50 = 70 MB/s disponibles. El dispositivo 3 solo pierde el arbitraje frente al dispositivo 4, así que logra sus 60 MB/s completos.
- Quedan 70 − 60 = 10 MB/s disponibles. El dispositivo 2 pide 40 MB/s pero solo puede obtener los 10 MB/s restantes, porque pierde frente a los dispositivos 3 y 4 cada vez que estos quieren el bus.
- El dispositivo 1 (la prioridad más baja) no logra ancho de banda (0 MB/s), ya que siempre pierde el arbitraje frente a los otros tres mientras alguno de ellos quiera usar el bus.

Respuesta 3 Con una política justa (el que ha esperado más tiempo tiene prioridad), cada dispositivo que pierde una ronda de arbitraje queda con la prioridad más alta para la siguiente, así que, en promedio, los cuatro dispositivos terminan repartiéndose el ancho de banda en partes iguales: 120 MB/s ÷ 4 = 30 MB/s cada uno. (Nótese que en este caso ningún dispositivo logra su ancho de banda deseado completo salvo el dispositivo 2 si pedía menos de 30 MB/s — pero aquí todos piden más de 30 MB/s salvo que el dispositivo 1 reciba el remanente; el punto central del ejercicio es mostrar que la política justa evita que el dispositivo 1 quede en starvation total, como sí ocurría con prioridad fija.)

Respuesta 4 El tiempo total por operación es la suma de solicitud, arbitraje y finalización:

<!-- formula-not-decoded -->

Operaciones por segundo:

<!-- formula-not-decoded -->

---

## Página 4

## Interrupciones y polling

Respuesta 5 Se mantiene una lista de interrupciones pendientes y, cuando el procesador queda libre, atiende siempre la de mayor prioridad (menor número) entre las pendientes:

- Llega la interrupción 3; se empieza a atender. Mientras se atiende, llegan dos más: 5 y 2.
- Entre las pendientes {5, 2}, se atiende primero la 2 (mayor prioridad). Mientras se atiende, llegan 0 y 4.
- Entre las pendientes {5, 0, 4}, se atiende la 0. Mientras se atiende, llega 1.
- Entre las pendientes {5, 4, 1}, se atiende la 1. Mientras se atiende, llega 2 (la segunda vez).
- Entre las pendientes {5, 4, 2}, se atiende la 2.
- Entre las pendientes {5, 4}, se atiende la 4.
- Queda solo la 5, se atiende.

## Orden final de atención: 3, 2, 0, 1, 2, 4, 5.

Respuesta 6 a. Con interrupciones: cada una de las 120 solicitudes por segundo requiere 800 (iniciar el manejador) + 8,000 (resolver la solicitud) + 800 (regresar al programa original) = 9,600 ciclos. Total:

<!-- formula-not-decoded -->

- b. Con polling: el procesador sondea cada 0.4 ms, es decir, 2,500 veces por segundo (1/0.0004 s). Cada sondeo cuesta 400 ciclos, lo que da 2,500 × 400 = 1,000,000 ciclos/s solo en el acto de sondear. Además, en 120 de esos sondeos por segundo se encuentra una solicitud pendiente, cada una de las cuales cuesta 8,000 ciclos resolverla: 120 × 8,000 = 960,000 ciclos/s adicionales. Total con polling:

<!-- formula-not-decoded -->

- c. Para que el polling consuma los mismos 1,152,000 ciclos/s que las interrupciones, y dado que 960,000 ciclos/s ya se gastan atendiendo las solicitudes reales encontradas, quedan disponibles 1,152,000 − 960,000 = 192,000 ciclos/s para el acto de sondear. A 400 ciclos por sondeo:

<!-- formula-not-decoded -->

Es decir, el procesador tendría que sondear cada 1/480 s ≈ 2.08 ms para igualar el costo de usar interrupciones.

## E/S mapeada a memoria y DMA

Respuesta 7 La dirección base del bloque de la línea de interrupción 3 es 0x4000, y el offset del registro Sector es 12 (0xC). La dirección del registro es:

<!-- formula-not-decoded -->

---

## Página 5

Respuesta 8 Sin DMA: el dispositivo usa 16 MB/s de los 128 MB/s de ancho de banda total del bus, es decir, el procesador está ocupado copiando datos durante:

<!-- formula-not-decoded -->

Con DMA: el tamaño de cada bloque es 8 KB, y la tasa de transferencia es 16 MB/s, por lo que se transfieren:

<!-- formula-not-decoded -->

Cada bloque cuesta 1,200 + 1,800 = 3,000 ciclos de atención del procesador (iniciar la DMA y responder la interrupción final). Ciclos por segundo dedicados a DMA:

<!-- formula-not-decoded -->

El procesador opera a 250 MHz = 250,000,000 ciclos/s, así que la fracción de tiempo dedicada es:

<!-- formula-not-decoded -->

Es decir, DMA reduce la sobrecarga del procesador de 12.5% a aproximadamente 2.46%, menos de la cuarta parte de la sobrecarga sin DMA.

## Discos duros

Respuesta 9 Cada sector tiene 512 bytes y cada track tiene 896 sectores, por lo que cada track almacena:

<!-- formula-not-decoded -->

Cada platter tiene 1,800 tracks:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

La capacidad total del disco es aproximadamente 4.615 GB (usando 1 GB = 2³ bytes). ⁰ ⁰

Respuesta 10 a. A 7,200 rpm, el disco completa 7,200 revoluciones en 60 segundos, es decir, una revolución cada:

Con 6 platters:

---

## Página 6

<!-- formula-not-decoded -->

- b. La latencia rotacional promedio es, en promedio, media rotación:

<!-- formula-not-decoded -->

- c. El tiempo de transferencia de un sector es el tiempo de una rotación dividido entre el número de sectores por track:

<!-- formula-not-decoded -->

Respuesta 11 La cabeza inicia en el track 50. Las solicitudes pendientes son: 85, 20, 95, 40, 10, 70.

- a. FCFS (en el orden de llegada): 50 → 85 → 20 → 95 → 40 → 10 → 70. Distancia recorrida: |85−50| + |20−85| + |95−20| + |40−95| + |10−40| + |70−10| = 35 + 65 + 75 + 55 + 30 + 60 = 320 tracks .
- b. SSTF (siempre el más cercano a la posición actual): desde 50, el más cercano es 40 (distancia 10); desde 40, el más cercano entre los restantes {85,20,95,10,70} es 20 (distancia 20); desde 20, el más cercano es 10 (distancia 10); desde 10, el más cercano entre {85,95,70} es 70 (distancia 60); desde 70, el más cercano es 85 (distancia 15); desde 85 queda 95 (distancia 10). Orden: 50 → 40 → 20 → 10 → 70 → 85 → 95. Distancia recorrida: 10 + 20 + 10 + 60 + 15 + 10 = 125 tracks .
- c. LOOK, cabeza moviéndose primero hacia tracks más altos: desde 50, atiende en orden ascendente los que están por encima (70, 85, 95), luego invierte dirección y atiende en orden descendente los que quedan por debajo (40, 20, 10). Orden: 50 → 70 → 85 → 95 → 40 → 20 → 10. Distancia recorrida: (95−50) + (95−10) = 45 + 85 = 130 tracks . (Nótese que LOOK logra una distancia muy cercana a la óptima de SSTF, sin su riesgo de inanición.)

Respuesta 12 Un ejemplo de starvation con SSTF: suponga que la cabeza está en el track 50 y llegan continuamente, de forma alternada, solicitudes a los tracks 51 y 49, mientras una solicitud al track 200 permanece pendiente desde el principio. Como SSTF siempre elige la solicitud pendiente más cercana a la posición actual de la cabeza, y 51 o 49 siempre estarán más cerca que 200 mientras la cabeza se mantenga oscilando cerca del track 50, la solicitud al track 200 nunca llega a ser la más cercana y, por lo tanto, nunca se atiende mientras la secuencia de solicitudes cercanas continúe.

LOOK no sufre este problema porque, una vez que la cabeza comienza a moverse en una dirección (por ejemplo, hacia los tracks más altos), continúa moviéndose en esa dirección atendiendo todas las solicitudes pendientes a su paso hasta llegar a la solicitud pendiente más alta (o más baja, según la dirección), sin importar que lleguen nuevas solicitudes más cercanas a la posición original. Esto garantiza que, tarde o temprano, la cabeza llegue a cualquier track con una solicitud pendiente, porque el barrido cubre todo el rango de tracks del disco en cada pasada.

---

## Página 7

_(página gráfica: sin texto extraíble)_
