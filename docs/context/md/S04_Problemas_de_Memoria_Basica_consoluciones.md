<!-- Fuente: docs/context/presentaciones/Semana_4/Problemas_de_Memoria_Básica_consoluciones.pdf | Docling, ocr=True -->
# Problemas_de_Memoria_Básica_consoluciones

## Página 1

## Problemas de Memoria Básica

(Tomado del Capítulo 8 del libro: " Computer Architecture " de Nicholas Carter)

- 8.1 Latencia frente a Ancho de Banda (I) ¿Cuál es el ancho de banda de un sistema de memoria que transfiere 64 bitsde datos por solicitud, tiene una latencia de 25 ns por operación y un tiempo de precarga de 5 ns entre operaciones?
- 8.2 Latencia frente a Ancho de Banda (II) Si un sistema de memoria tiene un ancho de banda de 120,000,000 bytes/s, transfiere 2 bytes de datos por acceso y tiene un tiempo de precarga de 5 ns entre accesos, ¿cuál es la latencia del sistema de memoria? (Asuma que no hay segmentación y que el sistema no tiene múltiples bancos) .
- 8.3 Latencia frente a Ancho de Banda (III) Suponga que un sistema de memoria está construido con dispositivos que tienen una latencia de 10 ns y sin retraso de precarga. ¿Cuántos bancos necesita el sistema de memoria para proporcionar un ancho de banda máximo de al menos bytes/s, si cada banco transfiere 4 bytes por acceso?
- 8.4 Sistemas de Memoria en Bancos (I) Suponga que un sistema de memoria tiene cuatro bancos, cada uno con una latencia de 100 ns y está segmentado para permitir que 8 operaciones traslapen su ejecución. Si cada banco devuelve 4 bytes de datos en respuesta a una solicitud de memoria, ¿cuál es el rendimiento máximo (throughput) y el ancho de banda máximo de este sistema?
- 8.5 Ancho de Banda Máximo frente a Real (I) ¿Por qué es importante diferenciar entre el ancho de banda máximo (peak) de un sistema de memoria y el ancho de banda real alcanzado durante la ejecución de un programa?
- 8.6 Ancho de Banda Máximo frente a Real (II) Para este problema, asuma un sistema de memoria con dos bancos: uno almacena palabras de dirección par y otro palabras de dirección impar. Los bancos tienen conexiones independientes al procesador y este puede ejecutar hasta 2 operaciones de memoria en un ciclo determinado en orden. Asuma que la latencia de cada banco es de un ciclo de procesador y que el procesador siempre tiene 2 operaciones que desearía ejecutar.
- a. ¿Cuál es el rendimiento máximo del sistema (en operaciones por ciclo)?
- b. Si las direcciones de cada solicitud son aleatorias, ¿cuántas operaciones podrá ejecutar el procesador en promedio cada ciclo?
- c. Si cada banco devuelve 8 bytes por solicitud y los ciclos son de 10 ns, ¿cuál es el ancho de banda máximo y el promedio?
- 8.7 Jerarquías de Memoria (I) ¿Por qué los sistemas de memoria de las computadoras se construyen típicamente como jerarquías?
- 8.8 Jerarquías de Memoria (II) Suponga que la SRAM cuesta $25 por MB con acceso de 5 ns , la DRAM cuesta $1 por MB con acceso de 60 ns y el disco cuesta $10 por GB con acceso de 7 ms .

---

## Página 2

