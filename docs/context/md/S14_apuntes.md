<!-- Fuente: docs/context/presentaciones/Semana_14/apuntes.pdf | Docling, ocr=True -->
# apuntes

## Página 1

## Capítulo 2: Gestión de Procesos

Toda actividad en un sistema informático se centra en la ejecución de las instrucciones de los programas informáticos. El término proceso se refiere a un conjunto de instrucciones de máquina en ejecución. Las instrucciones en sí mismas son una entidad estática. Existen en papel, en un archivo o incluso como una idea conceptual en la mente de un individuo. Un proceso es ese conjunto de instrucciones que cobra vida, una entidad dinámica que realiza acciones según lo prescrito por el código.

Asociado a un proceso se encuentra su código, sus datos, los recursos operativos asignados a él y uno o más hilos (threads) de ejecución. Un hilo es un flujo de ejecución a través del código del proceso, con su propio contador de programa, registros del sistema y pila (stack).

Los sistemas operativos se pueden clasificar en uno de tres tipos de sistemas: de un solo proceso y un solo hilo, multiproceso de un solo hilo, o multiproceso multihilo. La disposición más simple es la de un solo proceso y un solo hilo, donde solo un proceso puede ejecutarse a la vez. Una vez que un proceso se asigna a la CPU, dicho proceso se ejecuta hasta su finalización antes de que cualquier otro proceso pueda ejecutarse. DOS es un ejemplo de un sistema operativo de un solo proceso y un solo hilo.

Los sistemas de multiprocesamiento son mucho más prácticos. Permiten a los usuarios realizar múltiples tareas concurrentes y hacen un uso más eficiente de los recursos informáticos. Las CPUs se ejecutan mucho más rápido que los dispositivos de E/S. Se pueden ejecutar millones de instrucciones en el tiempo que puede tardar en satisfacerse una sola solicitud de E/S. En un entorno de un solo proceso, la CPU permanece inactiva, esperando a que se satisfaga la solicitud de E/S. Para un programa típico, la CPU podría estar inactiva el 50 % del tiempo. Los sistemas de multiprocesamiento permiten que la CPU sea compartida por múltiples procesos. El sistema intercala la ejecución de los procesos, dando a cada uno la oportunidad de utilizar periódicamente la CPU. Si un proceso está inactivo, esperando a que se satisfaga una solicitud de E/S, otro proceso que no esté esperando E/S puede ser asignado a la CPU. Con suficiente memoria y un ajuste cuidadoso, se puede lograr una utilización de la CPU cercana al 100 %.

En los sistemas multiproceso de un solo hilo, como Unix, una única entidad, el proceso, es el objeto sobre el cual se realizan tanto la asignación de recursos como la programación de la CPU. En los sistemas multiproceso multihilo, los recursos se asignan a los procesos, pero la programación de la CPU puede realizarse en función de los hilos. Windows 2000, Mach y Solaris son ejemplos de sistemas operativos multiproceso multihilo. Para diferenciar entre uno y múltiples hilos, el término tarea (task) a veces se usa para referirse a una entidad multihilo, mientras que un proceso pesado (heavyweight process) se refiere a una tarea con un solo hilo. Un hilo a veces se denomina proceso ligero (lightweight process).

---

## Página 2

En los primeros sistemas por lotes (batch), el término trabajo (job) se usaba para referirse a uno o más programas ejecutados secuencialmente y tratados por el sistema como una sola entidad. Un trabajo en ejecución es un proceso, y los términos a veces se usan indistintamente.

## 1. Programación de Procesos

En los sistemas de multiprocesamiento, la programación (scheduling) se utiliza para determinar qué proceso recibe el control de la CPU. La programación se puede dividir en tres fases: a largo plazo, a medio plazo y a corto plazo. La programación a largo plazo, o programación de trabajos, determina qué trabajos o procesos pueden competir por los recursos del sistema. Típicamente, una vez que el planificador de trabajos activa un trabajo, este permanece activo hasta que termina. El objetivo principal del planificador de trabajos es proporcionar al planificador a medio plazo un número adecuado de trabajos. Muy pocos trabajos, y la CPU puede quedar inactiva porque todos los trabajos están bloqueados. Demasiados trabajos, y el sistema de gestión de memoria se sobrecarga, degradando la eficiencia del sistema.

El planificador a medio plazo, o intercambiador (swapper ), intercambia procesos dentro y fuera de la memoria. Cualquier sistema de gestión de memoria que admita el multiprocesamiento puede utilizar el intercambio para permitir que más procesos compartan un sistema de los que físicamente caben en la memoria. Incluso los sistemas de gestión de memoria como la paginación pueden intercambiar todo un proceso fuera de la memoria para limitar el número de procesos que compiten por la memoria.

El planificador a corto plazo, o despachador (dispatcher ), asigna la CPU a un proceso que está cargado en la memoria principal y listo para ejecutarse. Típicamente, el despachador asigna la CPU por una cantidad máxima de tiempo fija. Un proceso que debe liberar la CPU después de agotar su espacio de tiempo regresa al grupo de procesos del cual el despachador selecciona el proceso a ejecutar. En los sistemas multihilo, existen una variedad de opciones para la programación a corto plazo. En lugar de programar procesos, el planificador a corto plazo puede programar hilos. Sin embargo, la programación a corto plazo también puede ser una programación de dos niveles: programación de hilos dentro de la programación de procesos. Dado que los hilos dentro de un proceso comparten memoria y otros recursos, la sobrecarga requerida para cambiar entre hilos en un proceso es menor que la sobrecarga cuando se cambia entre procesos pesados (o hilos en diferentes procesos).

## 2. Estado del Proceso

