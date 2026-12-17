<!-- Fuente: docs/context/presentaciones/Semana_14/Problemas.pdf | Docling, ocr=True -->
# Problemas

## Página 1

## Capítulo 2: Problemas y Respuestas

## Problema 2.1

En un sistema con n CPUs, ¿cuál es el número máximo de procesos que pueden estar en los estados listo, en ejecución y bloqueado?

## Respuesta:

No hay límite para el número de procesos que pueden estar en los estados listo y bloqueado2 . Como máximo, n procesos pueden estar en el estado de ejecución, ya que un proceso en estado de ejecución debe estar asignado a una CPU, y solo hay n CPUs.

## Problema 2.2

En un sistema con n CPUs, ¿cuál es el número mínimo de procesos que pueden estar en los estados listo, en ejecución y bloqueado?

## Respuesta:

Puede haber cero procesos en cualquiera de los tres estados5 . Es posible que todos los procesos estén bloqueados esperando operaciones de E/S, sin dejar procesos en los estados listo y en ejecución6 . Todos los procesos pueden estar en el estado listo o en ejecución, sin dejar procesos bloqueados.

## Problema 2.3

¿Cuál es la principal ventaja de la multiprogramación?

## Respuesta:

Aumenta la utilización de la CPU. Mientras un proceso está bloqueado, esperando que se complete una E/S, la CPU puede ejecutar otro proceso.

## Problema 2.4

¿Cuál es la principal desventaja de un exceso de multiprogramación?

## Respuesta:

La sobrecarga asociada con la gestión de demasiados procesos puede degradar el rendimiento. En particular, los sistemas que utilizan intercambio (swapping) pueden tener recursos de memoria insuficientes para manejar todos los procesos, lo que lleva a una condición conocida como hiperpaginación (thrashing).

---

## Página 2

## Problema 2.5

El porcentaje de espera de E/S, ω, de un proceso es el porcentaje de tiempo que el proceso espera a que se complete la E/S cuando se ejecuta en un entorno monoprogramado. En un sistema que utiliza planificación round-robin con n procesos, todos con el mismo porcentaje de espera de E/S, ¿qué porcentaje del tiempo estará la CPU inactiva (en términos de ω)? Respuesta: Si el porcentaje de espera de E/S es ω, la probabilidad en cualquier instante de que un proceso esté esperando también es ω (si un proceso pasa el 65% de su tiempo esperando primera vista, parece que si hay n procesos, la probabilidad de que todos estén esperando por E/S es ωⁿ. Pero esto solo es cierto si hubiera un procesador disponible para cada proceso. La solución en un sistema con una sola CPU es un poco más complicada. Sea µdt la probabilidad de que una

por E/S, la probabilidad de que esté esperando por E/S en cualquier instante es del 65%). A En cualquier momento, el sistema puede tener entre 0 y n procesos esperando por E/S. Sea Sᵢ el estado donde i procesos están esperando por E/S. Sea Pᵢ la probabilidad de que el sistema esté en el estado Sᵢ. Sea λdt la probabilidad de que un proceso en ejecución emita una solicitud de E/S en el siguiente instante de tiempo18 . solicitud de E/S emitida previamente se complete en el siguiente instante de tiempo. La probabilidad de que mientras esté en el estado Sᵢ, el sistema pase al estado Sᵢ ₁ es la ₊ ₊ misma que la probabilidad, λdt, de que el proceso en ejecución emita una solicitud de E/S. La probabilidad de que mientras esté en el estado Sᵢ el sistema pase al estado Sᵢ es la misma que la probabilidad, iµdt, de que cualquiera de las i solicitudes de E/S se complete. Si se observan las transiciones entre estados a lo largo del tiempo, el número de transiciones Sᵢ → Sᵢ ₁ debe coincidir con el número de transiciones Sᵢ ₁ → Sᵢ22. Por lo tanto, la ₊ ₊ ₊ ₊ probabilidad de que ocurra cualquiera de las transiciones debe ser la misma, lo que resulta en la ecuación: λdtPᵢ = (i+1)µdtPᵢ ₁ 23 ₊ ₊ En general: Pᵢ = (1/i!)(λ/µ)P₀ 24 ⁱ ⁱ

