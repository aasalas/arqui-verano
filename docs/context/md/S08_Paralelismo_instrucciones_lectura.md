<!-- Fuente: docs/context/presentaciones/Semana_8/Paralelismo_instrucciones_lectura.pdf | Docling, ocr=True -->
# Paralelismo_instrucciones_lectura

## Página 1

## 7 Paralelismo a nivel de instrucción

## 7.1 Objetivos

Este capítulo cubre una variedad de técnicas para explotar el paralelismo a nivel de instrucción (ILP) mediante la ejecución de instrucciones independientes al mismo tiempo. Después de completar este capítulo, debe:

1. Comprender los conceptos detrás del paralelismo a nivel de instrucción y por qué se usa.
2. Comprender y ser capaz de analizar las diferencias entre los procesadores superescalares y VLIW (palabra de instrucción muy larga).
3. Ser capaz de predecir el tiempo de ejecución de breves secuencias de instrucciones en procesadores que explotan el paralelismo de nivel de instrucción.
4. Ser capaz de predecir el impacto que la ejecución fuera de orden tendrá en el tiempo de ejecución de los programas, estar familiarizado con el despliegue de bucles y la tubería de software, dos técnicas de compilación que mejoran el rendimiento de programas en procesadores ILP

## 7.2 Introducción

En el último capítulo, hablamos de pipelining, una técnica importante que aumenta el rendimiento del equipo superponiendo la ejecución de múltiples instrucciones. Esto permite que las instrucciones se ejecuten a una velocidad mayor que la que sería posible si cada instrucción tuviera que esperar a que se completara la instrucción anterior antes de que pudiera comenzar la ejecución. En este capítulo, exploramos técnicas para explotar el paralelismo a nivel de instrucción ejecutando múltiples instrucciones simultáneamente, mejorando aún más el rendimiento. Los procesadores modernos suelen emplear tanto la segmentación de instrucciones como las técnicas que explotan el paralelismo a nivel de instrucción, y supondremos que todos los procesadores ILP analizados en este capítulo permiten la segmentación de instrucciones a menos que se especifique lo contrario.

El pipelining mejora el rendimiento al aumentar la velocidad a la que se pueden ejecutar las instrucciones. Sin embargo, como vimos en el último capítulo, existen límites sobre cuánto pipelining puede mejorar el rendimiento. A medida que se agregan más y más etapas de pipeline a un procesador, el retraso del registro de tuberías requerido en cada etapa se convierte en un componente importante del tiempo de ciclo, reduciendo el beneficio de aumentar la profundidad de la tubería. Más significativamente, el aumento de la profundidad de la tubería aumenta el retardo de bifurcación y la latencia de la instrucción, lo que aumenta la cantidad de ciclos de pérdida que se producen entre las instrucciones dependientes.

---

## Página 2

Dado que la combinación de restricciones tecnológicas y rendimientos decrecientes de pipelining adicional limita la velocidad máxima de reloj de un procesador en un proceso de fabricación determinado, los arquitectos han recurrido al paralelismo para mejorar el rendimiento al realizar múltiples tareas al mismo tiempo. Los sistemas informáticos paralelos tienden a adoptar una de dos formas: multiprocesadores y procesadores paralelos a nivel de instrucción, que varían en el tamaño de las tareas que se ejecutan en paralelo. En los sistemas multiprocesador, que se tratan en el Capítulo 12, las tareas relativamente grandes, como los procedimientos o las iteraciones de bucle, se ejecutan en paralelo. Por el contrario, los procesadores paralelos de nivel de instrucción ejecutan instrucciones individuales en paralelo.

Los procesadores que explotan el paralelismo a nivel de instrucción han tenido mucho más éxito que los multiprocesadores en el mercado de estación de trabajo / PC de propósito general porque pueden proporcionar mejoras de rendimiento en programas convencionales, mientras que esto no ha sido posible en multiprocesadores. En particular, los procesadores superescalares pueden lograr aceleraciones cuando se ejecutan programas compilados para su ejecución en procesadores secuenciales (no ILP) sin requerir una recompilación. La otra arquitectura que se tratará en este capítulo, los procesadores VLIW, requiere que los programas se vuelvan a compilar para la nueva arquitectura, pero logra un muy buen rendimiento en programas escritos en lenguajes secuenciales como C o FORTRAN cuando estos programas se recompilan para un procesador VLIW.

Figure 1: Procesador con paralelismo a nivel de instrucción

<!-- figura -->

En la figura 7-1 se muestra un diagrama de bloques de alto nivel de un procesador paralelo de nivel de instrucción. El procesador contiene múltiples unidades de ejecución para ejecutar instrucciones, cada una de las cuales lee sus operandos y escribe sus resultados en un solo archivo de registro centralizado. Cuando una operación escribe su resultado en el archivo de registro, ese resultado se vuelve visible para todas las unidades de ejecución en el ciclo siguiente, permitiendo que las operaciones se ejecuten en diferentes unidades de las operaciones que generan sus entradas. Los procesadores paralelos de nivel de instrucción a menudo tienen un hardware de omisión complejo que envía los resultados de cada instrucción a todas las unidades de ejecución para reducir la demora entre las instrucciones dependientes.

---

## Página 3

Las instrucciones que componen un programa son manejadas por la lógica de problemas de instrucción, que emite instrucciones a las unidades en paralelo. Esto permite que los cambios de flujo de control, como las ramificaciones, ocurran simultáneamente en todas las unidades, lo que facilita mucho la escritura y compilación de programas para procesadores paralelos a nivel de instrucción.

En la figura 7-1, todas las unidades de ejecución se han dibujado como módulos idénticos. En la mayoría de los procesadores reales, algunas o todas las unidades de ejecución solo pueden ejecutar un subconjunto de las instrucciones del procesador. La división más común es entre operaciones enteras y operaciones de punto flotante, porque estas operaciones requieren hardware muy diferente. La implementación de estos dos conjuntos de hardware como unidades de ejecución independientes aumenta el número de instrucciones que se pueden ejecutar simultáneamente sin aumentar significativamente la cantidad de hardware requerido. En otros procesadores, algunas de las unidades de ejecución enteras pueden construirse para ejecutar solo algunas de las operaciones enteras del procesador, generalmente las operaciones más comúnmente ejecutadas. Esto reduce el tamaño de estas unidades de ejecución, aunque significa que algunas combinaciones de instrucciones enteras independientes no se pueden ejecutar en paralelo.