En su forma más simple, la programación puede consistir solo en programación a corto plazo. En tal sistema, un proceso existe en uno de cuatro estados.

- Bloqueado: Un proceso que está esperando a que ocurra algún evento antes de poder continuar ejecutándose. Con mayor frecuencia, este evento es la finalización de una operación de E/S. Los procesos bloqueados no requieren los servicios de la CPU ya que su ejecución no puede continuar hasta que se complete el evento de bloqueo.

---

## Página 3

- Listo: Un proceso que no está asignado a una CPU pero que está listo para ejecutarse. Un proceso listo podría ejecutarse si se le asignara a una CPU.
- En ejecución: Un proceso que se está ejecutando en una CPU. Si el sistema tiene n CPUs, como máximo n procesos pueden estar en el estado de ejecución.
- Terminado: Un proceso que ha detenido su ejecución pero del cual el sistema operativo aún mantiene un registro (en Unix, estos se denominan procesos zombi). El sistema operativo puede desear retener información sobre un proceso terminado por varias razones: el proceso tiene una operación de E/S pendiente de finalización, tiene procesos hijos que aún se están ejecutando y el sistema necesita retener información sobre el proceso que los creó, o tiene un proceso padre o relacionado que en el futuro puede solicitar información sobre el proceso terminado.

La programación a medio plazo añade dos estados de proceso adicionales:

- Bloqueado-intercambiado: Un proceso que está esperando a que ocurra algún evento y ha sido intercambiado (swapped out) a la memoria secundaria.
- Listo-intercambiado: Un proceso que está listo para ejecutarse pero está intercambiado a la memoria secundaria. Un proceso listo-intercambiado no puede ser asignado a la CPU ya que no está en la memoria principal.

En los sistemas segmentados y paginados por demanda (que se analizan en el Capítulo 5), un proceso puede tener todas o algunas de sus páginas o segmentos intercambiados hacia afuera y, sin embargo, no estar en un estado de intercambio. La característica importante de un proceso en un estado de intercambio es su ausencia del grupo de procesos considerados para la asignación a una CPU por parte del planificador a corto plazo.

La programación a largo plazo añade el siguiente estado:

- Retenido: Un proceso que ha sido creado pero que no será considerado para su carga en memoria o para su ejecución. Típicamente, solo los procesos nuevos pueden convertirse en procesos retenidos. Una vez que un proceso deja el estado retenido, no regresa a él.

Dependiendo de la cantidad de planificadores implementados y, por lo tanto, de la cantidad de estados presentes, se pueden crear varios modelos de estados diferentes para describir el comportamiento de un sistema. La Figura 2-1 describe el modelo completo de siete estados y las transiciones que ocurren entre los estados

- Creación del Proceso → Retenido: Tras su creación, un proceso se pone en el estado retenido.
- Retenido → Listo-intercambiado o Retenido → Listo: Activa el proceso, poniendo otro proceso a disposición para su gestión por parte del planificador a medio plazo. Dado que puede haber memoria insuficiente para otro proceso intercambiado hacia adentro, los procesos retenidos pueden convertirse en procesos listos-intercambiados. Un sistema operativo tiene la opción de intercambiar hacia adentro cualquier proceso nuevo e intercambiar hacia afuera un proceso más antiguo si no hay suficiente memoria.

---

## Página 4

Figura 1: Diagrama de transición de estados de un proceso.

<!-- figura -->

- Listo-intercambiado → Listo: Un proceso se intercambia hacia adentro cuando queda disponible suficiente memoria para él. Esto puede suceder por varias razones: el planificador a medio plazo dejó espacio disponible al intercambiar hacia afuera otros procesos, los procesos liberaron memoria que se les había asignado previamente, los procesos terminaron liberando toda la memoria que se les asignó, o la cantidad de memoria asignada a varios procesos se reduce debido a condiciones cambiantes del sistema. Tenga en cuenta que en los sistemas segmentados y paginados por demanda, no es necesario que se asigne memoria a un proceso cuando se vuelve listo. Sin embargo, cuando el proceso entra en el estado de ejecución e intenta ejecutar una instrucción, se producirá un fallo y el proceso se bloqueará a medida que la página o segmento requerido se intercambie hacia adentro.
- Bloqueado-intercambiado → Bloqueado: Un sistema también puede decidir intercambiar hacia adentro procesos bloqueados, aunque no todos los sistemas operativos eligen realizar esta transición. De todos modos, un proceso bloqueado no puede ejecutarse, por lo que colocarlo en memoria parece desperdiciar ese recurso. En algunos contextos, la decisión puede ser apropiada: el proceso puede ser un proceso de alta prioridad o el sistema puede tener una carga ligera con una memoria disponible significativa no utilizada. En cualquier caso, mover un proceso bloqueado-intercambiado al estado bloqueado permite que el proceso se ejecute antes, una vez que se satisface la condición de bloqueo.
- Listo → Listo-intercambiado o Bloqueado → Bloqueado-intercambiado: El planificador a medio plazo intercambia procesos hacia afuera para liberar recursos de memoria para otros procesos. Esto se puede hacer porque otros procesos han solicitado memoria adicional o porque la cantidad de memoria que debe asignarse a varios procesos ha aumentado debido a condiciones cambiantes del sistema.
- Bloqueado-intercambiado → Listo-intercambiado o Bloqueado → Listo: Un proceso en uno de los estados bloqueados está esperando a que ocurra

---

## Página 5

algún evento. Cuando ocurre ese evento, el proceso se mueve al estado listo correspondiente.