Sustituyendo y resolviendo para P (la probabilidad de que la CPU esté inactiva) en términos ₙ de ω, se obtiene:

```
P = ((ω/(1-ω))ⁿ) / (n! * Σ(i=1 hasta n) (1/i!) * (ω/(1-ω)) ) ₙ ⁱ
```

## Problema 2.6

Para cada una de las siguientes transiciones entre estados de proceso, indique si la

transición es posible. Si es posible, dé un ejemplo de algo que la causaría.

```
(a) Ejecución → Listo
```

---

## Página 3

(b) Ejecución → Bloqueado (c) Ejecución → Bloqueado-Suspendido

- (d) Bloqueado → Ejecución
- (e) Ejecución → Terminado

## Respuesta:

- (a) Posible, cuando el cuanto de tiempo de un proceso expira25.
- (b) Posible, cuando un proceso emite una solicitud de E/S26.
- (c) No es posible, aunque el proceso podría primero pasar al estado bloqueado y luego al estado bloqueado-suspendido27.
- (d) No es posible, aunque el proceso podría primero pasar al estado listo y luego al estado de ejecución28.
- (e) Posible, cuando un proceso se termina a sí mismo29.

## Problema 2.7

Dado un sistema con n procesos, ¿de cuántas maneras posibles se pueden planificar esos procesos? 30

## Respuesta:

Este es un problema de combinatoria sobre cuántas maneras se pueden ordenar n objetos31. Al seleccionar el primer objeto, se tienen n opciones posibles. Para el segundo objeto, n-132 . El número total de posibilidades se calcula multiplicando todas las posibilidades en cada punto, lo que da como resultado n!33 .

## Problema 2.8

En un sistema que utiliza planificación round-robin, ¿cuál sería el efecto de incluir un proceso dos veces en la lista de procesos? 34

## Respuesta:

En round-robin, a todos los procesos listos se les da igual acceso a la CPU35. El tiempo de CPU se divide equitativamente entre los procesos. Si un proceso estuviera listado dos veces, se le otorgaría el doble del tiempo de CPU que a los otros procesos36 .

## Problema 2.9

Para los procesos listados en la Tabla 2-2, dibuje un gráfico que ilustre su ejecución usando:

- (a) Primero en Llegar, Primero en Servir (First-Come First-Served)

---

## Página 4

(b) Trabajo más Corto Primero (Shortest Job First) (c) Tiempo Restante más Corto (Shortest Remaining Time) (d) Round Robin (cuanto = 2) (e) Round Robin (cuanto = 1) Tabla 2-2 Datos de Planificación de Procesos. | Proceso | Tiempo de Llegada | Tiempo de Procesamiento | | :--- | :--- | :--- | | A | 0.000 | 3 | | B | 1.001 | 6 | | C | 4.001 | 4 | | D | 6.001 | 2 |

## Respuesta:

## (a) Primero en Llegar, Primero en Servir

| A (3) | B (6) | C (4) | D (2) | 0 3 9 13 15

Los procesos se ejecutan en el orden en que son recibidos37 .

## (b) Trabajo más Corto Primero

| A (3) | B (6) | D (2) | C (4) | 0 3 9 11 15 El proceso A comienza a ejecutarse; es la única opción en el tiempo 0. En el tiempo 3, B es el único proceso en la cola. En el tiempo 9 cuando B finaliza, se ejecuta el proceso D porque es más corto que el proceso C38 . (c) Tiempo Restante más Corto (del documento de origen, esto es de la Tabla 2-1, pero aplicado a la Tabla 2-2) La respuesta en el documento de origen para el problema 2.9 (c) en la página 41 parece

corresponder a la Tabla 2-1, no a la Tabla 2-2. Aplicando la lógica SRT a la Tabla 2-2:

- 0.000: A llega y se ejecuta.
- 1.001: B llega. A (restante 1.999) es más corto que B (6). A continúa.
- 3.000: A termina. B es el único en la cola, se ejecuta.
- 4.001: C llega. B (restante 4.999) es más largo que C (4). C preempta a B y se ejecuta.
- 6.001: D llega. C (restante 1.999) es más corto que D (2). C continúa.
- 8.001: C termina. Se elige entre B (restante 4.999) y D (2). D es más corto, se ejecuta.

---

## Página 5

- 10.001: D termina. B es el único que queda, se ejecuta hasta terminar.