## 7.3 ¿Qué es el paralelismo a nivel de instrucción?

Los procesadores paralelos de nivel de instrucción explotan el hecho de que muchas de las instrucciones de un programa secuencial no dependen de las instrucciones que las preceden inmediatamente en el programa. Por ejemplo, considere el fragmento de programa en el lado izquierdo de la figura 7-2. Las instrucciones 1, 3 y 5 dependen una de otra porque la instrucción 1 genera un valor de datos que es utilizado por la instrucción 3, que genera un resultado que es utilizado por la instrucción 5. Las instrucciones 2 y 4 no usan los resultados de ninguna otra instrucción en el fragmento y no genere ningún resultado que sea utilizado por las instrucciones en el fragmento. Estas dependencias requieren que las instrucciones 1, 3 y 5 se ejecuten para generar el resultado correcto, pero las instrucciones 2 y 4 se pueden ejecutar antes, después o en paralelo con cualquiera de las otras instrucciones sin cambiar los resultados del fragmento del programa.

---

## Página 4

Figure 2: Ejemplo de paralelismo a nivel de instrucción

<!-- figura -->

En un procesador que ejecuta una instrucción a la vez, el tiempo de ejecución de este programa sería de al menos cinco ciclos, incluso en un procesador sin filtro con una latencia de instrucciones de un ciclo. Por el contrario, un procesador no derivado que es capaz de ejecutar dos instrucciones simultáneamente podría ejecutar el fragmento del programa en tres ciclos si cada instrucción tuviera una latencia de un ciclo, como se muestra en la mitad derecha de la figura. Como las instrucciones 1, 3 y 5 son dependientes, no es posible reducir el tiempo de ejecución del fragmento aumentando la cantidad de instrucciones que el procesador puede ejecutar simultáneamente.

Este ejemplo ilustra tanto las fortalezas como las debilidades del paralelismo a nivel de instrucción. Los procesadores ILP pueden lograr aceleraciones significativas en una amplia variedad de programas mediante la ejecución de instrucciones en paralelo, pero su mejora máxima de rendimiento está limitada por dependencias de instrucciones. En general, a medida que se agregan más unidades de ejecución a un procesador, la mejora de rendimiento incremental resultante de agregar cada unidad de ejecución disminuye. Pasar de una unidad de ejecución a dos da reducciones sustanciales en el tiempo de ejecución. Sin embargo, a medida que el número de unidades de ejecución aumenta a cuatro, ocho o más, las unidades de ejecución adicionales pasan la mayor parte del tiempo inactivas, especialmente si el programa no se ha compilado para aprovechar las unidades de ejecución adicionales.

## 7.4 Limitaciones del Paralelismo a Nivel de Instrucción

El rendimiento de los procesadores ILP está limitado por la cantidad de paralelismo de nivel de instrucción que el compilador y el hardware pueden ubicar en el programa. El paralelismo a nivel de instrucción está limitado por varios factores: dependencias de datos, dependencias de nombres (peligros WAR y WAW) y branches. Además, la capacidad de un procesador dado para explotar el paralelismo de nivel de instrucción puede estar limitada por la cantidad y el tipo de unidades de ejecución presentes en el procesador y por las restricciones sobre las cuales se pueden examinar las instrucciones en el programa para localizar operaciones que pueden realizarse en paralelo.

Las dependencias RAW limitan el rendimiento al requerir que las instrucciones se ejecuten en secuencia para generar los resultados correctos, y representan una limitación fundamental sobre la cantidad de paralelismo de nivel de instrucción disponible en los programas. Las instrucciones con dependen- cias WAW también deben emitirse secuencialmente para garantizar que la instrucción correcta escriba su registro de destino al final. Las instrucciones con dependencias de WAR pueden emitirse en el mismo ciclo, pero no desordenadas, porque las instrucciones leen sus entradas desde el archivo de registro antes de emitir. Por lo tanto, una instrucción que lee un registro puede emitir en el mismo ciclo que una instrucción que escribe el registro y aparece más tarde en el programa, porque leerá sus registros de entrada antes de que la instrucción de escritura genere el nuevo valor de su registro de destino. Más adelante en este capítulo, discutiremos el cambio de nombre de registro, una técnica de hardware que permite que las instrucciones con dependencias WAR y WAW se ejecuten fuera de orden sin cambiar los resultados del programa.

---

## Página 5

Las ramas limitan el paralelismo de nivel de instrucción porque el procesador no sabe qué instrucciones se ejecutarán después de una bifurcación hasta que la bifurcación se haya completado. Esto requiere que el procesador espere a que se complete la bifurcación antes de ejecutar cualquier instrucción después de que se pueda ejecutar la bifurcación. Como se mencionó en el último capítulo, muchos procesadores incorporan hardware de predicción de bifurcación para reducir el impacto de las bifurcaciones en el tiempo de ejecución al predecir la dirección de destino de una bifurcación antes de que se ejecute la bifurcación.

## EJEMPLO

Considere el siguiente fragmento de programa:

```
ADD rl, r2, r3 LD r4, (r5) SUB r7, rl, r9 MUL r5, r4, r4 SUB r1, r12, r10 ST (r13), r14
```

OR r15, r14, r12

¿Cuánto demoraría este programa en emitirse en un procesador que permita que se ejecuten dos instrucciones simultáneamente? ¿Qué tal un procesador que permita que se ejecuten cuatro instrucciones simultáneamente? Supongamos que el procesador puede ejecutar instrucciones en cualquier orden que no viole las dependencias de datos, que todas las instrucciones tengan latencias de un ciclo, y que todas las unidades de ejecución del procesador puedan ejecutar cualquiera de las instrucciones en el fragmento.

## Solución

En un procesador que permite que se ejecuten dos instrucciones simultáneamente, este programa tardará cuatro ciclos en emitirse. Una secuencia de muestra se muestra a continuación, pero hay varias secuencias que toman el mismo número de ciclos.

```
Cycle 1: ADD rl, r2, r3 LD r4, (r5)
```

---

## Página 6

```
Cycle 2: SUB r7, rl, r9 MUL r5, r4, r4 Cycle 3: SUB rl, r12, r10 ST (r13), r14 Cycle 4: OR r15, r14, r12
```

Si el procesador puede ejecutar cuatro instrucciones simultáneamente, el programa puede emitir en dos ciclos, de la siguiente manera:

