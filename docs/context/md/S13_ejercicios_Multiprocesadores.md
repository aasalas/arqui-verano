<!-- Fuente: docs/context/presentaciones/Semana_13/ejercicios_Multiprocesadores.pdf | Docling, ocr=True -->
# ejercicios_Multiprocesadores

## Página 1

## 1. Enunciados de los ejercicios

Problema 12.1: Costos de comunicación y sincronización

Explica por qué los costos de comunicación y sincronización hacen que muchos programas logren speedups inferiores al lineal en multiprocesadores.

Problema 12.2: Balanceo de carga

Explica por qué un mal balanceo de carga conduce a un speedup menor que el lineal.

Problema 12.3: Costo de sincronización

Un programa ejecuta repetidamente un bucle que tiene 120 iteraciones. Cada iteración toma 10,000 ciclos. En sistemas multiprocesador, se requieren 50,000 ciclos para sincronizar los procesadores una vez que todas las iteraciones del bucle han finalizado.

- a. ¿Cuál es el tiempo de ejecución de cada bucle en un sistema de un solo procesador?
- b. ¿Cuál es el tiempo de ejecución de cada bucle en un sistema de 2 procesadores y cuál es el speedup en comparación con el sistema de un solo procesador?
- c. ¿Cuál es el tiempo de ejecución de cada bucle en un sistema de 4 procesadores y cuál es el speedup en comparación con el sistema de un solo procesador?

## Problema 12.4: Tiempo de comunicación

Asume los mismos parámetros para el programa que en el Problema 12.3, pero ignora el tiempo de sincronización. En su lugar, asume que cada iteración tiene un costo de comunicación fijo de 500 ciclos por procesador en el sistema (es decir, 1000 ciclos por iteración en un sistema de dos procesadores más 500 ciclos por iteración por cada procesador adicional). ¿Cuál sería el speedup si el programa se ejecutara en un sistema con dos, cuatro u ocho procesadores?

## Problema 12.5: Balanceo de carga

Un programa consta de cinco tareas, con tiempos de ejecución de 2000, 4000, 6000, 8000 y 10,000 ciclos. No es posible dividir la ejecución de una tarea entre múltiples procesadores, pero no hay costos de comunicación o sincronización. Si las tareas se distribuyen entre los procesadores para lograr el menor tiempo de ejecución, ¿cuál es el speedup al ejecutar el programa en:

- a. Dos procesadores
- b. Cuatro procesadores

---

## Página 2

- c. Ocho procesadores

Problema 12.6: Speedup superlineal

Un programa hace referencia a 280 KB de datos. Cuando se ejecuta en un multiprocesador, muestra un speedup menor que el lineal con dos o cuatro procesadores, pero un speedup superlineal con ocho. ¿Cuál es la explicación más probable para el speedup superlineal si cada procesador tiene 64 KB de caché?

Problema 12.7: Sistemas de paso de mensajes (I)

Un programa de paso de mensajes se ejecuta en dos procesadores. En este sistema, el retardo desde que se envía un mensaje hasta que está disponible para ser recibido en el procesador de destino es de 1000 ciclos, y se necesitan 500 ciclos para completar un a operación de RECEPCIÓN si el mensaje que se recibe está disponible.

- a. ¿Cuál es el retardo mínimo posible entre que se envía un mensaje y que el contenido del mensaje está disponible para su uso por el programa en el procesador de destino?
- b. En el ciclo 100, el programa que se ejecuta en el procesador 0 envía un mensaje al procesador 1. En el ciclo 200, el programa que se ejecuta en el procesador 1 ejecuta una operación de RECEPCIÓN para recibir el mensaje. ¿Cuándo se completa la RECEPCIÓN?
- c. ¿Cuándo se completaría la operación de RECEPCIÓN de la parte b de este ejercicio si el programa que se ejecuta en el procesador 1 ejecutara la RECEPCIÓN en el ciclo 2000 en lugar del ciclo 200?

Problema 12.8: Paso de mensajes (II)

Un programa de paso de mensajes que se ejecuta en dos procesadores realiza la siguiente secuencia de tareas:

## Procesador 0

1. Computar durante 1000 ciclos
2. Recibir mensaje 1
3. Computar durante 2000 ciclos
4. Enviar mensaje 2 al procesador 1
5. Computar durante 5000 ciclos

## Procesador 1

1. Computar durante 500 ciclos
2. Enviar mensaje 1 al procesador 0

---

## Página 3

3. Computar durante 500 ciclos
4. Recibir mensaje 2
5. Computar durante 7000 ciclos