| A (3) | C (4) | D (2) | B (4.999) |

```
0 3 4.001 8.001 10.001 15
```

(Nota: Hay una preempción de C sobre B en 4.001)

- (d) Round Robin (cuanto = 2)

| A(2) | B(2) | A(1) | B(2) | C(2) | D(2) | B(2) | C(2) |

```
0 2 4 5 7 9 11 13 15
```

Cuando expira el primer cuanto de tiempo de A, se ejecuta B. En el tiempo 4, se reinicia A y B vuelve a la cola de listos. En el tiempo 5, A termina y se ejecuta B. A partir del tiempo 7, los procesos C, D, B y C se ejecutan en secuencia39 .

## (e) Round Robin (cuanto = 1)

```
| A | B | A | B | A | C | B | D | C | B | D | C | B | C | B | 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
```

Desde el tiempo 7 en adelante, la ejecución cicla a través de los procesos C, D y B40 .

## Problema 2.10

Para los procesos listados en la Tabla 2-2, ¿cuál es el tiempo de retorno promedio (redondeado al centésimo más cercano) usando: (a) Primero en Llegar, Primero en Servir, (b) Trabajo más Corto Primero, (c) Tiempo Restante más Corto, (d) Round Robin (cuanto=2), (e) Round Robin (cuanto=1)? 41

## Respuesta:

El tiempo de retorno se calcula restando el tiempo en que el proceso entró al sistema del tiempo en que terminó42.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- (c) ((3-0) + (15-1.001) + (8.001-4.001) + (10.001-6.001)) / 4 = 6.25 (usando el gráfico SRT corregido)

<!-- formula-not-decoded -->

- (e) ((3-0) + (15-1.001) + (14-4.001) + (11-6.001)) / 4 = 8.00 (El cálculo en el PDF da 8.50, pero parece haber un error en sus tiempos de finalización)

## Problema 2.11

Para los procesos listados en la Tabla 2-2, ¿cuál es el tiempo de espera (redondeado al centésimo más cercano) para cada proceso usando: (a) Primero en Llegar, Primero en Servir,

(b) Trabajo más Corto Primero, (c) Tiempo Restante más Corto, (d) Round Robin (cuanto=2),

- (e) Round Robin (cuanto=1)? 43

---

## Página 6

## Respuesta:

El tiempo de espera se puede calcular restando el tiempo de ejecución de un proceso de su tiempo de retorno44.

- (a) A: 0, B: 2, C: 5, D: 7
- (b) A: 0, B: 2, C: 7, D: 3
- (c) A: 0, B: 8, C: 0, D: 2
- (d) A: 2, B: 6, C: 7, D: 3
- (e) A: 1, B: 8, C: 6, D: 4

## Problema 2.12

Para los procesos listados en la Tabla 2-2, ¿cuál es el rendimiento promedio usando: (a) Primero en Llegar, Primero en Servir, (b) Trabajo más Corto Primero, (c) Tiempo Restante más Corto, (d) Round Robin (cuanto=2), (e) Round Robin (cuanto=1)? 45

## Respuesta:

La respuesta es la misma para todos los casos. Cada algoritmo completó 4 trabajos en 15 unidades de tiempo o 3.75 unidades de tiempo por trabajo46 .

## Problema 2.13

Para los procesos listados en la Tabla 2-3, dibuje un gráfico que ilustre su ejecución usando planificación por prioridad. Un número de prioridad mayor tiene mayor prioridad.

- (a) Apropiativa (Preemptive) (b) No Apropiativa (Nonpreemptive) 47

Tabla 2-3 Datos de Planificación de Procesos.

| Proceso | Tiempo de Llegada | Ráfaga | Prioridad |

```
| :--- | :--- | :--- |:--- | | A | 0.0000 | 4 | 3 | | B | 1.0001 | 3 | 4 | | C | 2.0001 | 3 | 6 | | D | 3.0001 | 5 | 5 |
```

## Respuesta:

## (a) Apropiativa

```
|A(1)|B(1)| C (3) | D (5) | B (2) | A (3) | 0 1 2 5 10 12 15
```

---

## Página 7