```
Cycle 1: ADD rl, r2, r3 LD r4, (r5) ST (r13), r14 OR r15, r14, r12 Cycle 2: SUB r7, rl, r9 MUL r5, r4, r4 SUB rl, r12, r10
```

Tenga en cuenta que, independientemente del número de instrucciones que el procesador puede ejecutar simultáneamente, no es posible emitir este fragmento de programa en un solo ciclo, debido a las dependencias RAW entre ADD r1, r2, r3 y SUB r7, r1, r9 instrucciones y entre las instrucciones LD r4, (r5) y MUL r5, r4, r4. Además, tenga en cuenta que las instrucciones SUB r7, r1, r9 y SUB r1, r12, r10, que tienen una dependencia de WAR, se emiten en el mismo ciclo.

## 7.5 Procesadores Superescalares

Los procesadores superescalares dependen del hardware para extraer el paralelismo a nivel de instrucción de los programas secuenciales. Durante cada ciclo, la lógica de emisión de instrucciones de un procesador superescalar examina las instrucciones en el programa secuencial para determinar qué instrucciones se pueden emitir en ese ciclo. Si existe suficiente paralelismo de nivel de instrucción dentro de un programa, un procesador superescalar puede ejecutar una instrucción por unidad de ejecución por ciclo, incluso si el programa se compiló originalmente para su ejecución en un procesador que solo podría ejecutar una instrucción por ciclo.

Esta capacidad es una de las mayores ventajas de los procesadores superescalares y es la razón por la cual prácticamente todas las estaciones de trabajo y CPU de PC son procesadores superescalares. Los procesadores superescalares pueden ejecutar programas compilados originalmente para procesadores puramente secuenciales, y pueden lograr un mejor rendimiento en estos programas que los procesadores que no pueden explotar el paralelismo a nivel de instrucción. Por lo tanto, los usuarios que compran sistemas que contienen CPU superescalares pueden instalar sus viejos programas en esos sistemas y ver un mejor rendimiento en esos programas del que era posible en sus sistemas anteriores.

La capacidad de los procesadores superescalares para explotar el paralelismo de nivel de instrucción en programas secuenciales no significa que los compiladores sean irrelevantes para los sistemas basados en procesadores superescalares. De hecho, los buenos compiladores son incluso más críticos para el rendimiento de los sistemas superescalares que en los procesadores puramente secuenciales. Los procesadores superescalares solo pueden examinar una pequeña ventana de las instrucciones en un programa a la vez para determinar qué instrucciones se pueden ejecutar en paralelo. Si un compilador puede programar las instrucciones de un programa para que ocurra un gran número de instrucciones independientes dentro de esta ventana, un procesador superescalar podrá lograr un buen rendimiento en el programa. Si la mayoría de las instrucciones dentro de la ventana en cualquier momento dependen entre sí, un procesador superescalar no podrá ejecutar el programa mucho más rápido que un procesador secuencial. En la Sección 7.9, discutiremos las técnicas que un compilador puede usar para mejorar el rendimiento de los programas en procesadores superescalares.

---

## Página 7

## 7.6 Ejecución en orden versus fuera de orden

Una de las desventajas significativas de complejidad / rendimiento en el diseño de un procesador superescalar es si el procesador debe ejecutar instrucciones en el orden en que aparecen en el programa (ejecución en orden) o si el procesador puede ejecutar instrucciones en cualquier orden que no cambie el resultado del programa (ejecución fuera de orden). La ejecución fuera de orden puede proporcionar un rendimiento mucho mejor que la ejecución en orden, pero requiere un hardware mucho más complejo para implementar.

## 7.6.1 PREDICCION DE TIEMPOS DE EJECUCI ÓN EN PROCE- SADORES CON EJECUCION EN ORDEN

En el capítulo anterior, dividimos el tiempo de ejecución de los programas en los procesadores interconectados en el tiempo para emitir todas las instrucciones en el programa y la latencia de la tubería del procesador, dando

Tiempo de ejecución (en ciclos) = latencia de pipeline + tiempo de emisión − 1

En los procesadores ILP con pipeline, podemos usar la misma expresión para el tiempo de ejecución de un programa, pero el cálculo del tiempo de emisión se vuelve un poco más complejo porque el procesador puede emitir más de una instrucción en un ciclo. Dado que la latencia de un procesador no varía de un programa a otro, la mayoría de los ejercicios de este capítulo se enfocarán en determinar el tiempo de emisión de los programas en procesadores ILP.

En los procesadores superescalares en orden, el tiempo de emisión de un programa puede determinarse avanzando secuencialmente a través del código para determinar cuándo puede emitirse cada instrucción, similar a la técnica utilizada para los procesadores enrutados que ejecutan solo una instrucción por ciclo. La diferencia clave entre un procesador superescalar en orden y un procesador con pipeline no superescalar es que un procesador superescalar puede emitir una instrucción en el mismo ciclo que la instrucción anterior en el programa si las dependencias de datos lo permiten, siempre que el número de instrucciones emitido en el ciclo no excede la cantidad de instrucciones que el procesador puede ejecutar simultáneamente. En procesadores donde algunas o todas las unidades de ejecución solo pueden ejecutar algunas instrucciones, el conjunto de instrucciones emitidas en un ciclo dado debe coincidir con las limitaciones de las unidades de ejecución.

---

## Página 8

## EJEMPLO

¿Cuánto tiempo llevaría la siguiente secuencia de instrucciones ejecutar en un procesador en orden con dos unidades de ejecución, cada una de las cuales puede ejecutar cualquier instrucción? Las operaciones de carga tienen una latencia de dos ciclos, y todas las demás operaciones tienen una latencia de un ciclo. Suponga que la profundidad de la tubería es de 5 etapas.

LD r1, (r2) ADD r3, r1, r4 SUB r5, r6, r7 MUL r8, r9, r10

## Solución

La latencia de la tubería de este procesador es de cinco ciclos. Suponiendo que el LD emite el ciclo n, el ADD no puede emitirse hasta el ciclo n + 2 porque depende del LD. El SUB es independiente del ADD y el LD, por lo que también se emite en el ciclo n + 2. (No se puede emitir en el ciclo n o n + 1 porque el procesador debe emitir instrucciones en orden). El MUL también es independiente de todos los anteriores instrucciones, pero debe esperar hasta el ciclo n + 3 para emitir, porque el procesador solo puede emitir dos instrucciones por ciclo. Por lo tanto, se requieren cuatro ciclos para emitir todas las instrucciones en el programa, y el tiempo de ejecución es 5 + 4 - 1 = 8 ciclos.