¿Cuál es el tiempo total de ejecución de este programa (es decir, cuándo finaliza la última tarea en el procesador que tarda más)? Utiliza los parámetros de tiempo de mensaje del Problema 12.7. Para este problema, asume que un procesador que envía un mensaje está ocupado durante todo el tiempo de 1000 ciclos que tarda el mensaje en llegar al procesador de destino.

## Problema 12.9: Protocolo MESI (I)

Un sistema de memoria compartida de cuatro procesadores implementa el protocolo MESI para la coherencia de caché. Para la siguiente secuencia de referencias de memoria, muestra el estado de la línea que contiene la variable a en la caché de cada procesador después de que se resuelva cada referencia. Todos los procesadores comienzan con la línea que contiene a en estado inválido en su caché.

## Operaciones:

1. leer a (procesador 0)
2. leer a (procesador 1)
3. leer a (procesador 2)
4. escribir a (procesador 3)
5. leer a (procesador 0)

## Problema 12.10: Protocolo MESI (II)

Supón que el protocolo utilizado en el sistema del Problema 12.9 devolviera una copia compartida en lugar de una copia exclusiva cuando se lee una ubicación que no está en la caché de ningún procesador. ¿Cuál sería entonces el estado de la ubicación de memoria que contiene a después de cada operación de ese ejercicio?

## Problema 12.11: Protocolos basados en actualización (I)

Para la secuencia de operaciones del Problema 12.9, muestra el estado de la línea en cada procesador si se utiliza un protocolo de memoria compartida basado en actualización. Asume que el protocolo de memoria compartida tiene tres estados: inválido, para cuando el nodo no tiene copia de la línea; exclusivo, cuando el nodo es el único que tiene una copia de la línea; y compartido, cuando varios nodos tienen copias de la línea.

Problema 12.12: Protocolos basados en actualización (II)

En la secuencia de operaciones del Problema 12.11, ¿cuántos mensajes de actualización se requieren? Cuenta un mensaje de actualización por cada nodo al que se le deba informar sobre el nuevo valor de una ubicación. (Esto modela la ejecución de un protocolo basado en actualización en un sistema con una red que solo permite la comunicación punto a punto. Los sistemas que admiten la difusión de datos a todos los nodos, como los multiprocesadores basados en bus, pueden requerir menos mensajes de actualización).

---

## Página 4

Problema 12.13: Modelos de consistencia

- a. Sugiere algunas explicaciones de por qué los modelos de consistencia relajada podrían permitir un mayor rendimiento que los modelos de consistencia fuerte.
- b. ¿Por qué es más difícil programar para modelos de consistencia relajada que para modelos de consistencia fuerte? (Nota: esta es una pregunta más abierta que la mayoría de las que se encuentran en este texto, y no una para la que se pueda encontrar una respuesta concreta en el capítulo).

Problema 12.14: Memoria compartida vs. Paso de mensajes

Para programas con cada uno de los siguientes conjuntos de características, ¿sería una mejor opción un multiprocesador de memoria compartida o un multiprocesador de paso de mensajes, siendo todos los demás factores iguales?

- a. Los valores tienden a calcularse mucho antes de ser utilizados.
- b. La estructura de control es muy complicada, lo que dificulta predecir qué datos necesitará cada procesador.

## 2. Respuestas de los ejercicios

Respuesta 12.1: Costos de comunicación y sincronización

Una forma de verlo es que los costos de sincronización y comunicación son trabajo adicional que la versión paralela del programa tiene que hacer y que la versión secuencial (de un procesador) no tenía que hacer. Por lo tanto, el trabajo total que tiene que hacer la versión multiprocesador de un programa es la suma del trabajo que tenía que hacer el programa secuencial más los tiempos de sincronización y comunicación. Cuando este trabajo total se divide entre los n procesadores en un multiprocesador, cada procesador tiene más trabajo que hacer que 1/n del programa original, por lo que el speedup total es menor que n.

Respuesta 12.2: Balanceo de carga

En un multiprocesador, un programa no finaliza hasta que cada procesador ha completado su parte del programa general. Si un programa está mal balanceado en carga, algunos de los procesadores tienen más de su parte de trabajo que hacer, por lo que tardan más en completar su porción del programa de lo que tardarían si el trabajo estuviera dividido equitativamente, lo que significa que el tiempo de ejecución general del programa es más largo de lo que sería con una división equitativa del trabajo.

---

## Página 5

Respuesta 12.3: Costo de sincronización