- En ejecución → Listo: A los procesos se les asigna la CPU por un tiempo máximo o rodaja de tiempo. Si un proceso no se bloquea o no libera voluntariamente la CPU antes del final de su rodaja de tiempo, una interrupción por agotamiento del temporizador (TRO) transferirá el control al sistema operativo y al planificador a corto plazo. Luego, el planificador a corto plazo mueve el proceso al estado listo y elige qué proceso ejecutar a continuación. También es posible que la transición de un proceso de alta prioridad de un estado bloqueado a un estado listo haga que el planificador a corto plazo interrumpa a un proceso en ejecución de baja prioridad.
- Listo → En ejecución: Cuando no hay ningún proceso asignado a la CPU, el planificador a corto plazo selecciona el siguiente proceso en ejecución del grupo de procesos listos.
- En ejecución → Bloqueado: Las tareas como realizar operaciones de E/S, comunicarse con otros procesos o esperar en las condiciones del sistema están controladas por factores externos al proceso. En la mayoría de estos casos, la ejecución continua del proceso debe suspenderse en espera de la notificación de que la tarea se ha completado o de que ha ocurrido la condición especificada. Para evitar que la CPU quede inactiva mientras el proceso espera por un evento, el proceso se mueve al estado bloqueado para que la CPU pueda ser asignada a un proceso ejecutable.
- En ejecución → Terminado: Los procesos en ejecución terminan realizando alguna acción ilegal o completando normalmente la ejecución de su código.
- Cualquier Estado → Terminado: Aunque no se ilustra en la Figura 2-1, un proceso puede ser terminado por alguna acción externa al proceso. Independientemente del estado en el que se encuentre un proceso, el sistema operativo u otro proceso puede ser capaz de terminar el proceso, moviéndolo al estado terminado.

## 3. Criterios de Planificación

El objetivo de un algoritmo de programación es identificar el proceso cuya selección dará como resultado el "mejor" rendimiento posible del sistema. El mejor rendimiento es una evaluación subjetiva que comprende una mezcla de varios criterios de diversa importancia relativa. La política de programación determina la importancia de cada uno de los criterios. Se ha utilizado extensamente una serie de algoritmos para implementar una política de programación.

A continuación, se enumeran algunos criterios de programación comúnmente utilizados. En algunos casos, los diferentes criterios son complementarios; utilizan diferentes técnicas para medir las mismas características básicas de rendimiento. En otros casos, los criterios son contradictorios; mejorar el rendimiento según un criterio afectará negativamente al rendimiento medido por otro. Es imposible diseñar un algoritmo que optimice todos los criterios simultáneamente.

---

## Página 6

- Utilización de la CPU: El porcentaje de tiempo que la CPU está ejecutando un proceso. La carga del sistema afecta el nivel de utilización que se puede alcanzar; una alta utilización se logra más fácilmente en sistemas con mayor carga. La importancia de este criterio generalmente varía según el grado en que se comparte el sistema. En un sistema de un solo usuario, la utilización de la CPU es relativamente poco importante. En un sistema de tiempo compartido grande y costoso, puede ser la consideración principal.
- Utilización equilibrada: El porcentaje de tiempo que se utilizan todos los recursos. En lugar de solo evaluar la utilización de la CPU, también se consideran la utilización de la memoria, los dispositivos de E/S y otros recursos del sistema.
- Rendimiento: El número de procesos que el sistema puede ejecutar en un período de tiempo. La evaluación del rendimiento debe considerar la longitud promedio de un proceso. En sistemas con procesos largos, el rendimiento será menor que en sistemas con procesos cortos.
- Tiempo de retorno: El período de tiempo promedio que tarda en ejecutarse un proceso. El tiempo de retorno de un proceso incluye todo el tiempo que pasa en el sistema, y se puede calcular restando el momento en que se creó el proceso del momento en que terminó. El tiempo de retorno es inversamente proporcional al rendimiento.
- Tiempo de espera: El período de tiempo promedio que un proceso pasa esperando. Una deficiencia del tiempo de retorno como medida del rendimiento es que el tiempo que un proceso pasa computando productivamente aumenta el tiempo de retorno, lo que reduce la evaluación del rendimiento. El tiempo de espera presenta una medida de rendimiento más precisa porque no incluye el tiempo que un proceso se está ejecutando en la CPU o realizando E/S; incluye solo el tiempo que un proceso pasa esperando.
- Tiempo de respuesta: En los sistemas interactivos, el tiempo promedio que tarda el sistema en comenzar a responder a las entradas del usuario. En un sistema donde hay un diálogo entre el proceso y el usuario, el tiempo de retorno puede depender principalmente de la velocidad de las respuestas del usuario y ser relativamente poco importante. De mayor preocupación es la velocidad con la que el sistema responde a cada entrada del usuario.
- Predictibilidad: Falta de variabilidad en otras medidas de rendimiento. Los usuarios prefieren la coherencia. Por ejemplo, un sistema interactivo que responde de forma rutinaria en un segundo, pero que en ocasiones tarda 10 segundos en responder, puede ser visto de forma más negativa que un sistema que responde sistemáticamente en 2 segundos. Aunque el tiempo de respuesta promedio en el último sistema es mayor, los usuarios pueden preferir el sistema con mayor predictibilidad.
- Equidad: El grado en que a todos los procesos se les da la misma oportunidad de ejecutarse. En particular, no permitir que un proceso sufra inanición (starvation). Un proceso es víctima de inanición si se queda atascado en una cola de programación indefinidamente.

---

## Página 7

- Prioridades: Dar trato preferencial a los procesos con prioridades más altas.

## 4. Algoritmos de Planificación