## 7.6.2 PREDICCION DE TIEMPOS DE EJECUCI ÓN EN PROCE- SADORES CON EJECUCION FUERA DE ORDEN

Determinar el tiempo de emisión de una secuencia de instrucciones en un procesador fuera de orden es significativamente más difícil que determinar el tiempo de emisión de la misma secuencia en un procesador en orden, porque hay muchas órdenes posibles en las que las instrucciones podrían ejecutarse. En general, el mejor enfoque es comenzar por examinar la secuencia de instrucciones para localizar las dependencias entre las instrucciones. Una vez que se comprenden las dependencias entre las instrucciones, se les puede asignar ciclos de emisión para minimizar el retraso entre la ejecución de la primera y la última instrucción en la secuencia.

El esfuerzo requerido para encontrar el mejor orden posible de un conjunto de instrucciones crece exponencialmente con el número de instrucciones en el conjunto, ya que todos los posibles pedidos deben ser considerados. Por lo tanto, supondremos que la lógica de instrucción en un procesador superescalar pone algunas restricciones en el orden en que se emiten las instrucciones para simplificar la lógica de problemas de instrucción. La suposición que haremos es que el procesador emite una instrucción en el primer ciclo en el que las dependencias dentro del programa le permiten emitir. Si pueden emitirse más instrucciones en un ciclo que el procesador tiene unidades de ejecución, el procesador adoptará un enfoque codicioso y emitirá las instrucciones que ocurran antes en el programa, incluso si emitir las instrucciones en un orden diferente reduciría el tiempo requerido para emitir el secuencia. Cuando el compilador puede controlar cuándo se emiten las instrucciones, como en los procesadores VLIW que se analizan en la Sección 7.8, asumiremos que el compilador considera todas las posibles instrucciones para encontrar la que tenga el menor tiempo de ejecución, ya que el compilador puede dedicar más esfuerzo a la programación de instrucciones que la lógica de problemas.

---

## Página 9

Con esta suposición de tema de instrucción codiciosa, encontrar el tiempo de emisión de una secuencia de instrucciones en un procesador fuera de orden se vuelve mucho más fácil. Comenzando en la primera instrucción en la secuencia, proceda a través de las instrucciones, asignando cada instrucción al primer ciclo en el que están disponibles todos sus operandos de entrada, el número de instrucciones ya asignadas para emitir en el ciclo es menor que el número de instrucciones que el procesador puede emitir simultáneamente, y el conjunto de instrucciones que se emitirán no infringe las limitaciones de las unidades de ejecución del procesador, incluso si esto significa que una instrucción se emite antes que una instrucción que aparece más adelante en el programa original. Repetir este proceso para todas las instrucciones en la secuencia determinará cuánto tiempo tarda la secuencia en emitirse.

## EJEMPLO

¿Cuánto tiempo llevaría la siguiente secuencia de instrucciones emitir en un procesador fuera de orden con dos unidades de ejecución, cada una de las cuales puede ejecutar cualquier instrucción? Las operaciones de carga tienen una latencia de 2 ciclos, y todas las demás operaciones tienen una latencia de 1 ciclo. (Esta es la misma secuencia que el ejemplo que se usó para ilustrar un problema de instrucción en orden).

```
LD r1, (r2) ADD r3, r1, r4 SUB r5, r6, r7
```

MUL r8, r9, r10

## Solución

La única dependencia en esta secuencia es entre las instrucciones LD y ADD (una dependencia RAW). Debido a esta dependencia, la instrucción ADD debe emitirse al menos dos ciclos después del LD. El SUB y el MUL podrían ambos emitir en el mismo ciclo que el LD. Usando nuestra suposición codiciosa, el SUB y el tema LD en el ciclo n, el MUL emite en el ciclo n + 1, y ADD emite en el ciclo n + 2, dando un tiempo de emisión de tres ciclos para este programa.

---

## Página 10

## 7.6.3 PROBLEMAS DE IMPLEMENTACION PARA PROCESADORES FUERA DE ORDEN

En los procesadores con ejecución en orden, la ventana de instrucciones (la cantidad de instrucciones que el procesador examina para seleccionar las instrucciones a emitir en cada ciclo) puede ser relativamente pequeña, ya que el procesador no puede emitir una instrucción hasta que todas las instrucciones que aparecen antes en el programa han sido emitidos. En un procesador con n unidades de ejecución, solo las siguientes n instrucciones en el programa pueden posiblemente emitirse en un ciclo dado, por lo que una duración de instrucciones de la ventana de n instrucciones es generalmente suficiente.

Los procesadores fuera de orden requieren ventanas de instrucciones mucho más grandes que los procesadores ordenados, para darles la mayor oportunidad posible de encontrar instrucciones que puedan emitirse en un ciclo dado. Sin embargo, el tamaño de la lógica de instrucciones crece cuadráticamente con el número de instrucciones en la ventana de instrucciones, ya que cada instrucción en la ventana debe compararse con todas las demás instrucciones para determinar las dependencias entre ellas. Esto hace que las ventanas de instrucciones grandes sean costosas de implementar en términos de la cantidad de hardware requerido.

El procedimiento presentado anteriormente para determinar el tiempo de ejecución de una secuencia de instrucciones en un procesador fuera de orden suponía que la ventana de instrucciones del procesador era lo suficientemente grande como para permitir que el procesador examinara todas las instrucciones de la secuencia simultáneamente. Si este no es el caso, predecir el tiempo de ejecución se vuelve mucho más difícil, ya que es necesario realizar un seguimiento de las instrucciones que están contenidas dentro de la ventana de instrucciones en cualquier ciclo dado y solo seleccionar instrucciones para emitir desde ese conjunto.

Manejar las interrupciones y las excepciones del programa es otro problema de implementación difícil en los procesadores fuera de orden. Si las instrucciones se pueden ejecutar fuera de orden, es muy difícil determinar exactamente qué instrucciones se han ejecutado cuando una instrucción toma una excepción o cuando ocurre una interrupción. Esto hace que sea difícil para el programador determinar la causa de una excepción y hace que sea difícil para el sistema volver a la ejecución del programa original cuando finaliza un manejador de interrupciones.