- a. 120 iteraciones × 10,000 ciclos = 1,200,000 ciclos.
- b. En un sistema de dos procesadores, cada procesador manejaría 60 iteraciones, para un tiempo base de ejecución de 600,000 ciclos. Añadiendo el tiempo de comunicación se obtiene un tiempo de ejecución de 650,000 ciclos y un speedup de 1.85.
- c. Cada procesador ejecuta 30 iteraciones, para un tiempo de ejecución de 350,000 ciclos y un speedup de 3.43.

## Respuesta 12.4: Tiempo de comunicación

- Dos procesadores: Cada procesador ejecuta 60 iteraciones. Cada iteración tiene un tiempo base de 10,000 ciclos, más 1000 ciclos de comunicación, para un tiempo total de ejecución de 660,000 ciclos y un speedup de 1.82 .
- Cuatro procesadores: Cada procesador ejecuta 30 iteraciones, y el costo de comunicación por iteración es de 2000 ciclos, por lo que el tiempo de ejecución es de 360,000 ciclos y el speedup es de 3.33 .
- Ocho procesadores: El tiempo de comunicación es de 4000 ciclos por iteración, hay 15 iteraciones por procesador, y el tiempo de ejecución es de 210,000 ciclos. Esto da un speedup de 5.71 .

Respuesta 12.5: Balanceo de carga

En un procesador, el tiempo de ejecución del programa es de 30,000 ciclos, la suma de los tiempos de ejecución de las tareas.

- a. La división más equitativa de tareas entre los procesadores asigna 16,000 ciclos de trabajo a un procesador y 14,000 al otro, por lo que el tiempo de ejecución en dos procesadores es de 16,000 ciclos, lo que da un speedup de 1.875.
- b. En cuatro procesadores, la distribución de tareas más equitativa asigna 10,000 ciclos de trabajo a un procesador, 8000 al segundo y 6000 a cada uno de los otros dos. Esto da un tiempo de ejecución de 10,000 ciclos, para un speedup de 3.
- c. En una máquina de ocho procesadores, la mejor división es asignar una tarea a cada procesador (dejando tres sin trabajo), lo que da un tiempo de ejecución de 10,000 ciclos (limitado por la tarea más larga) y un speedup de 3.

Respuesta 12.6: Speedup superlineal La explicación más probable es el aumento de la cantidad de caché en el sistema multiprocesador. Con uno, dos o cuatro procesadores, la cantidad total de caché es menor que la cantidad de datos referenciados. Con ocho procesadores, hay un total de 512 KB de caché en el sistema, que es mayor que los 280 KB de datos referenciados por el programa. Por lo tanto, el conjunto de datos completo puede caber en la caché en ocho procesadores, mejorando el rendimiento y permitiendo un speedup superlineal.

---

## Página 6

Respuesta 12.7: Sistemas de paso de mensajes (I)

- a. 1500 ciclos. Se necesitan 1000 ciclos para que el mensaje llegue al procesador de destino, y otros 500 para que sea recibido por el programa que se ejecuta en el procesador de destino.
- b. La forma de abordar este problema es darse cuenta de que la operación de RECEPCIÓN se bloquea hasta que el mensaje llega al procesador 1, y luego tarda 500 ciclos en completarse. Como el mensaje se envió en el ciclo 100, llega al procesador 1 en el ciclo 1100, y la RECEPCIÓN se completa en el ciclo 1600.
- c. En este caso, el mensaje todavía llega al procesador 1 en el ciclo 1100, ya que se envió en el ciclo 100. Sin embargo, el programa que se ejecuta en el procesador 1 espera hasta el ciclo 2000 para ejecutar la operación de RECEPCIÓN. Dado que el mensaje que se está recibiendo ya ha llegado al procesador 1 cuando se ejecuta la RECEPCIÓN, la RECEPCIÓN se completa en 500 ciclos, en el ciclo 2500.

## Respuesta 12.8: Paso de mensajes (II)

El mejor enfoque para este problema es hacer un seguimiento de cómo avanzan los eventos en cada procesador. Ambos procesadores comienzan al mismo tiempo. En el ciclo 500, el procesador 1 envía el mensaje 1 al procesador 2, que llega en el ciclo 1500. El procesador 1 luego computa durante 500 ciclos e intenta recibir el mensaje 2 en el ciclo 2000. El procesador 0 intenta comenzar a recibir el mensaje 1 en el ciclo 1000, pero no llega hasta el ciclo 1500, por lo que la RECEPCIÓN se completa en el ciclo 2000. El procesador 1 luego computa durante 2000 ciclos y envía el mensaje 2 a partir del ciclo 4000, que llega en el ciclo 5000. El procesador 0 luego computa durante 5000 ciclos, completando su tarea en el ciclo 10,000. Mientras tanto, el procesador 1 ha estado esperando el mensaje 2 desde el ciclo 2000, y la RECEPCIÓN finalmente se completa en el ciclo 5500. El procesador 1 luego computa durante 7000 ciclos, terminando en el ciclo 12,500. El tiempo total de ejecución del programa es el mayor de los tiempos de ejecución en los dos procesadores, por lo que el tiempo de ejecución es 12,500 ciclos.

