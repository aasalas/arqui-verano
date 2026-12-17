<!-- Fuente: docs/context/presentaciones/Semana_13/Presentacion_Multiprocesadores_Capitulo_12.pdf | Docling, ocr=True -->
# Presentacion_Multiprocesadores_Capitulo_12

## Página 1

Multiprocesadores: Más Allá de un Solo Núcleo

Basado en el Capítulo 12 de Schaum's Outline of Computer Architecture Por: Ronny García

<!-- figura -->

---

## Página 2

## Introducción a los Multiprocesadores

- Los sistemas multiprocesador utilizan más de un procesador para mejorar el rendimiento.
- – Permiten superar las limitaciones de rendimiento de un solo procesador.
- – El rendimiento se mide en términos de 'speedup' (aceleración).
- – Puntos clave de este capítulo:
- Speedup, arquitecturas, modelos de programación y coherencia.

---

## Página 3

## Speedup (Aceleración) y Rendimiento

- Speedup: La mejora de rendimiento de un sistema con N procesadores vs. uno solo.
- – Speedup Lineal Ideal: Un sistema con N procesadores es N veces más rápido.
- – Causas de un 'Speedup' menor a lineal:
- Comunicación entre procesadores (overhead).
- Sincronización.
- Balanceo de carga (distribución desigual del trabajo).
- – Speedup Super-lineal: Un sistema es más de N veces más rápido.
- Causa común: Aumento del tamaño total de la caché.

<!-- figura -->

---

## Página 4

## Arquitecturas de Multiprocesadores

- Los multiprocesadores se dividen por su organización de memoria.
- – Sistemas de Memoria Centralizada:
- Un solo sistema de memoria principal compartido por todos los procesadores.
- Ventaja: Fácil acceso a todos los datos. Desventaja: El ancho de banda de la memoria no escala.
- – Sistemas de Memoria Distribuida:
- Cada procesador tiene su propia memoria local.
- Ventaja: El ancho de banda de la memoria total escala con el número de procesadores.
- Desventaja: Comunicación más compleja entre procesadores. Problema de coherencia.

Fig. 12-2. Basic multiprocessor.

<!-- figura -->

---

## Página 5

Fig. 12-4.I Distributed-memory multiprocessor.

<!-- figura -->

---

## Página 6

## Modelos de Programación

- Dos paradigmas principales para la comunicación entre procesadores .
- – Memoria Compartida (Shared Memory):
- Comunicación implícita. Los procesadores leen y escriben en un espacio de direcciones único .
- Ventaja: Más fácil de programar (no requiere mensajes explícitos).
- – Paso de Mensajes (Message Passing):
- Comunicación explícita. Los procesadores envían y reciben datos a través de mensajes .
- Ventaja: Mayor control sobre la comunicación, lo que puede llevar a una mayor eficiencia .

Fig. 12-5. Message-passing.

<!-- figura -->

---

## Página 7

Fig. 12-7. Strong consistency model.

<!-- figura -->

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 8

## Coherencia de la Caché

- En sistemas de memoria compartida, es crucial que los datos sean coherentes .
- – Protocolos de Coherencia:
- Basados en invalidación: Un procesador que desea escribir un dato invalida todas las demás copias .
- Basados en actualización: Un procesador que escribe un dato envía la nueva copia a todos los demás procesadores .
- – Protocolo MESI: Un protocolo de invalidación común con cuatro estados para cada línea de caché: Modificado , Exclusivo , Compartido , Inválido .

Fig. 12-8. Invalidation-based cache-coherence protocol.

| Events                                             | Processor 1    | Processor 2    | Processor 3    |
|----------------------------------------------------|----------------|----------------|----------------|
| Start                                              | No Copy        | No Copy        | No Copy        |
| Processor 1 reads line                             | Read-Only Copy | No Copy        | No Copy        |
| Processor 2 reads line                             | Read-Only Copy | Read-Only Copy | No Copy        |
| Processor 3 writes line (other copies invalidated) | No Copy        | No Copy        | Writable Copy  |
| Processor 2 reads line                             | No Copy        | Read-Only Copy | Read-Only Copy |

---

## Página 9

Events

Fig. 12-9. Update-based cache-coherence protocol.