Para combatir esto, prácticamente todos los procesadores fuera de orden usan una técnica llamada retiro en orden. Cuando una instrucción genera su resultado, el resultado solo se escribe en el archivo de registro si se han completado todas las instrucciones anteriores del programa. De lo contrario, el resultado se guarda hasta que se hayan completado todas las instrucciones anteriores, y solo luego se escribe en el archivo de registro. Dado que los resultados se escriben en el archivo de registro en orden, el hardware simplemente puede descartar todos los resultados que están esperando ser escritos en el archivo de registro cuando ocurre una excepción o interrupción. Esto presenta la ilusión de que las instruc- ciones se ejecutan en orden, lo que permite a los programadores depurar errores con relativa facilidad y posibilitar la reanudación de la ejecución del programa en la siguiente instrucción cuando finaliza un controlador de interrupciones. Los procesadores que usan esta técnica generalmente utilizan eludir la lógica u otras técnicas para reenviar el resultado de una instrucción a instrucciones dependientes antes de escribir el resultado en el archivo de registro. Esto permite que las instrucciones dependientes se emitan tan pronto como una instrucción genera su resultado, en lugar de tener que esperar hasta que el resultado de la instrucción se vuelva a escribir en el archivo de registro.

---

## Página 11

## 7.7 Renombre de Registros

Las dependencias WAR y WAW a veces se denominan "dependencias de nombre" porque son el resultado de que los programas se ven obligados a reutilizar registros debido al tamaño limitado del archivo de registro. Estas dependencias pueden limitar el paralelismo de nivel de instrucción en procesadores superescalares, porque es necesario garantizar que todas las instrucciones que leen un registro completen la etapa de registro de lectura de la tubería antes de que cualquier instrucción sobrescriba ese registro.

El renombre de registro es una técnica que reduce el impacto de las dependencias WAR y WAW en el paralelismo asignando dinámicamente cada valor producido por un programa a un nuevo registro, rompiendo así las dependencias WAR y WAW. La Figura 7-3 ilustra el cambio de nombre de registro. Cada conjunto de instrucciones tiene un archivo de registro arquitectónico, que es el conjunto de registros que utiliza el conjunto de instrucciones. Todas las instrucciones especifican sus entradas y salidas fuera del archivo de registro arquitectónico. En el procesador, se implementa un archivo de registro más grande, conocido como el archivo de registro de hardware, en lugar del archivo de registro arquitectónico. El cambio de nombre de la lógica rastrea las asignaciones entre los registros en el archivo de registro arquitectónico y el archivo de registro de hardware.

Cuando una instrucción lee un registro en el archivo de registro de arquitectura, la ID de registro se envía a través de la lógica de cambio de nombre para determinar a qué registro del archivo de registro de hardware se debe acceder. Cuando una instrucción escribe un registro en el archivo de registro de arquitectura, la lógica de cambio de nombre crea una nueva asignación entre el registro de arquitectura que se escribió y un registro en el archivo de registro de hardware. Las instrucciones subsiguientes que leen el registro de arquitectura acceden al nuevo registro de hardware y ven el resultado de la instrucción.

La Figura 7-4 ilustra cómo el cambio de nombre de registro puede mejorar el rendimiento. En el programa original (antes de cambiar el nombre), existe una dependencia de WAR entre las instrucciones LD r7, (r3) y SUB r3, r12, r11. La combinación de dependencias RAW y WAR en el programa fuerza al programa a emitir al menos tres ciclos, porque el LD debe emitir después del ADD, el SUB no puede emitir antes del LD, y el ST no puede emitir hasta después del SUB.

---

## Página 12

Figure 3: Renombre de registros

<!-- figura -->

Figure 4: Ejemplo de renombre de registros

<!-- figura -->

Con el cambio de nombre de registro, la primera escritura en r3 se asigna al registro de hardware hw3, mientras que el segundo se asigna a hw20 (estos son solo ejemplos arbitrarios). Esta reasignación convierte la cadena de dependencia de cuatro instrucciones original en dos cadenas de dos instrucciones, que luego se pueden ejecutar en paralelo si el procesador permite la ejecución fuera de orden. En general, el cambio de nombre de registro es más beneficioso en los procesadores fuera de orden que en los procesadores con ejecución en orden, ya que los procesadores fuera de orden pueden reordenar las instrucciones una vez que el cambio de nombre de registro ha roto las dependencias del nombre.

## EJEMPLO

En un procesador superescalar fuera de orden con 8 unidades de ejecución, ¿cuál es el tiempo de ejecución de la siguiente secuencia con y sin registro de cambio de nombre si cualquier unidad de ejecución puede ejecutar cualquier instrucción y la latencia de todas las instrucciones es de un ciclo? Supongamos que el archivo de registro de hardware contiene suficientes registros para reasignar cada registro de destino a un registro de hardware diferente y que la profundidad de la tubería es de 5 etapas.

---

## Página 13

```
LD r7, (r8) MUL r1, r7, r2 SUB r7, r4, r5 ADD r9, r7, r8 LD r8, (r12)
```

DIV r10, r8, r10

## Solución

En este ejemplo, las dependencias de WAR son una limitación significativa en el paralelismo, obligando al DIV a emitir 3 ciclos después del primer LD, para un tiempo de ejecución total de 8 ciclos (el MUL y el SUB pueden ejecutarse en paralelo, como puede el ADD y el segundo LD). Después del cambio de nombre, el programa se convierte

```
LD hw7, (hw8) MUL hw1, hw7, hw2 SUB hw17, hw4, hw5 ADD hw9, hw17, hw8 LD hw18, (hw 12) DIV hw10, hw18, hw10
```

(De nuevo, todas las opciones de registro con cambio de nombre son arbitrarias).

Con el cambio de nombre de registro, el programa se divide en tres conjuntos de dos instrucciones dependientes (LD y MUL, SUB y ADD, LD y DIV). La instrucción SUB y la segunda instrucción LD ahora pueden emitirse en el mismo ciclo que el primer LD. Las instrucciones MUL, ADD y DIV aparecen todas en el siguiente ciclo, para un tiempo de ejecución total de 6 ciclos.