- a. Para un sistema con 256 KB de caché (SRAM), 128 MB de memoria principal (DRAM) y 1 GB de memoria virtual (disco), ¿cuál es el costo total y el costo por byte?
- b. Si la tasa de acierto (hit rate) en cada nivel es del 80% (excepto el último), ¿cuál es el tiempo de acceso promedio?
- c. ¿Cuál es el tiempo de acceso promedio si la tasa de acierto es del 90%?
- d. ¿Y si la tasa de acierto es del 99%?
- 8.9 Jerarquías de Memoria (III) En una jerarquía de dos niveles, si el nivel superior tiene un acceso de 8 ns y el inferior de 60 ns, ¿qué tasa de acierto se requiere en el nivel superior para un tiempo de acceso promedio de 10 ns?
- 8.10 Jerarquías de Memoria (IV) Un sistema de dos niveles tiene un tiempo de acceso promedio de 12 ns. El nivel superior tiene una tasa de acierto del 90% y un acceso de 5 ns . ¿Cuál es el tiempo de acceso del nivel inferior?
- 8.11 Inclusión Explique por qué mantener la inclusión entre diferentes niveles de la jerarquía de memoria facilita la implementación de jerarquías de escritura diferida (write-back).
- 8.12 Tasas de Acierto y Fallo En una jerarquía, ¿cuáles son las tasas de acierto y fallo en la caché y la memoria principal si se ejecutan 1,000,000 de referencias, de las cuales 945,000 aciertan en la caché y 45,000 aciertan en la memoria principal?
- 8.13 SRAM frente a DRAM (I) ¿Por qué las DRAM generalmente tienen capacidades mucho mayores que las SRAMconstruidas con la misma tecnología de fabricación?
- 8.14 SRAM frente a DRAM (II) Indique cuál tecnología es más apropiada para:
- a. Un sistema donde el rendimiento es el objetivo más importante.
- b. Un diseño donde el costo es el factor más importante.
- c. Un diseño donde los datos deben almacenarse por largos períodos sin acción del procesador.
- 8.15 Ancho de Banda de DRAM Una DRAM tiene un retardo RAS -CAS de 45 ns, un retardo CAS -datos de 35 ns y requiere una precarga de 20 ns . Si no soporta modo de página y devuelve 4 bits por referencia, calcule su latencia, rendimiento y ancho de banda.
- 8.16 Refresco de DRAM Si una DRAM tiene 1024 filas y un tiempo de refresco de 8 ms, ¿con qué frecuencia promedio debe realizarse un refresco de fila? ¿Qué fracción del tiempo se dedica a refrescos si cada uno tarda 100 ns?
- 8.17 Modo de Página En una memoria con DRAM de modo de página (retardo RASCAS y CAS-datos de 50 ns cada uno), la memoria devuelve 1 palabra por solicitud. Si la caché tiene bloques de 16 palabras, ¿qué fracción de solicitudes usará el modo de página y cuál será la reducción de tiempo para transferir un bloque?

---

## Página 3

## Soluciones:

## 8.1 Solución:

- Dada la latencia de 25 ns y el tiempo de precarga de 5 ns, se puede iniciar una referencia cada 30 ns.
- Cada referencia obtiene 64 bits (8 bytes).
- Ancho de banda = 8 bytes / 30 ns = 2.7 * 10^8 bytes/s.

## 8.2 Solución:

- Para un ancho de banda de 120,000,000 bytes/s a 2 bytes/acceso, el rendimiento debe ser de 60,000,000 accesos/s, o uno cada 16.7 ns.
- Como el tiempo entre accesos es la suma de la latencia y la precarga, la latencia debe ser: 16.7 ns -5 ns = 11.7 ns.

## 8.3 Solución:

- Un solo banco tiene un ancho de banda de: 4 bytes / 10 ns = 4 * 10^8 bytes/s.
- Bancos necesarios = (1.5 * 10^10) / (4 * 10^8) = 37.5.
- Por lo tanto, se requieren 38 bancos (redondeado al entero superior).

## 8.4 Solución:

- Rendimiento de cada banco = 1 operación / (100 ns / 8) = 1 operación / 12.5 ns = 80,000,000 operaciones/s.
- Rendimiento total = 4 * 80,000,000 = 320,000,000 operaciones/s.
- Ancho de banda máximo = 320,000,000 * 4 bytes = 1,280,000,000 bytes/s.

## 8.5 Solución:

- El ancho de banda máximo asume que las operaciones están perfectamente distribuidas, evitando conflictos de bancos y de bus, y que siempre hay solicitudes esperando.
- En la práctica, ocurren conflictos y periodos de inactividad, por lo que el ancho de banda real suele ser significativamente menor que el pico.

