<!-- Fuente: docs/context/presentaciones/Semana_11/Capítulo_11_Sistemas_de_E_S_(I_O).pdf | Docling, ocr=True -->
# Capítulo_11_Sistemas_de_E_S_(I_O)

## Página 1

ARQUITECTURA DE COMPUTADORAS

## Capítulo 11
id p
Sistemas de E/S

Buses, interrupciones, memoria mapeada, DMA y discos: cómo el procesador se comunica con el mundo exterior

Basado en Schaum's Outline of Computer Architecture — N. Carter

<!-- figura -->

---

## Página 2

## 11.1 OBJETIVOS DEL CAPÍTULO

## Al terminar, usted podrá...

<!-- figura -->

## Buses de E/S

Explicar cómo los buses de E/S conectan dispositivos al procesador y cómo se arbitra su acceso.

<!-- figura -->

## E/S mapeada a memoria

Discutir y razonar sobre memory-mapped I/O como mecanismo de control de dispositivos.

<!-- figura -->

## Interrupciones vs. polling

Comparar interrupciones y sondeo (polling) como mecanismos para atender eventos asíncronos.

<!-- figura -->

## Discos duros

Conocer la organización física de los discos y los algoritmos usados para planificar sus solicitudes.

---

## Página 3

## 11.2 INTRODUCCIÓN

## El tercer componente del sistema

Hasta ahora el curso se ha concentrado en el procesador y la memoria. Los dispositivos de entrada/salida (E/S) son el tercer componente: comunican el sistema con el exterior y almacenan datos de forma permanente.

Los arquitectos suelen priorizar primero el procesador, luego la memoria y, al final, la E/S — en parte porque los benchmarks clásicos casi no la ejercitan.

<!-- figura -->

## PERO IMPORTA — Y MUCHO

Sistemas de procesamiento de transacciones (reservas aéreas, tarjetas de crédito, banca) dependen críticamente del rendimiento de E/S: cada transacción debe escribirse en disco antes de confirmarse.

Dejar los resultados solo en memoria hace al sistema vulnerable a fallas de energía o caídas del sistema.

El capítulo cubre dos partes: las tecnologías de interfaz (buses, interrupciones, polling, E/S mapeada) y una revisión de los discos duros como dispositivo de E/S por excelencia.

---

## Página 4

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 5

## 11.3.1 ACCEDIENDO AL BUS DE E/S

## Arbitración y tiempo de operación

Cada protocolo de bus define una política de arbitraje para decidir qué dispositivo accede cuando varios lo solicitan a la vez.

## Ejemplo: protocolo SCSI

Cada dispositivo tiene un SCSI ID; ante un conflicto, gana el ID más alto.

## Starvation (inanición)

Un dispositivo de ID alto puede acaparar el bus e impedir que uno de ID bajo lo use nunca. Las políticas justas dan prioridad a quien lleva más tiempo esperando.

Tiempo total de una operación

t = t\_solicitud + t\_arbitraje + t\_finalización

## Ejemplo resuelto

Solicitud = 5 ns · Arbitraje = 5 ns · Finalización promedio = 7.5 ns

Tiempo promedio por operación = 17.5 ns → el bus admite más de 50 millones de operaciones/seg .

---

## Página 6

## 11.4 INTERRUPCIONES

## Atendiendo eventos asíncronos

Muchos dispositivos generan eventos asíncronos — que el procesador no puede predecir ni controlar — pero a los que debe responder con rapidez (p. ej., una pulsación de teclado).

Las interrupciones permiten que un dispositivo solicite que el procesador detenga lo que hace y ejecute software para atender la petición, como una llamada a procedimiento iniciada por el dispositivo.

También se usan para operaciones largas: mientras un disco tarda ~10 ms (millones de ciclos) en responder, el procesador ejecuta otro programa y es interrumpido cuando el disco termina.

<!-- figura -->

---

## Página 7

## 11.4.1 – 11.4.3

## Vector de interrupciones, prioridades y polling

## Vector de interrupciones

| Word 0    | Word 1    | Word 2    | Word 3    |
|-----------|-----------|-----------|-----------|
| Handler 0 | Handler 1 | Handler 2 | Handler 3 |

Un arreglo de memoria con la dirección del manejador (handler) de cada interrupción. El SO debe cargarlo antes de habilitar los dispositivos.

## Prioridades (11.4.2)

Si varias interrupciones llegan a la vez, se atiende primero la de mayor prioridad. Riesgo: inanición de las de baja prioridad; solución: bajar la prioridad tras atenderlas.

## Polling vs. interrupciones (11.4.3)

| Criterio        | Polling                                 | Interrupciones                                 |
|-----------------|-----------------------------------------|------------------------------------------------|
| Overhead        | Consume ciclos aunque no  haya petición | Solo al ocurrir el evento                      |
| Complejidad SW  | El SO debe programar el  sondeo         | Más simple de usar                             |
| Mejor cuando... | El procesador no tiene otra  tarea      | Hay trabajo útil que hacer  mientras se espera |

## Ejemplo del texto

Para un retardo promedio de 1 ms con sondeos de 10,000 ciclos a 500 MHz, el sondeo consume 1/100 de los ciclos del procesador.

La mayoría de SO usan una interrupción de temporizador (timer interrupt) para implementar multiprogramación.

---

## Página 8

## 11.5 E/S MAPEADA A MEMORIA

## Memory-Mapped I/O