Agregar el cambio de nombre de registro a un procesador generalmente ofrece menos mejoras que cambiar la arquitectura del conjunto de instrucciones para hacer que los nuevos registros sean parte de los registros de arquitectura, porque el compilador no puede usar los nuevos registros para almacenar valores temporales. Sin embargo, el cambio de nombre de registro permite que los nuevos procesadores sigan siendo compatibles con los programas compilados para las versiones anteriores del procesador, ya que no es necesario cambiar el ISA. Además, aumentar el número de registros arquitectónicos en un procesador aumenta el número de bits requeridos para cada instrucción, ya que se requiere un mayor número de bits para codificar los operandos y el registro de destino.

## 7.8 Procesadores VLIW

Los procesadores superescalares que hemos discutido hasta ahora en este capítulo usan hardware para explotar ILP al ubicar instrucciones que pueden ejecutarse en paralelo desde programas secuenciales. Su capacidad para lograr mejoras de rendimiento en programas antiguos y mantener la compatibilidad entre generaciones de una familia de procesadores los ha hecho tremendamente exitosos comercialmente, pero lograr un buen rendimiento en procesadores superescalares requiere una gran cantidad de hardware. Los procesadores de palabra de instrucción muy largos (VLIW, Very long instruction word) toman un enfoque diferente del paralelismo de nivel de instrucción, confiando en el compilador para determinar qué instrucciones se pueden ejecutar en paralelo y proporcionar esa información al hardware.

---

## Página 14

En un procesador VLIW, cada instrucción especifica varias operaciones independientes que se ejecutan en paralelo por el hardware, como se muestra en las Figs. 7-5 y 7-6. Cada operación en una instrucción VLIW es equivalente a una instrucción en un procesador superescalar o puramente secuencial. El número de operaciones en una instrucción VLIW es igual al número de unidades de ejecución en el procesador, y cada operación especifica la instrucción que se ejecutará en la unidad de ejecución correspondiente en el ciclo que se emite la instrucción VLIW. No es necesario que el hardware examine la secuencia de instrucciones para determinar qué instrucciones se pueden ejecutar en paralelo, ya que el compilador es responsable de garantizar que todas las operaciones en una instrucción se puedan ejecutar simultáneamente. Debido a esto, la lógica de emisión de instrucciones en un procesador VLIW es mucho más simple que la lógica de problemas de instrucción en un procesador superescalar con el mismo número de unidades de ejecución.

La mayoría de los procesadores VLIW no tienen marcadores en sus archivos de registro. En cambio, el compilador es responsable de garantizar que una operación no se emita antes de que sus operandos estén listos. Cada ciclo, la lógica de la instrucción obtiene una instrucción VLIW de la memoria y la envía a las unidades de ejecución para su ejecución. Por lo tanto, el compilador puede predecir exactamente cuántos ciclos transcurrirán entre la ejecución de dos operaciones contando el número de instrucciones VLIW entre ellos. Además, el compilador puede programar instrucciones con una dependencia WAR fuera de orden siempre que la instrucción que lee el registro emita antes de que la instrucción que escribe el registro finalice, porque el valor anterior en el registro no se sobrescribe hasta que la instrucción de escritura finalice. Por ejemplo, en un procesador VLIW con una latencia de carga de dos ciclos, la secuencia ADD r1, r2, r3, LD r2, (r4) podría programarse para que la operación ADD aparezca en la instrucción después de la carga, ya que la carga no sobrescribir r2 hasta que hayan transcurrido dos ciclos.

Figure 5: Instrucción VLIW

---

## Página 15

Figure 6: Procesador VLIW

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 16

## 7.8.1 PROS Y CONTRAS DE VLIW

Las principales ventajas de las arquitecturas VLIW son que su lógica de instrucción más simple a menudo les permite implementarse con ciclos de reloj más cortos que los procesadores superescalares y que el compilador tiene control completo sobre cuándo se ejecutan las operaciones. El compilador generalmente tiene una vista del programa a mayor escala que la lógica de instrucción en un procesador superescalar y, por lo tanto, generalmente es mejor que la lógica de problemas para encontrar instrucciones para ejecutar en paralelo. Su lógica de problema de instrucción más simple también permite a menudo que los procesadores VLIW quepan más unidades de ejecución en una cantidad determinada de espacio de chip que los procesadores superescalares.

La desventaja más importante de los procesadores VLIW es que los programas VLIW solo funcionan correctamente cuando se ejecutan en un procesador con el mismo número de unidades de ejecución y las mismas latencias de instrucciones que el procesador para el que se compilaron, lo que hace virtualmente imposible mantener la compatibilidad entre generaciones una familia de procesadores. Si el número de unidades de ejecución en un procesador aumenta entre generaciones, el nuevo procesador intentará combinar operaciones de múltiples instrucciones en cada ciclo, lo que podría provocar que las instrucciones dependientes se ejecuten en el mismo ciclo. El cambio de las latencias de instrucción entre generaciones de una familia de procesadores puede hacer que las operaciones se ejecuten antes de que sus entradas estén listas o después de que se hayan sobrescrito sus entradas, lo que da como resultado un comportamiento incorrecto. Además, si el compilador no puede encontrar suficientes operaciones paralelas para llenar todas las ranuras en una instrucción, debe colocar operaciones explícitas NOP (No-operation, sin operación) en las ranuras de operación correspondientes. Esto hace que los programas VLIW tomen más memoria que los programas equivalentes para procesadores superescalares.

Debido a sus ventajas y desventajas, los procesadores VLIW a menudo se utilizan en aplicaciones de procesamiento de señal digital (DSP), donde el alto rendimiento y el bajo costo son críticos. Han tenido menos éxito en computadoras de propósito general como estaciones de trabajo y PC, porque los clientes demandan compatibilidad de software entre generaciones de un procesador.

## EJEMPLO

Mostrar cómo un compilador programaría la siguiente secuencia de operaciones para la ejecución en un procesador VLIW con 3 unidades de ejecución. Supongamos que todas las operaciones tienen una latencia de dos ciclos y que cualquier unidad de ejecución puede ejecutar cualquier operación.

ADD r1, r2, r3 SUB r16, r14, r7 LD r2, (r4) LD r14, (r15) MUL r5, r1, r9

---

## Página 17

ADD r9, r10, r11

SUB r12, r2, r14

## Solución