En los primeros días de la informática, la programación era en su mayoría no apropiativa; un proceso retenía el control de la CPU hasta que el proceso se bloqueaba o terminaba. Este enfoque satisfizo adecuadamente las necesidades de los trabajos por lotes donde el tiempo de respuesta era de poca o ninguna preocupación. En los sistemas interactivos de hoy en día, se utiliza la programación apropiativa. El planificador puede interrumpir (preempt) un proceso antes de que se bloquee o termine, con el fin de asignar la CPU a otro proceso. Esto es una necesidad en un sistema interactivo, donde la ejecución prolongada sin E/S por parte de un proceso podría monopolizar la CPU, no dando a los procesos en la cola de listos la oportunidad de responder a las entradas de sus usuarios. Seis algoritmos de programación han tenido un uso generalizado.

## 4.1. PRIMERO EN LLEGAR, PRIMERO EN SER SERVIDO (FCFS)

El algoritmo de programación más simple es Primero en Llegar, Primero en ser Servido (First-Come First-Served, FCFS). Los trabajos se programan en el orden en que se reciben. FCFS es no apropiativo. La implementación se logra fácilmente mediante la implementación de una cola de los procesos a ser programados o almacenando la hora en que se recibió el proceso y seleccionando el proceso con la hora más temprana.

FCFS tiende a favorecer a los procesos limitados por CPU (CPU-bound). Considere un sistema con un proceso limitado por CPU y un número de procesos limitados por E/S (I/O-bound). Los procesos limitados por E/S tenderán a ejecutarse brevemente y luego se bloquearán por E/S. Un proceso limitado por CPU en el estado listo no debería tener que esperar mucho antes de hacerse ejecutable. El sistema se encontrará con frecuencia con todos los procesos limitados por E/S bloqueados y el proceso limitado por CPU en ejecución. A medida que se completan las operaciones de E/S, la cola de listos se llena con los procesos limitados por E/S. Su tiempo de espera aumenta mientras que la utilización de los dispositivos de E/S se desploma.

Bajo algunas circunstancias, la utilización de la CPU también puede verse afectada. En la situación descrita anteriormente, una vez que un proceso limitado por CPU emite una solicitud de E/S, la CPU puede volver a procesar todos los procesos limitados por E/S. Si su procesamiento se completa antes de que se complete la E/S del proceso limitado por CPU, la CPU se queda inactiva. Un algoritmo que proporcione una mejor combinación de procesamiento limitado por CPU y limitado por E/S por lo general funciona mejor que FCFS.

## 4.2. TRABAJO MAS CORTO PRIMERO (SJF)

El Trabajo Más Corto Primero (Shortest Job First, SJF) es otro algoritmo no apropiativo. Selecciona el trabajo (proceso) con el tiempo de procesamiento esperado más corto. En caso de empate, se puede utilizar la programación por orden de llegada. Originalmente implementado en un entorno de procesamiento por lotes, SJF dependía de una estimación de tiempo proporcionada con el trabajo por lotes.

---

## Página 8

SJF ha sido modificado para su uso en la programación a corto plazo en un entorno interactivo. El algoritmo basa su decisión en el tiempo de ráfaga (burst) del procesador esperado. El tiempo de ráfaga esperado se puede calcular como un promedio simple de los tiempos de ráfaga anteriores del proceso o como un promedio exponencial. El promedio exponencial para una ráfaga se puede calcular utilizando la ecuación:

<!-- formula-not-decoded -->

donde e n representa la n-ésima ráfaga esperada, t n representa la longitud de la ráfaga en el tiempo n, y α es una constante que controla el peso relativo otorgado a la ráfaga más reciente (si α es cero, se ignora la ráfaga más reciente; con α igual a uno, la ráfaga más reciente es la única consideración).

Claramente, SJF favorece a los trabajos cortos por encima de los largos. En casos extremos, la llegada constante de trabajos pequeños puede conducir a la inanición de un trabajo largo.

## 4.3. TIEMPO RESTANTE MAS CORTO (SRT)

El Tiempo Restante Más Corto (Shortest Remaining Time, SRT) es una versión apropiativa de primero el trabajo más corto. En cualquier momento que un nuevo proceso ingrese al grupo de procesos a programar, el planificador compara el valor esperado para su tiempo de procesamiento restante con el del proceso programado actualmente. Si el tiempo del nuevo proceso es menor, el proceso programado actualmente es interrumpido (preempted). Al igual que SJF, SRT favorece a los trabajos cortos, y los trabajos largos pueden ser víctimas de la inanición.

## 4.4. ROUND ROBIN (RR)

Round Robin (RR) es un algoritmo apropiativo que selecciona el proceso que ha estado esperando durante más tiempo. Después de un quantum de tiempo especificado, el proceso en ejecución es interrumpido y se realiza una nueva selección. Las interrupciones de un temporizador de intervalos aseguran que el procesamiento se suspenda y el control se transfiera al algoritmo de programación al final del quantum de tiempo.

Round robin se usa extensamente en sistemas de tiempo compartido. El uso de un quantum de tiempo pequeño permite que round robin proporcione un buen tiempo de respuesta. Sin embargo, los quanta de tiempo cortos aumentan la cantidad de cambios entre procesos, disminuyendo la eficiencia. El hardware diseñado para realizar cambios de proceso rápidos facilita el uso de round robin con un quantum de tiempo corto.

## 4.5. PRIORIDAD

La programación por prioridad requiere que a cada proceso se le asigne un valor de prioridad. El proceso seleccionado es el que tiene la prioridad más alta. En caso de empate, se puede utilizar el orden de llegada (FCFS). La programación por prioridad puede ser apropiativa o no apropiativa.

---

## Página 9