## Respuesta 12.9: Protocolo MESI (I)

---

## Página 7

Respuesta 12.11: Protocolos basados en actualización (I)

<!-- figura -->

---

## Página 8

Respuesta 12.12: Protocolos basados en actualización (II)

<!-- figura -->

| Operación      |    |    | Procesador 0 Procesador 1 Procesador 2 Procesador 3   |    |
|----------------|----|----|-------------------------------------------------------|----|
| P0 lee a       | E  | I  | I                                                     | I  |
| P1 lee a       | S  | S  | I                                                     | I  |
| P2 lee a       | S  | S  | S                                                     | I  |
| P3 escribe a S |    | S  | S                                                     | S  |
| P0 lee a       | S  | S  | S                                                     | S  |

Los mensajes de actualización solo ocurren cuando se escribe una ubicación, y solo hay una escritura en la secuencia de operaciones (la escritura en a por el procesador 3). En el momento en que ocurre la escritura, otros tres procesadores tienen copias de a, por lo que se deben enviar mensajes de actualización a cada uno de ellos. Por lo tanto, se requieren tres mensajes de actualización.

## Respuesta 12.13: Modelos de consistencia

a. Los modelos de consistencia fuerte requieren que todos los procesadores vean la misma vista de la memoria en todo momento, lo que requiere que cualquier cambio en la memoria se haga visible en todas partes del multiprocesador a la vez. Esto puede requerir una gran cantidad de mensajes si los cambios en una ubicación dada son frecuentes. En contraste, los modelos de consistencia relajada generalmente solo requieren que las vistas de memoria de diferentes procesadores se hagan consistentes en momentos específicos, como cuando lo solicita el programa. Esto significa que las operaciones de memoria ejecutadas en un procesador solo necesitan hacerse visibles para los otros procesadores cuando el programa lo solicita, lo que puede reducir la cantidad de comunicación requerida. Por ejemplo, si un procesador dado realizara 10 escrituras en una ubicación particular entre los momentos en que el programa solicitó que la memoria se hiciera consistente, solo el valor final de la ubicación tendría que transmitirse a los otros procesadores a través de mensajes de actualización o invalidaciones de línea de caché. En un modelo de consistencia de memoria fuerte, las 10 escrituras tendrían que hacerse visibles para otros procesadores, lo que requeriría más comunicación.

---

## Página 9

- b. La principal complejidad adicional involucrada en la programación para un modelo de consistencia fuerte es que el programador debe decidir cuándo debe hacerse consistente la memoria y colocar en el programa las solicitudes para que la memoria se haga consistente. Además, es posible que diferentes procesadores tengan diferentes valores para una ubicación de memoria que se ha escrito desde la última solicitud de que la memoria se haga consistente. Esto puede llevar a errores si el programador no tiene cuidado.

## Respuesta 12.14: Memoria compartida vs. Paso de mensajes

- a. En este caso, un sistema de paso de mensajes probablemente ofrecería un mejor rendimiento porque un sistema de paso de mensajes podría enviar valores a los procesadores que los necesitarán cuando se calculen los valores, de modo que los valores lleguen a sus destinos antes de que se necesiten. Esto oculta el retardo de comunicación a los procesadores que necesitan los valores, mejorando el rendimiento. En contraste, un sistema de memoria compartida solo comunica datos cuando un procesador los solicita, por lo que el programa solicitante debe esperar a que se envíen los datos antes de poder continuar.
- b. Un sistema de memoria compartida probablemente sería mejor para este programa, porque comunica implícitamente datos a los procesadores a medida que los referencian. El programador no tiene que ser capaz de predecir toda la comunicación requerida por el programa, lo que puede ser muy difícil en aplicaciones irregulares. Para implementar un programa como este en un sistema de paso de mensajes, el programador tendría que enviar todos los valores de datos a cualquier procesador que pudiera necesitarlos o hacer que los programas soliciten datos a los procesadores que los tienen cuando los necesiten. Enviar datos a cualquier procesador que pueda necesitarlos resulta en una comunicación innecesaria, mientras que hacer que los programas soliciten los datos que necesitan convierte efectivamente el sistema de paso de mensajes en un sistema de memoria compartida, excepto que los programas deben manejar explícitamente las solicitudes en lugar de depender del hardware para manejarlas.