La Figura 7-7 muestra cómo se programarían estas operaciones. Tenga en cuenta que el LD r14, (r15) está programado en la instrucción antes de la operación SUB r16, r14, r7 a pesar de que la instrucción SUB aparece antes en el programa original y lee el registro de destino del LD. Debido a que las operaciones VLIW no sobrescriben sus valores de registro hasta que se completen, el valor anterior de r14 permanece disponible hasta 2 ciclos después de la instrucción que contiene los problemas LD, permitiendo que el SUB vea el valor anterior de r14 y genere el resultado correcto. Programar estas operaciones fuera de orden de esta manera permite que el programa se programe en menos instrucciones de las que sería posible. De forma similar, la operación ADD r9, r10, r11 está programada antes de la operación MUL r5, r1, r9, aunque estas operaciones podrían haberse colocado en la misma instrucción sin aumentar el número de instrucciones requeridas por el programa.

Figure 7: Ejemplo de ordenamiento VLIW

## 7.9 Técnicas de compilación para el paralelismo de nivel de instrucción

Los compiladores utilizan una amplia variedad de técnicas para mejorar el rendimiento de los programas compilados, incluida la propagación constante, la eliminación del código inactivo y la asignación de registros. Una discusión general de las optimizaciones del compilador está fuera del alcance de este libro, pero esta sección cubrirá el desenrollado de bucles, una optimización que aumenta significativamente el paralelismo de nivel de instrucción, describirá brevemente el pipeline de software, otra técnica de compilación utilizada para mejorar el rendimiento.

## 7.9.1 DESPLIEGUE DE BUCLES

Las iteraciones de ciclo individuales tienden a tener un paralelismo de nivel de instrucción relativamente bajo porque a menudo contienen cadenas de instrucciones dependientes y por el número limitado de instrucciones entre ramas. El despliegue de bucles corrige esta limitación al transformar un bucle con N iteraciones en un bucle con iteraciones N / M, donde cada iteración en el nuevo bucle realiza el trabajo de M iteraciones del bucle anterior. Esto aumenta la cantidad de instrucciones entre las ramas, dando al compilador y al hardware más oportunidades para encontrar el paralelismo a nivel de instrucción. Además, si las iteraciones del bucle original son independientes o contienen solo unos pocos cómputos dependientes, el despliegue del bucle puede crear múltiples cadenas de instrucciones dependientes donde solo existía una cadena antes de desenrollarse, aumentando también la capacidad del sistema para explotar el paralelismo a nivel de instrucción .

---

## Página 18

La Figura 7-8 muestra un ejemplo de lenguaje C de desenrollado de bucle. El bucle original itera a través de las matrices de origen un elemento a la vez, calcula la suma de los elementos correspondientes en las matrices fuente y almacena el resultado en la matriz de destino. El bucle desenrollado recorre las matrices en dos elementos por iteración, realizando el trabajo de dos iteraciones del bucle original en cada iteración del bucle desenrollado. En este ejemplo, el ciclo se ha desenrollado dos veces. El bucle original podría haberse desenrollado cuatro veces agregando 4 al índice de bucle i en cada iteración y realizando el trabajo de cuatro iteraciones originales en cada iteración del bucle desenrollado.

Figure 8: Ejemplo de desenrollado de bucle en lenguaje C

<!-- figura -->

Este ejemplo también ilustra otra ventaja del desenrollado de bucles: la reducción en la sobrecarga del bucle. Al desenrollar el bucle original dos veces, reducimos el número de iteraciones del bucle de 100 a 50. Esto reduce a la mitad el número de instrucciones de bifurcación condicional que se deben ejecutar al final de las iteraciones del bucle, reduciendo el número total de instrucciones que el sistema necesita ejecutarse durante el ciclo además de exponer más paralelismo de nivel de instrucción. Por lo tanto, el desenrollado de bucles puede ser beneficioso incluso en procesadores puramente secuenciales, aunque sus bene ficios son más significativos en los procesadores ILP.

La figura 7-9 muestra cómo el ciclo de la figura 7-8 podría implementarse en lenguaje ensamblador, y cómo un compilador podría desenrollar el ciclo y programarlo para una ejecución rápida en un procesador superescalar con tipos de datos de 32 bits. Incluso en el bucle original, el compilador ha programado el código para exponer tanto ILP como sea posible colocando ambas cargas iniciales por delante de cualquiera de los ADD que incrementan los punteros, y realizando los incrementos del puntero por delante del ADD que implementan a [i] = b[i] + c[i]. Organizar instrucciones de manera que las instrucciones independientes estén juntas en el programa facilita que el hardware en un procesador superescalar ubique el paralelismo a nivel de instrucción, mientras que coloca los incrementos de puntero entre las cargas y el cálculo de a[i] aumenta el número de operaciones entre las cargas y el uso de sus resultados, por lo que es más probable que las cargas se completen antes de que se necesiten sus resultados.

---

## Página 19

El ciclo desenrollado comienza con tres adiciones para generar punteros a a [i] + 1, b[i] + 1 y c[i] + 1. Mantener estos punteros en registros separados desde los punteros a a[i], b[i] y c[i] permite que las cargas y las reservas hasta el i-ésimo y i + 1 elementos de cada matriz se hagan en paralelo, en lugar de tener para incrementar cada puntero entre referencias de memoria. Este bloque inicial de instrucciones de configuración para el ciclo desenrollado se denomina preámbulo del ciclo. En el cuerpo del bucle, el compilador ha colocado todas las cargas en un bloque, seguido de todos los incrementos del puntero, luego el cálculo de a[i] y a[i] + 1, y finalmente los "stores" y la rama de bucle. Esto maximiza tanto el paralelismo como el tiempo para que las cargas se completen.

En el ejemplo que hemos estudiado hasta ahora, el número de iteraciones del bucle original fue uniformemente divisible por el grado de desenrollado del bucle, lo que facilita el desenrollado del mismo. Sin embargo, en muchos casos, el número de iteraciones de bucle no es divisible por el grado de desenrollamiento, o no se conoce en tiempo de compilación, por lo que es más difícil desenrollar el bucle. Por ejemplo, el compilador podría desear desenrollar el bucle de la figura 7-8 ocho veces, o el número de iteraciones podría ser un parámetro de entrada para el procedimiento que contiene el bucle.

En estos casos, el compilador genera dos bucles. El primer bucle es una versión desenrollada del bucle original, y se ejecuta hasta que el número de iteraciones restantes sea menor que el grado de desenrollado del bucle. El segundo ciclo luego ejecuta las iteraciones restantes una a la vez. En los bucles donde el número de iteraciones no se conoce al comienzo del bucle, como un bucle que recorre una cadena buscando el carácter de final de cadena, se vuelve mucho más difícil desenrollar el bucle y se requieren técnicas más sofisticadas .