Los mecanismos de asignación de prioridad varían ampliamente e incluyen basar la prioridad en una característica del proceso (uso de memoria, frecuencia de E/S), el usuario que ejecuta el proceso, el costo de uso (el tiempo de CPU para los trabajos de mayor prioridad cuesta más), o un parámetro asignable por el usuario o el administrador. Algunos de los mecanismos generan prioridades que cambian dinámicamente (cantidad de tiempo de ejecución), mientras que otros son estáticos (la prioridad asociada con un usuario).

Aunque puede ser intuitivamente atractivo que el valor de prioridad sea directamente proporcional a su prioridad de selección real, en algunos sistemas a los procesos con los valores de prioridad más bajos se les otorga la prioridad de selección más alta.

## 4.6. COLAS DE RETROALIMENTACION MULTINIVEL

La principal desventaja con los cinco algoritmos anteriores es que básicamente tratan a todos los trabajos por igual. Esto da como resultado que cada algoritmo favorezca a ciertos tipos de procesos. Un algoritmo que utiliza Colas de Retroalimentación Multinivel (Multilevel Feedback Queues, MFQ) aborda esta deficiencia personalizando la programación de un proceso en función de las características de rendimiento del proceso.

Figura 2: Colas de retroalimentación multinivel.

<!-- figura -->

Un algoritmo MFQ implementa dos o más colas de programación. Un proceso entrante se inserta en la cola de nivel superior. Al ser seleccionados, a los procesos de la cola se les asigna una rodaja de tiempo relativamente pequeña. Una vez que expira la rodaja de tiempo, el proceso se traslada a la cola inmediatamente inferior (Figura 2-2). Las rodajas de tiempo asociadas con las colas aumentan a medida que el nivel desciende. Si un proceso se bloquea antes de usar toda su rodaja de tiempo, se mueve a la cola de nivel inmediatamente superior o a la cola de nivel superior.

---

## Página 10

El proceso seleccionado por MFQ es el siguiente proceso en la cola no vacía de nivel más alto. Típicamente, la selección dentro de una cola es FCFS. Si un proceso ingresa a una cola de alto nivel mientras se está ejecutando un proceso de una cola de nivel inferior, el proceso de la cola de nivel inferior puede ser interrumpido.

Los trabajos limitados por E/S permanecen en las colas de nivel superior, donde reciben una mayor prioridad sobre los procesos más limitados por CPU en las colas de nivel inferior. Sin embargo, a los trabajos más limitados por CPU se les otorgan rodajas de tiempo más largas. Al igual que con el trabajo más corto primero y el tiempo restante más corto, es posible que un trabajo limitado por CPU sufra de inanición. Un posible remedio es elevar un proceso a la cola de nivel inmediatamente superior si ha permanecido inactivo en una cola durante una cierta cantidad de tiempo.

El número de variables en un sistema de colas de retroalimentación multinivel lo hace a la vez flexible y complejo. Las opciones principales se pueden resumir de la siguiente manera:

- El número de colas
- La rodaja de tiempo asociada a cada cola
- Los algoritmos de selección utilizados para seleccionar un proceso dentro de cada cola
- La(s) condición(es) que causarán que un proceso se hunda a una cola de nivel inferior
- La(s) condición(es) que causarán que un proceso suba a una cola de nivel superior
- Si la llegada de un proceso a una cola de nivel superior interrumpirá a un proceso de una cola de nivel inferior
- El mecanismo para determinar en qué cola ingresa un nuevo proceso

## 5. Rendimiento de los Algoritmos de Planificación

El rendimiento de un algoritmo para un conjunto determinado de procesos se puede analizar si se proporciona la información adecuada sobre los procesos. Por ejemplo, para evaluar el algoritmo del Tiempo Restante Más Corto, se requiere datos sobre el tiempo de llegada del proceso y el tiempo de ejecución del proceso. Considere el conjunto de cuatro procesos descritos en la Tabla 2-1.

En el tiempo 0, solo el proceso A ha ingresado al sistema, por lo que es el proceso que se ejecuta. En el tiempo 1, llega el proceso B. En ese momento, al proceso A le quedan 4 unidades de tiempo para ejecutarse. El proceso B tiene 2. Así que el proceso B comienza a ejecutarse en el tiempo 1. En el tiempo 2, el proceso C ingresa al sistema. El proceso B continúa ejecutándose; de los tres procesos, tiene el número mínimo de unidades de tiempo. En el tiempo 3, el proceso B termina y el proceso D ingresa al sistema. De los procesos A, C y D, el proceso D tiene el tiempo de ejecución restante más pequeño, por lo que comienza a ejecutarse. Cuando el proceso D termina en el tiempo 6, se reinicia el proceso A. Cuando el proceso A termina en el tiempo 10, se ejecuta el proceso C. El Gráfico 2.1 ilustra la sincronización de la ejecución de los procesos.

---

## Página 11

Cuadro 1: Datos de Programación de Procesos.

| Proceso Tiempo de Llegada Tiempo de Procesamiento   |
|-----------------------------------------------------|
| A 0.0 5                                             |
| B 1.0 2                                             |
| C 2.0 5                                             |
| D 3.0 3                                             |

Figura 3: Sincronización de la ejecución de procesos.

<!-- figura -->

El tiempo de retorno de cada proceso se puede calcular restando el momento en que el proceso ingresó al sistema del momento en que terminó. Los tiempos de retorno para los procesos descritos en la Tabla 2-1 se pueden calcular de la siguiente manera:

```
Proceso A: 10 − 0 = 10 Proceso B: 3 − 1 = 2 Proceso C: 15 − 2 = 13 Proceso D: 6 − 3 = 3
```

El tiempo de retorno promedio es (10 + 2 + 13 + 3)/4 = 7 , 25.