|                                                             | Processor1    | Processor 2   | Processor3    |
|-------------------------------------------------------------|---------------|---------------|---------------|
| Start                                                       | No Copy       | No Copy       | No Copy       |
| Processor 1 reads line                                      | Writable Copy | No Copy       | No Copy       |
| Processor2 reads line                                       | Writable Copy | Writable Copy | No Copy       |
| Processor3 writes line (updates sent to processors 1 and 2) | Writable Copy | Writable Copy | Writable Copy |
| Processor 2 reads line (seesvalue written by Processor 3)   | Writable Copy | Writable Copy | Writable Copy |

---

## Página 10

Fig. 12-11. Bus-based shared-memory system.

<!-- figura -->

---

## Página 11

Fig. 12-10. MESI protocol.

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 12

## MESIF

El problema con MESI: Cuando una caché necesita datos que están en estado Shared en varias otras cachés, todas esas cachés que comparten los datos podrían responder a la solicitud de lectura. Esto crea un tráfico de bus innecesario y contención, ya que solo se necesita una respuesta.

Para solucionar la ineficiencia de MESI, Intel desarrolló el protocolo MESIF, que añade un quinto estado:

- Forward (F): Este es un estado especializado de Shared. Si una línea de caché está presente en varias cachés, solo una de ellas estará en el estado Forward, mientras que las demás estarán en el estado Shared. La caché con la línea en estado F es la única designada para "reenviar" o responder a cualquier solicitud de esa línea de caché.

## Cómo MESIF mejora la eficiencia:

- Reducción del tráfico del bus: Al designar un único respondedor (el que está en estado F), se evita que múltiples cachés respondan · a la misma solicitud de lectura, lo que reduce significativamente el tráfico y la contención en el bus de interconexión.
- Rendimiento mejorado: Esta optimización conduce a una menor latencia para las lecturas de datos compartidos, lo que mejora el · rendimiento general del sistema, especialmente en sistemas con muchos núcleos donde los datos se comparten con frecuencia.

---

## Página 13

## MOESI

El protocolo MOESI, utilizado, por ejemplo, por AMD, introduce el estado Owned (Propio). Este estado indica que una línea de caché ha sido modificada (está "sucia"), pero también está siendo compartida por otras cachés.

- ¿Cómo funciona? En el protocolo MESI, si una caché tiene datos modificados (en estado Modified) y otra caché necesita leerlos, la primera caché debe primero escribir los datos en la memoria principal para luego compartirlos. Esto genera una latencia significativa. MOESI optimiza este escenario:
- – Cuando una caché con datos en estado Modified (M) recibe una solicitud de lectura de otra caché, puede enviar directamente los datos a la caché solicitante.
- – Su estado cambia de M a Owned (O), y la nueva caché recibe los datos en estado Shared (S) .
- – La caché en estado O se convierte en la "propietaria" de esa línea de datos. Es responsable de mantener la coherencia y, eventualmente, de escribir los datos de vuelta a la memoria principal. Mientras tanto, puede seguir proveyendo los datos modificados directamente a otras cachés que lo soliciten.
- Esto evita un viaje de ida y vuelta a la memoria principal, mejorando significativamente el rendimiento en cargas de trabajo donde los datos modificados se comparten con frecuencia entre los núcleos.

---

## Página 14

## Sincronización en Multiprocesadores

- Operaciones explícitas para coordinar a los procesadores.
- – Barreras (Barriers): Garantizan que todos los procesadores han llegado a un punto específico antes de continuar.
- – Bloqueos (Locks): Garantizan que solo un procesador a la vez pueda acceder a una sección de código o a un dato compartido.
- – Ambas operaciones son esenciales para el correcto funcionamiento de los programas paralelos.

---

## Página 15

## Resumen y Conclusiones

- Los multiprocesadores superan los límites de rendimiento de los sistemas de un solo procesador.
- – Conceptos Clave:
- El 'speedup' ideal es lineal, pero la comunicación y sincronización lo limitan.
- Memoria compartida vs. Paso de mensajes son los principales modelos de programación.
- Los protocolos de coherencia de caché (como MESI) son fundamentales para la consistencia de datos.
- La sincronización (barreras, bloqueos) es necesaria para la correcta ejecución de programas paralelos.
- – Los multiprocesadores son un área clave de la investigación en arquitectura de computadoras.

<!-- figura -->