La figura 7-10 muestra cómo el bucle de la figura 7-8 se desenrollaría ocho veces. El primer ciclo pasa por las iteraciones de a ocho a la vez, hasta que quedan menos de ocho iteraciones (detectadas cuando i+8 &gt;= 100). El segundo ciclo comienza en la siguiente iteración y avanza por las iteraciones restantes de a una por vez. Como i es una variable entera, el cálculo i = ((100/8) × 8) no establece i en 100. El cómputo entero 100/8 genera solo la parte entera del cociente (descartando el resto), y multiplicando ese valor el resultado por 8 da el múltiplo más grande de 8 que es menor que 100 (96), que es donde el segundo ciclo debe comenzar sus iteraciones.

---

## Página 20

## Unrolled Loop

Figure 9: Ejemplo de desenrollado de bucle en lenguaje ensamblador

<!-- figura -->

## Unrolled Loop

Figure 10: Desenrollado de bucle impar

<!-- figura -->

## 7.9.2 TUBER ÍAS DE SOFTWARE

El despliegue de bucles mejora el rendimiento al aumentar el número de operaciones independientes dentro de una iteración de bucle. Otra optimización, la tubería de software, mejora el rendimiento al distribuir cada iteración del bucle original sobre múltiples iteraciones del bucle canalizado, de modo que cada iteración del bucle nuevo realiza parte del trabajo de múltiples iteraciones del bucle original. Por ejemplo, un bucle que obtuvo b[i] y c[i] de la memoria, los agregó juntos para generar a[i], y escribió a[i] de nuevo en la memoria, de modo que cada interacción primero escribió a[i−1]. a la memoria, luego se calculó a[i] en base a los valores de b[ i ] y c[ i ] que se obtuvieron en la última iteración, y finalmente se obtuvieron b[i + 1] y c[i + 1] de la memoria para prepararse para la siguiente iteración . Por lo tanto, el trabajo de calcular un elemento dado de la matriz a[] se distribuye en tres iteraciones del nuevo ciclo.

---

## Página 21

Intercalar partes de iteraciones de bucle diferentes de esta manera aumenta el paralelismo de nivel de instrucción de forma muy similar a como lo hace el desenrollado de bucle. También aumenta el número de instrucciones entre el cálculo de un valor y su uso, por lo que es más probable que el valor esté listo antes de que sea necesario. Muchos compiladores combinan el "pipelining" de software y el despliegue de bucles para aumentar el paralelismo de nivel de instrucción más allá de lo posible aplicando cualquiera de las optimizaciones de forma individual.

## 7.10 Resumen

La explotación del paralelismo a nivel de instrucción puede mejorar enormemente el rendimiento de un procesador al permitir que se ejecuten instrucciones independientes al mismo tiempo. El rendimiento de un procesador ILP en un programa dado está limitado por varios factores. El número de unidades de ejecución en el procesador determina la cantidad máxima de instrucciones que el procesador puede ejecutar simultáneamente. Las dependencias de instrucciones limitan la cantidad de paralelismo de nivel de instrucción disponible en el programa. Esta limitación es particularmente importante para procesadores superescalares en orden, porque un par de instrucciones dependientes puede detener todas las instrucciones restantes en el programa. Finalmente, el paralelismo a nivel de instrucción puede verse limitado por restricciones en la ventana de instrucciones que el sistema puede examinar para encontrar instrucciones que puedan ejecutarse en paralelo.

En este capítulo, hemos cubierto las dos arquitecturas más comunes para el paralelismo de nivel de instrucción: procesadores superescalares y procesadores VLIW. Los procesadores VLIW confían en el compilador para programar instrucciones para la ejecución en paralelo al colocar múltiples operaciones en una sola palabra larga de instrucciones. Todas las operaciones en una instrucción VLIW se ejecutan en el mismo ciclo, lo que permite al compilador controlar qué instrucciones se ejecutan en cualquier ciclo dado. Los procesadores VLIW pueden ser relativamente simples, lo que les permite implementarse a altas velocidades de reloj, pero en general no pueden mantener la compatibilidad entre generaciones porque cualquier cambio en la implementación del procesador requiere que los programas se vuelvan a compilar para que se ejecuten correctamente.

Los procesadores superescalares, por otro lado, contienen hardware que examina un programa secuencial para localizar instrucciones que se pueden ejecutar en paralelo. Esto les permite mantener la compatibilidad entre generaciones y lograr aceleraciones en los programas que se compilaron para procesadores secuenciales, pero tienen una ventana de instrucciones limitada que el hardware examina para seleccionar instrucciones que se pueden ejecutar en paralelo, lo que puede reducir el rendimiento.

---

## Página 22

Se discutieron dos técnicas de hardware para mejorar el rendimiento de los procesadores superescalares. La ejecución fuera de orden permite que el procesador ejecute las instrucciones en cualquier orden que no cambie el resultado del programa. Esto mejora el rendimiento al evitar que las instrucciones dependientes detengan la ejecución de instrucciones posteriores independientes. El cambio de nombre de registro rompe los peligros WAW y WAR al mapear el conjunto de registro de arquitectura del procesador en un conjunto de registro de hardware más grande, permitiendo que se ejecuten más instrucciones en paralelo.

Finalmente, se discutieron brevemente las técnicas de compilación para los procesadores ILP. En particular, se analizó en detalle la optimización de desenrollado de bucle, que fusiona varias iteraciones de un bucle original en una iteración para mejorar el paralelismo a nivel de instrucción. Los buenos compiladores son cruciales para el rendimiento de los procesadores VLIW y superescalares.

El paralelismo a nivel de instrucción continuará siendo una técnica importante para mejorar el rendimiento en el futuro. A medida que las tecnologías de fabricación avanzan, la cantidad de tiempo requerido para que cada unidad de ejecución se comunique con el archivo de registro del procesador y la lógica de problemas de instrucción puede limitar el rendimiento, requiriendo arquitecturas más avanzadas que distribuyan estos recursos en varios módulos más pequeños que se ubican cerca. Este estilo de arquitectura de procesador es un área activa de investigación, y la próxima década debería ver cambios sustanciales en la forma en que se construyen los procesadores de nivel de instrucción.