El tiempo de espera se puede calcular restando el tiempo de ejecución del tiempo de retorno, arrojando los siguientes cuatro resultados para los procesos en la Tabla 2-2: (Nota: La fuente original parece referirse de nuevo a la Tabla 2-1 aquí para el cálculo)

```
Proceso A: 10 − 5 = 5 Proceso B: 2 − 2 = 0 Proceso C: 13 − 5 = 8
```

Proceso D: 3 − 3 = 0

El tiempo de espera promedio es (5 + 0 + 8 + 0)/4 = 3 , 25.

---

## Página 12

Cuatro trabajos se ejecutaron en 15 unidades de tiempo. Por lo tanto, el rendimiento (throughput) es 4/15 = 3 , 75 unidades de tiempo por trabajo.

## 6. Atributos del Proceso

El sistema operativo almacena información sobre un proceso en un Bloque de Control de Proceso (Process Control Block, PCB). El PCB contiene la información que el sistema operativo necesita saber sobre un proceso: información del estado del proceso y de la programación, información de la gestión de la memoria, información del estado de ejecución del hardware, información de señalización del proceso, información del control de acceso, información de la E/S y recursos asignados, y la información contable.

## 6.1. ESTADO DE EJECUCION Y PROGRAMACI ÓN

Además de conocer el estado de un proceso, el sistema operativo debe ser capaz de identificar rápidamente todos los procesos en un estado particular. Esto generalmente implica mantener listas o colas separadas para cada estado. El PCB puede contener un enlace a la cola de estado apropiada. Para los procesos que están en estado bloqueado, se debe mantener información sobre el evento de bloqueo. La información utilizada por los algoritmos de programación, como el nivel de prioridad o el momento de la última asignación a la CPU, se puede encontrar en el PCB.

## 6.2. GESTION DE LA MEMORIA

Cada vez que a un proceso se le da el control de la CPU, el hardware de gestión de la memoria debe configurarse de modo que solo se pueda acceder a las ubicaciones de memoria asignadas a ese proceso. Para cada proceso, el sistema operativo debe mantener una copia de la configuración de gestión de la memoria para ese proceso. Cuando un proceso obtiene la CPU, se configura un registro para que apunte a las configuraciones de dicho proceso, o los valores de configuración se copian en registros especiales de gestión de la memoria.

## 6.3. ESTADO DEL HARDWARE

En una máquina multiprogramada, cuando a un proceso se le da el control de la CPU, se deben restaurar varios registros de hardware a los valores que tenían cuando el proceso se suspendió. El sistema operativo debe almacenar estos valores para cada proceso que no se encuentre en el estado de ejecución. Dependiendo de la arquitectura de hardware subyacente, esto puede incluir valores para el contador de programa, registros acumuladores, registros generales, punteros de pila, registros de índice, códigos de condición de la unidad lógico-aritmética y nivel de prioridad de ejecución. Restablecer todos los valores cuando un nuevo proceso toma el control de la CPU se denomina cambio de contexto (context-switch).

---

## Página 13

## 6.4. SENALIZACI ON

Un sistema operativo puede soportar alguna forma de señalización de procesos. Una señal es una interrupción virtual creada por el sistema operativo. Una señal puede originarse en un proceso o en el sistema operativo y se envía a uno o más procesos. Un proceso que recibe una señal puede responder ignorándola, terminando o ejecutando una función especificada. Puede haber una disposición para programar que se envíe una señal en algún momento futuro. Los temporizadores de software son señales que un proceso se envía a sí mismo en algún momento futuro. El sistema operativo debe mantener información sobre cómo responderá un proceso en caso de recibir señales. También puede necesitar mantener una lista de señales que se han enviado a un proceso pero que aún no han sido atendidas.

## 6.5. CONTROL DE ACCESO

Se pueden almacenar dos tipos de información de control de acceso: información que determina los derechos de acceso del proceso e información sobre los derechos de acceso predeterminados asignados a cualquier objeto creado por este proceso. Dependiendo del mecanismo de control de acceso utilizado, esta información puede consistir en contraseñas, capacidades (capabilities) o listas de control de acceso.

## 6.6. ENTRADA Y SALIDA

El sistema operativo debe mantener información sobre los archivos y dispositivos asignados a un proceso o abiertos para E/S por parte de un proceso. En la mayoría de los sistemas, un archivo o dispositivo debe abrirse antes de que se pueda acceder a él. Una tabla de archivos abiertos almacena información sobre cada archivo o dispositivo abierto por un proceso. Otra información podría incluir el directorio de trabajo actual de un proceso o un directorio raíz por proceso.

## 6.7. OTROS

Otra información que un sistema operativo puede mantener sobre un proceso incluye lo siguiente:

- Id del proceso: El número de identificación único de un proceso.
- Id del proceso padre: El número de identificación del proceso padre. La creación de nuevos procesos por parte de procesos existentes crea una relación ancestral. Cuando se crea un proceso, el proceso creador es el padre, el proceso creado es el hijo.
- Id de los procesos hijos: Los números de identificación de proceso de todos los procesos hijos de un padre.
- Id(s) de grupo de procesos: Un número que asocia un proceso con una colección de procesos que es independiente o se suma a la relación ancestral.
- Id de usuario: El número de identificación del usuario que ejecuta el proceso.

---

## Página 14