El proceso A se ejecuta hasta que llega el proceso B. El proceso B se apropia de A y se ejecuta hasta que es apropiado por C. Después de que C termina, se ejecuta D. Después de D, se ejecutan los procesos de menor prioridad B y A48 .

## (b) No Apropiativa

```
| A (4) | C (3) | D (5) | B (3) | 0 4 7 12 15
```

El proceso A se ejecuta hasta completarse. Cuando termina, los otros tres procesos están esperando para ejecutarse. Se ejecutan en el orden de su prioridad: C, D y B49 .

## Problema 2.14

Para los procesos listados en la Tabla 2-3, ¿cuál es el tiempo de retorno (redondeado al centésimo más cercano) para cada proceso? (a) Apropiativa (b) No Apropiativa 50

## Respuesta:

(a) A: 15, B: 11, C: 3, D: 7

(b) A: 4, B: 14, C: 5, D: 9

## Problema 2.15

Para los procesos listados en la Tabla 2-3, ¿cuál es el rendimiento promedio? (a) Apropiativa (b) No Apropiativa 51

## Respuesta:

La respuesta es la misma para todos los casos. Cada algoritmo completó 4 trabajos en 15 unidades de tiempo o 3.75 unidades de tiempo por trabajo52 .

## Problema 2.16

En un sistema que utiliza colas de retroalimentación multinivel, un proceso totalmente ligado a la CPU requiere 40 segundos para ejecutarse. Si la primera cola utiliza un cuanto de tiempo de 2 y en cada nivel el cuanto de tiempo aumenta en 5 unidades de tiempo, ¿cuántas veces será interrumpido el trabajo y en qué cola estará cuando termine? 53

## Respuesta:

El proceso será interrumpido en el tiempo 2 en la primera cola (cuanto=2), en el tiempo 2+7=9 en la segunda cola (cuanto=7), en el tiempo 9+12=21 en la tercera cola (cuanto=12), en el tiempo 21+17=38 en la cuarta cola (cuanto=17), y estará ejecutándose en la quinta cola (cuanto=22) cuando termine en el tiempo 40. Hubo cuatro interrupciones54 .

---

## Página 8

En un sistema Unix, la llamada al sistema nice permite aumentar o disminuir el valor de prioridad asociado a un proceso. Un usuario observa que después de aumentar el valor de prioridad de su proceso, parece ejecutarse más lento. ¿Por qué? 55

## Respuesta:

En Unix, un valor de prioridad de proceso alto resulta en una prioridad de selección más baja. Para aumentar la prioridad de un proceso, se debe disminuir su valor de prioridad56 .

## Problema 2.18

¿Es un algoritmo de planificación no apropiativo una buena opción para un sistema interactivo? Brevemente, ¿por qué? 57

## Respuesta:

No. Una vez que un proceso obtiene el control de la CPU, lo retiene hasta que se bloquea o termina58. Un proceso podría ejecutarse durante un período prolongado sin hacer ninguna de las dos cosas. Otros procesos en el sistema no podrían ejecutarse, produciendo un tiempo de respuesta inaceptable59 .

## Problema 2.19

Un sistema utiliza el siguiente algoritmo de planificación por prioridad apropiativa (los procesos con números de prioridad más grandes tienen mayor prioridad). Los procesos entran al sistema con una prioridad de 0. Mientras esperan en la cola de listos, la prioridad de un proceso cambia a una tasa α. Mientras se ejecuta, la prioridad de un proceso cambia a una tasa β. (a) ¿Qué algoritmo resulta de β &gt; α &gt; 0? (b) ¿Qué algoritmo resulta de α &lt; β &lt; 0? 60

## Respuesta:

(a) Mientras está en el estado listo, la prioridad de un proceso aumenta. Por lo tanto, el proceso que ha estado más tiempo en el estado listo tendrá la prioridad más alta61. El proceso que se está ejecutando aumenta su prioridad a una tasa más rápida que cualquier proceso en el estado listo62. Por lo tanto, ningún proceso en el estado listo se apropiará de un proceso en ejecución63. Se ejecuta hasta terminar, el proceso que ha estado más tiempo en el estado listo es el primero en llegar, primero en servir (First-Come First-Served)64. (b) Tan pronto como un proceso entra al sistema, su prioridad comienza a disminuir. Un nuevo proceso tendrá la prioridad más alta y se pondrá en ejecución inmediatamente65. Cuando un proceso en ejecución termina, el proceso que ha estado en la cola de listos por el menor tiempo tendrá la prioridad más alta66. El algoritmo es Último en Entrar, Primero en Salir (Last-In First-Out)67.