---

## Página 4

## 8.6 Solución:

- a. Cada banco maneja una operación por ciclo, por lo que el pico es 2 operaciones/ciclo.
- b. El procesador siempre puede ejecutar al menos una solicitud; el 50% de las veces la segunda solicitud irá al mismo banco y deberá esperar, por lo que el promedio es 1.5 operaciones por ciclo.
- c. Ancho de banda máximo = 2 * 800,000,000 = 1,600,000,000 bytes/s.
- Ancho de banda promedio = 1.5 * 800,000,000 = 1,200,000,000 bytes/s.

## 8.7 Solución:

- Cuanto más rápida es una tecnología de memoria, más tiende a costar por bit de almacenamiento.
- La jerarquía permite ofrecer gran capacidad, tiempo de acceso promedio rápido y bajo costo al mantener los datos usados frecuentemente en los niveles superiores más rápidos.

## 8.8 Solución:

- a. Costo SRAM: 0.25 MB * $25 = $6.25.
- Costo DRAM: 128 MB * $1 = $128.
- Costo Disco: $10.
- Total: $144.25.
- Costo por byte = $144.25 / 1,208,221,696 bytes = 1.19 * 10^-7 $/byte.
- b. Promedio (80% hit): (0.80 * 5 ns) + 0.20 * (0.80 * 60 ns + 0.20 * 7 ms) = 280,013.6 ns.
- c. Promedio (90% hit): 70,009.9 ns.

---

## Página 5

- d. Promedio (99% hit): 705.5 ns.

## 8.9 Solución:

- 10 ns = (tasa de acierto * 8 ns) + ((1 - tasa de acierto) * 60 ns).
- Resolviendo para la tasa de acierto, se requiere un 96.2%.

## 8.10 Solución:

- 12 ns = (0.90 * 5 ns) + (0.10 * Tiempo de fallo).
- Resolviendo para Tiempo de fallo, el acceso al nivel inferior es de 75 ns.

## 8.11 Solución:

- Mantener la inclusión garantiza que cuando se expulsa un bloque modificado de un nivel, siempre habrá espacio en el nivel inferior para escribir esos datos, ya que el bloque ya está presente allí.

## 8.12 Solución:

- Caché: 945,000 / 1,000,000 = 94.5% de aciertos y 5.5% de fallos.
- Memoria Principal: De las 55,000 referencias que llegan, aciertan 45,000, lo que da: 45,000 / 55,000 = 81.8% de aciertos y 18.2% de fallos.

## 8.13 Solución:

- Las celdas DRAM solo requieren un transistor y un condensador, mientras que las SRAM típicamente requieren seis transistores.
- Esto hace que las celdas DRAM sean mucho más pequeñas, permitiendo mayor capacidad en el mismo espacio de chip.

## 8.14 Solución:

- a. SRAM (latencia más baja).
- b. DRAM (menor costo por bit).
- c. SRAM (la DRAM pierde su carga con el tiempo y requiere refrescos).

## 8.15 Solución:

---

## Página 6

- Latencia = 45 ns (RAS-CAS) + 35 ns (CAS-datos) = 80 ns.
- Rendimiento = 1 operación / (80 ns + 20 ns precarga) = 10,000,000 operaciones/s.
- Ancho de banda = 10,000,000 operaciones/s * 4 bits = 40,000,000 bits/s = 5,000,000 bytes/s.

## 8.16 Solución:

- Frecuencia: 1024 refrescos cada 8 ms = 1 refresco cada 7.8 microsegundos en promedio.
- Fracción de tiempo = 100 ns / 7.8 microsegundos = 1.28%.

## 8.17 Solución:

- Cada bloque requiere 16 solicitudes; la primera no usa modo página, pero las siguientes 15 sí, por lo que la fracción es: 15 / 16 = 93.8%.
- Tiempo con modo página: 100 ns + (15 * 50 ns) = 850 ns.
- Sin modo página: 16 * 100 ns = 1600 ns.

Reducción de tiempo = 47%.