- Id de usuario efectivo: El usuario cuyos derechos de acceso estarán vigentes mientras se ejecuta un programa en particular. Por ejemplo, cuando el usuario bill ejecuta un programa escrito y propiedad del usuario mary, puede ser deseable que ese proceso se ejecute con los derechos de acceso de mary en lugar de los de bill .
- Id(s) de grupo: El mecanismo para controlar el acceso a los objetos del sistema puede incorporar la noción de grupos de usuarios que comparten un conjunto común de derechos de acceso. En tal sistema, un proceso podría estar asociado con uno o más grupos.
- Id(s) de grupo efectivo: Al igual que puede ser deseable sustituir al usuario real por un usuario efectivo, puede ser deseable proporcionar un mecanismo de grupo efectivo.
- Id de cuenta: Si bien cuenta y usuario podrían ser sinónimos, algunos sistemas pueden distinguir entre una persona (usuario) asociada con un proceso y la entidad contable bajo la cual se registra el uso de los recursos.
- Nivel de prioridad: Un factor en cualquiera de las decisiones de programación puede ser el nivel de prioridad de un proceso.
- Tiempo transcurrido de CPU: El tiempo total de CPU utilizado por un proceso hasta la fecha.
- Tiempo de inicio: La hora del reloj de pared (wall clock) cuando se creó el proceso y/o la hora en que el proceso salió del estado retenido.
- Tiempo de inicio programado: La hora del reloj de pared a la que un proceso debería comenzar su ejecución. Un proceso con un tiempo de inicio programado debe permanecer en el estado retenido hasta ese momento.
- Tiempo máximo de CPU: La cantidad máxima de tiempo de CPU que puede usar un proceso.
- Asignación de memoria: La cantidad total de memoria asignada a un proceso.
- Comando: El nombre del archivo ejecutable que está ejecutando el proceso y/o cualquier argumento que recibió el proceso cuando este fue creado.
- Terminal: En los sistemas en los que los usuarios interactúan con el sistema desde dispositivos de terminal (monitor/teclados, terminales, sesiones telnet, etc.), una identificación del terminal asociado al proceso.
- Estado de terminación: Para un proceso que ha terminado, el valor de estado con el que terminó.

---

## Página 15

## 7. Llamadas al Supervisor del Proceso

El sistema operativo debe proporcionar un mecanismo para la creación de procesos. Cuando se crea un proceso, el sistema operativo debe crear un PCB para ese proceso. La configuración inicial de la información en el PCB puede ser determinada por los parámetros especificados en la llamada al supervisor que creó el proceso, los valores asociados con el proceso padre, los valores asociados con el usuario, o los valores determinados por el sistema operativo en base a la carga general del sistema. Los recursos globales disponibles para un proceso pueden limitarse a un subconjunto de los disponibles para el proceso padre o para el usuario.

Se debe crear un estado inicial de tiempo de ejecución de hardware para un proceso nuevo. Debe generarse una imagen de memoria y deben establecerse valores para los registros de hardware, incluido el contador de programa. Predominan dos enfoques básicos para el estado inicial.

En un enfoque, la llamada al sistema supervisor especifica el archivo que contiene el programa a ser ejecutado por el nuevo proceso. El sistema operativo debe cargar la memoria basándose en la información almacenada en el archivo. La forma de un archivo que contiene un programa ejecutable varía dependiendo del sistema operativo. Incluso dentro de un mismo sistema operativo, se pueden soportar múltiples formatos de archivo ejecutables. La llamada al sistema también puede permitir que se pasen argumentos al proceso como parte del estado inicial de tiempo de ejecución.

En el otro enfoque, la creación de un proceso y la ejecución de un programa en un archivo se implementan como funciones separadas: fork y exec. La llamada a fork crea un proceso hijo que es un duplicado casi idéntico del proceso padre; solo un registro o ubicación de memoria difiere. Por ejemplo, en Unix, solo el valor de retorno de fork difiere en los dos procesos. En el hijo, el valor de retorno es cero, en el padre el valor de retorno es el número de identificación de proceso del hijo. Al hacer que el código en los procesos pruebe este valor, el programa puede hacer que el padre y el hijo se bifurquen hacia diferentes segmentos de código.

La llamada exec prepara a un proceso para ejecutar el programa almacenado en un archivo. Esta llamada al supervisor sobrescribe el estado de tiempo de ejecución actual de un proceso, reemplazándolo con el estado según lo especificado en el archivo. Al hacer que un proceso hijo ejecute esta llamada al supervisor inmediatamente después de un fork, se duplica el efecto de la llamada al sistema. Sin embargo, el uso de llamadas separadas agrega versatilidad al sistema, permitiendo que un proceso se sobrescriba a sí mismo sin crear un proceso hijo o permitiendo un procesamiento múltiple dentro de un programa.

Los mecanismos para terminar un proceso incluyen una llamada al supervisor exit que termina el proceso que llama, una llamada abort que permite que un proceso termine a otro, y la intervención del sistema operativo en caso de que el proceso intente alguna actividad restringida. Los procesos que están autorizados para abortar otro proceso se limitan típicamente al proceso padre, a los procesos del mismo grupo, a los procesos asociados al mismo usuario y/o a los procesos asociados a usuarios privilegiados del sistema.

Es posible que un sistema operativo suspenda la ejecución de un padre mientras su hijo se ejecuta. Sin embargo, en la mayoría de los sistemas, el padre puede ejecutarse concurrentemente con el hijo. En tales sistemas, una llamada wait permite que el padre se suspenda hasta que uno o más de sus hijos terminen. La llamada wait también puede proporcionar un mecanismo para que un estado de terminación sea devuelto del hijo a un padre.

---

## Página 16

En algunos sistemas, cuando un proceso padre termina, todos sus hijos terminan automáticamente. Los hijos tendrían entonces a sus hijos terminados, un proceso conocido como terminación en cascada.

Además de las llamadas para crear y terminar procesos, pueden existir llamadas para enviar y controlar la recepción de señales de software, para sincronizar procesos concurrentes y para enviar comunicaciones entre procesos. La sincronización y comunicación entre procesos se tratan en el siguiente capítulo.