---

## Página 9

## Problema 2.20

Dado un sistema que utiliza el algoritmo de trabajo más corto primero para la planificación a corto plazo y un promedio exponencial con α=0.5, ¿cuál sería el próximo tiempo de ráfaga esperado para un proceso con tiempos de ráfaga de 5, 8, 3 y 5, y un valor inicial para e₁ de 10? 68

## Respuesta:

e₁ = 10

$$e₂ = 0.5 * 5 + 0.5 * 10 = 7.5$$

e₃ = 0.5 * 8 + 0.5 * 7.5 = 7.75

e₄ = 0.5 * 3 + 0.5 * 7.75 = 5.375

e₅ = 0.5 * 5 + 0.5 * 5.375 = 5.1875

## Problema 2.21

¿De qué manera la planificación de trabajo más corto primero es solo una forma particular de planificación por prioridad? 69

## Respuesta:

El trabajo más corto primero es una planificación por prioridad donde el tiempo de procesamiento esperado es el número de prioridad. En este caso, el proceso con el número de prioridad más pequeño tiene la prioridad más alta70 .

## Problema 2.22

En un sistema que utiliza planificación round-robin, sea s el tiempo necesario para realizar un cambio de proceso, q el cuanto de tiempo de round-robin, y r el tiempo promedio que un proceso se ejecuta antes de bloquearse por E/S. Dé una fórmula para la eficiencia de la CPU dados los siguientes casos.

- (a) q = ∞
- (b) q &gt; r
- (c) s &lt; q &lt; r
- (d) s = q &lt; r
- (e) q cercano a 0

## Respuesta:

---

## Página 10

(a) Los procesos se ejecutarán hasta que se bloqueen. Por cada ciclo, se necesitarán s unidades de sobrecarga para realizar r unidades de trabajo útil. La eficiencia de la CPU es r / (r + s)71. (b) Dado que los procesos aún se ejecutarán hasta que se bloqueen, la respuesta es la misma que para la parte (a)72. (c) El número de cambios requeridos será r/q, lo que hace que el tiempo perdido en cambios sea sr/q. La eficiencia de la CPU es r / (r + sr/q) = q / (q + s)73. (d) La misma respuesta que la anterior, pero con q=s, la ecuación se evalúa a 1/274. (e) Usando la ecuación de la parte (c), a medida que q tiende a 0, la eficiencia de la CPU tiende a 075.

## Problema 2.23

¿En qué medida los siguientes algoritmos favorecen a los procesos ligados a la CPU? (a) Primero en Llegar, Primero en Servir (b) Trabajo más Corto Primero (c) Tiempo Restante más Corto (d) Round Robin (e) Colas de Retroalimentación Multinivel

## Respuesta:

Primero en Llegar, Primero en Servir es el único algoritmo que favorece a los trabajos ligados a la CPU76 . Los trabajos ligados a E/S solo usarán la CPU brevemente, bloqueándose por E/S y liberando la CPU77 . Los trabajos ligados a la CPU tendrán esperas relativamente cortas para obtener la CPU y podrán retener su uso por períodos prolongados78 . Trabajo más Corto Primero y Tiempo Restante más Corto favorecen a los trabajos cortos79 . Round Robin y Colas de Retroalimentación Multinivel generalmente tratan a todos los procesos de la misma manera80 .

## Problema 2.24

Dé un ejemplo de una situación en la que podría ser útil que un programa se ejecute con el usuario efectivo de su propietario en lugar del usuario real que ejecuta el programa. 81

## Respuesta:

Un programa que permite a los usuarios programar citas para el propietario del programa82 . El programa busca en una base de datos que solo puede ser modificada por el propietario del programa y programa citas en los horarios disponibles83 . El proceso que ejecuta el programa requiere acceso de escritura a la base de datos de programación84 . Al usuario que ejecuta el programa no se le debe proporcionar acceso de escritura a esa base de datos; si lo tuviera, podría borrar las citas programadas previamente por otros usuarios85 .

---

## Página 11

_(página gráfica: sin texto extraíble)_