Los registros de control de cada dispositivo aparecen ante el programador como direcciones de memoria. Al leer o escribir esas direcciones, el hardware traduce la operación a una transacción sobre el bus de E/S.

## Ejemplo resuelto

Si el bloque del dispositivo en el interrupt 4 inicia en 0x2800 y el registro "sector" está en el offset 0xc, su dirección es 0x2800 + 0xc = 0x280c .

Permite al procesador soportar muchos dispositivos sin conocerlos de antemano: el fabricante solo debe escribir un device driver .

## Registros de control de un disco (Fig. 11-3)

<!-- figura -->

| Dirección   | Registro      |
|-------------|---------------|
| Base + 0    | Command       |
| Base + 4    | Platter       |
| Base + 8    | Track         |
| Base + 12   | Sector        |
| Base + 16   | Start Address |
| Base + 20   | Size          |

Los campos start address y size habilitan las transferencias por DMA (sección 11.6).

---

## Página 9

## 11.6 DIRECT MEMORY ACCESS

## DMA: el dispositivo accede solo a la memoria

Sin DMA, el procesador debe ejecutar un load/store por cada palabra transferida — si el bus de E/S se acerca al 100% de utilización, el procesador queda ocupado todo el tiempo copiando datos.

<!-- figura -->

El costo del DMA: el dispositivo y el procesador comparten el ancho de banda de memoria mientras dura la transferencia.

---

## Página 10

## 11.7 I/O DEVICES

## Tres categorías de dispositivos de E/S

<!-- figura -->

## Entrada desde humanos

Teclados, mouse. Bajo ancho de banda requerido, pero necesitan tiempo de respuesta rápido .

Ej.: 60 ppm ≈ solo 5 caracteres/s — trivial en bandwidth, pero el usuario nota cualquier retraso.

Entender las necesidades de cada tipo de dispositivo es clave para obtener buen rendimiento global del sistema — y motiva la siguiente sección, dedicada al disco duro.

<!-- figura -->

## Salida hacia humanos

Tarjetas de video, impresoras, tarjetas de sonido. Requieren mucho ancho de banda de salida, poco de entrada.

<!-- figura -->

## Interacción con otras máquinas

Discos, CD-ROM, interfaces de red. Necesitan alto ancho de banda en ambas direcciones y bajo tiempo de respuesta.

---

## Página 11

## 11.8 – 11.8.1 DISK SYSTEMS

## Organización física del disco duro

<!-- figura -->

## Discos antiguos

Mismo número de sectores por track en todo el disco → más fácil de controlar, pero desperdicia capacidad: los tracks externos (más largos) se escriben con menos densidad para igualar a los internos.

## Discos modernos: zonas

Mantienen la densidad de bits casi constante y varían el número de sectores por track. En la práctica, el disco se divide en zonas de tracks contiguos, cada zona con su propio número de sectores — un buen compromiso entre capacidad y complejidad.

---

## Página 12

## 11.8.2 REQUEST SCHEDULING

## Algoritmos de planificación de disco

| Algoritmo                      | Cómo funciona                                                                                                               | Ventaja / desventaja                                                                                               |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| •  FCFS (First-Come-First Serve):                                | Atiende las solicitudes en el orden en que llegaron                                                                         | Fácil de implementar, pero puede requerir mucho  movimiento de la cabeza (mayor seek time promedio)                |
| •  SSTF (Shortest-Seek-Time First):                                | Siempre atiende la solicitud del track más cercano a la posición  actual                                                    | Reduce mucho el seek time promedio, pero puede causar  starvation de solicitudes lejanas                           |
| •  LOOK(Elevator  Scheduling): | La cabeza se mueve en una dirección atendiendo todo a su  paso; al llegar al extremo, invierte dirección (como un elevador) | Buen compromiso: mejor que FCFS y sin inanición, porque  nunca se aleja indefinidamente de una solicitud pendiente |

## Secuencia de ejemplo del texto

Solicitudes a tracks 12, 47, 55, 38, 102, cabeza iniciando en el track 75 .

FCFS recorre en el orden dado (más movimiento); SSTF salta siempre al más cercano; LOOK barre en una dirección consistente.

## En la práctica

Los sistemas reales usan SSTF o LOOK (con variantes). LOOK es preferible cuando se espera una alta carga sobre el disco, ya que el riesgo de inanición de SSTF crece junto con la fracción de tiempo que el disco está ocupado.

---

## Página 13

## 11.9 SUMMARY

## Mapa completo del capítulo

## Buses de E/S

Interfaz compartida y flexible; ancho de banda limitado por diseño; la arbitración decide quién usa el bus.

## E/S mapeada a memoria

Los registros de control se acceden como direcciones de memoria normales, vía loads y stores.

## Dispositivos de E/S

Entrada humana, salida humana y comunicación entre máquinas — cada una con necesidades de ancho de banda y latencia distintas.

## Interrupciones vs. polling

Las interrupciones evitan el overhead de sondeo constante; el polling es mejor solo si el procesador no tiene nada más que hacer.

## DMA

El dispositivo transfiere bloques directamente a memoria, liberando al procesador de copiar dato por dato.

## Discos: organización y planificación

Platters, tracks y sectores; tiempo de acceso = seek + latencia rotacional + transferencia; FCFS, SSTF y LOOK equilibran rendimiento y equidad.

---

## Página 14

<!-- figura -->

_(página gráfica: sin texto extraíble)_