## 8. Problemas Suplementarios

- 2.25 Para cada una de las siguientes transiciones entre los estados del proceso, indique si la transición es posible o no. Si es posible, dé un ejemplo de una cosa que la causaría.
- (a) Listo → en ejecución
- (b) Listo → bloqueado-intercambiado
- (c) Listo → retenido
- (d) Bloqueado → listo
- (e) Bloqueado-intercambiado → listo-intercambiado
- 2.26 Dado un sistema que utiliza programación round-robin, asuma que puede realizar un cambio de contexto en tiempo cero. A cada proceso solo se le permite ejecutar una instrucción antes de que la siguiente instrucción se asigne a la CPU. La cola de listos siempre contiene n procesos. Si un proceso tarda t segundos en ejecutarse en un entorno de multiprocesamiento único, ¿cuánto tiempo tardará en ejecutarse en este sistema?
- 2.27 En un sistema que usa programación no apropiativa, procesos con tiempos de ejecución esperados de 5, 18, 9 y 12 están en la cola de listos. ¿En qué orden deben ejecutarse para minimizar el tiempo de espera?
- 2.28 Para los procesos enumerados en la Tabla 2-4, dibuje un gráfico que ilustre su ejecución usando:
- (a) Primero en Llegar, Primero en ser Servido
- (b) Trabajo Más Corto Primero
- (c) Tiempo Restante Más Corto
- (d) Round Robin (quantum = 2)
- (e) Round Robin (quantum = 1)
- 2.29 Para los procesos enumerados en la Tabla 2-4, ¿cuál es el tiempo de retorno (redondeando a la centésima más cercana) de cada proceso usando:
- (a) Primero en Llegar, Primero en ser Servido
- (b) Trabajo Más Corto Primero

---

## Página 17

Cuadro 2: Datos de Programación de Procesos (Tabla 2-4).

| Proceso Tiempo de Llegada Tiempo de Procesamiento   |
|-----------------------------------------------------|
| A 0.000 4                                           |
| B 2.001 7                                           |
| C 3.001 2                                           |
| D 3.002 2                                           |

- (c) Tiempo Restante Más Corto
- (d) Round Robin (quantum = 2)
- (e) Round Robin (quantum = 1)
- 2.30 Para los procesos enumerados en la Tabla 2-4, ¿cuál es el tiempo de espera promedio (redondeando a la centésima más cercana) usando:
- (a) Primero en Llegar, Primero en ser Servido
- (b) Trabajo Más Corto Primero
- (c) Tiempo Restante Más Corto
- (d) Round Robin (quantum = 2)
- (e) Round Robin (quantum = 1)
- 2.31 Para los procesos enumerados en la Tabla 2-5, dibuje un gráfico que ilustre su ejecución usando programación por prioridad. Un número de prioridad mayor tiene mayor prioridad.
- (a) Apropiativo
- (b) No apropiativo
- 2.32 Para los procesos enumerados en la Tabla 2-5, ¿cuál es el tiempo de espera promedio (redondeando a la décima más cercana)?
- (a) Apropiativo
- (b) No apropiativo
- 2.33 En un sistema que utiliza colas de retroalimentación multinivel, un proceso totalmente limitado por CPU requiere 50 segundos para ejecutarse. Si la primera cola usa un quantum de tiempo de 5, y en cada nivel inferior el quantum de tiempo se duplica, ¿cuántas veces será interrumpido el trabajo y en qué cola estará cuando termine?

Cuadro 3: Datos de Programación de Procesos (Tabla 2-5).

| Proceso Tiempo de Llegada Ráfaga Prioridad   |
|-----------------------------------------------|
| A 0.0000 5 4                                  |
| B 2.0001 4 2                                  |
| C 2.0001 2 6                                  |
| D 4.0001 4 3                                  |

---

## Página 18

- 2.34 Dado un sistema que utiliza el algoritmo de trabajo más corto primero para la programación a corto plazo y promediado exponencial con α = 0 , 4, ¿cuál sería el siguiente tiempo de ráfaga esperado para un proceso con tiempos de ráfaga de 2, 7, 4 y 5, y un valor inicial para e1 de 5?
- 2.35 Para los algoritmos de programación no apropiativos, demuestre que el trabajo más corto primero produce el tiempo de espera general más bajo.
- 2.36 En un sistema que utiliza colas de retroalimentación multinivel, ¿cuál es la ventaja de usar un quantum de tiempo diferente en cada cola?
- 2.37 Algunos algoritmos de programación están parametrizados: su comportamiento general está influenciado por un parámetro que puede ser ajustado para obtener un rendimiento óptimo. Indique cuáles de los siguientes algoritmos son fijos y cuáles están parametrizados.
- (a) Primero en Llegar, Primero en ser Servido
- (b) Trabajo Más Corto Primero
- (c) Tiempo Restante Más Corto
- (d) Round Robin
- (e) Colas de Retroalimentación Multinivel
- 2.38 La programación round-robin se comporta de manera diferente según su quantum de tiempo. ¿Se puede establecer el quantum de tiempo para hacer que round robin se comporte igual que cualquiera de los siguientes algoritmos? Si es así, ¿cómo?
- (a) Primero en Llegar, Primero en ser Servido
- (b) Trabajo Más Corto Primero
- (c) Tiempo Restante Más Corto
- 2.39 ¿En qué medida favorecen a los procesos cortos los siguientes algoritmos?
- (a) Primero en Llegar, Primero en ser Servido
- (b) Trabajo Más Corto Primero
- (c) Tiempo Restante Más Corto
- (d) Round Robin
- (e) Colas de Retroalimentación Multinivel
