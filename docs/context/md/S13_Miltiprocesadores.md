<!-- Fuente: docs/context/presentaciones/Semana_13/Miltiprocesadores.pdf | Docling, ocr=True -->
# Miltiprocesadores

## Página 1

## 12 Multiprocesadores

## 12.1 Objetivos

Este capítulo proporciona una introducción a los sistemas multiprocesador. Después de completar este capítulo, debe:

1. Familiarizarse con las arquitecturas básicas de multiprocesador, incluidos los sistemas de memoria centralizada y de memoria distribuida
2. Ser capaz de discutir la aceleración en sistemas multiprocesador, incluidas las causas comunes de una aceleración no lineal y superlineal
3. Comprender la diferencia entre los sistemas de memoria compartida y de paso de mensajes, y ser capaz de comparar estos dos enfoques
4. Comprender el protocolo de coherencia de caché MESI y los requisitos de una sólida coherencia de memoria

## 12.2 Introducción

Como su nombre lo sugiere, los sistemas multiprocesador utilizan más de un procesador para mejorar el rendimiento. Los primeros sistemas de multiprocesador usaban múltiples procesadores para mejorar el rendimiento mediante la ejecución de trabajos independientes en diferentes procesadores. Desde entonces, ha habido una gran cantidad de investigación sobre el uso de multiprocesadores para reducir los tiempos de ejecución de las aplicaciones individuales al dividir el trabajo de un solo programa en varios procesadores.

Los multiprocesadores son atractivos debido a las limitaciones tecnológicas y prácticas para mejorar el rendimiento del procesador en un momento dado. Como comentamos, las técnicas como el paralelismo a nivel de instrucción, las cachés y el pipelining proporcionan mejoras de rendimiento decrecientes a medida que aumenta la cantidad de área de chip dedicada, lo que limita el rendimiento máximo que se puede lograr con un único procesador. Al dividir el trabajo de un solo programa entre múltiples procesadores, los multiprocesadores pueden lograr un mayor rendimiento de lo que es posible con un único procesador en cualquier tecnología de fabricación dada.

## 12.3 Aceleración y rendimiento

Al igual que los diseñadores de sistemas de uniprocesador, los arquitectos multiprocesadores a menudo miden el rendimiento en términos de aceleración. En el contexto de los multiprocesadores, la aceleración ("speedup") generalmente se refiere a cuánto más rápido se ejecuta un programa en un sistema con n procesadores que en un sistema con un procesador del mismo tipo. La figura 12-1 muestra un ejemplo de gráfico de aceleración. El eje vertical traza la aceleración sobre el sistema del uniprocesador, mientras que el eje horizontal es la cantidad de procesadores en el sistema. Tenga en cuenta que el origen de estos gráficos es a menudo en (1, 1), en lugar de (0, 0), porque la aceleración se mide en relación con una máquina de un procesador, no con una máquina de cero procesadores.

---

## Página 2

Figure 1: Ejemplo de gráfico de speedup.

<!-- figura -->

## 12.3.1 LIMITACIONES EN SPEEDUP

Un sistema multiprocesador ideal tendría aceleración lineal: el tiempo de ejecución de un programa en un sistema con n procesadores sería 1/n del tiempo de ejecución en un sistema de un procesador. Esta velocidad de aceleración está representada por la línea de aceleración ideal (lineal) en el gráfico de ejemplo. En la práctica, los sistemas generalmente muestran curvas de aceleración similares a la Curva de aceleración común que se muestra en el gráfico. Cuando la cantidad de procesadores es pequeña, el sistema alcanza una aceleración casi lineal. A medida que aumenta el número de procesadores, la curva de aceleración diverge de la ideal, finalmente se aplana o incluso disminuye.

Hay muchas razones por las cuales los sistemas generalmente muestran una aceleración menos que lineal. Las tres razones más comunes son las siguientes:

1. Comunicación entre procesadores: en un sistema multiprocesador, cada vez que un procesador genera (calcula) un valor que es necesario para la fracción del programa que se ejecuta en otro procesador, ese valor debe comunicarse a los procesadores que lo necesitan, lo que requiere tiempo. En un sistema de un único procesador, todo el programa se ejecuta en un procesador, por lo que no se pierde tiempo en la comunicación entre procesadores.

---

## Página 3

2. Sincronización: otra complicación introducida por los multiprocesadores es que a menudo es necesario sincronizar los procesadores para garantizar que todos hayan completado alguna fase del programa antes de que el procesador comience a trabajar en la siguiente fase del programa. Por ejemplo, los programas que simulan fenómenos físicos, como el flujo de aire sobre un objeto, generalmente dividen el tiempo en pasos de duración fija y requieren que todos los procesadores hayan completado su simulación de un determinado intervalo de tiempo antes de que el procesador pueda pasar al siguiente, de modo que la simulación del próximo paso de tiempo se puede basar en los resultados de la simulación del paso de tiempo actual. Esta sincronización requiere comunicación entre procesadores, lo que introduce una sobrecarga que no se encuentra en los sistemas uniprocesador.
3. Balance de carga: en muchas aplicaciones paralelas, es difícil dividir el programa en todos los procesadores, de modo que cada parte del trabajo del procesador tome la misma cantidad de tiempo. Cuando esto no es posible, algunos de los procesadores completan sus tareas temprano y luego están inactivos esperando que los demás terminen. Esta distribución desigual de tareas en los procesadores aumenta el tiempo de ejecución general, ya que todos los procesadores no están en uso en todo momento.

En general, cuanto mayor sea la cantidad de tiempo requerida para comunicarse entre los procesadores, menor será la aceleración que lograrán los programas que se ejecutan en el sistema. Latencia de comunicación entre procesadores obviamente afecta la cantidad de tiempo requerido para comunicar datos entre las partes del programa que se ejecutan en cada procesador. También afecta la cantidad de tiempo requerido para la sincronización, porque la sincronización se implementa típicamente a partir de una secuencia de comunicaciones entre procesadores. El balance de carga generalmente no se ve afectado por el tiempo de comunicación del interprocesador, pero los sistemas con bajas latencias de comunicación pueden aprovechar los algoritmos que equilibran dinámicamente la carga de una aplicación al mover el trabajo de procesadores que tardan más en completar su parte del programa a otros procesadores para que ningún procesador quede inactivo en un tiempo dado. Los sistemas con latencias de comunicación más largas se benefician menos de estos algoritmos porque la latencia de la comunicación determina cuánto tiempo lleva mover una unidad de trabajo de un procesador a otro.

## 12.3.2 SPEEDUP SUPERLINEAL

En la última sección, afirmamos que la aceleración ideal en un sistema multiprocesador era igual a la cantidad de procesadores en el sistema. En general, esto es cierto, pero algunos programas presentan una aceleración superlineal, logrando una aceleración mayor que n en los sistemas con n procesadores. Las aceleraciones superlineales ocurren porque los programas son a veces más eficientes en sistemas multiprocesador que en sistemas uniprocesador, permitiendo que cada uno de los procesadores en un procesador multiprocesador n complete su fracción del programa en menos de 1/n del tiempo de ejecución del programa en un uniprocesador .

---

## Página 4

Hay dos razones comunes por las cuales los programas logran aceleración superlineal:

1. Mayor tamaño de caché: en un multiprocesador, cada procesador a menudo tiene tanta memoria caché asociada como el único procesador en un uniprocesador. Por lo tanto, la cantidad total de memoria caché en el multiprocesador a menudo es mayor que la cantidad total de memoria caché en un uniprocesador. Cuando un programa cuyos datos no se ajustan a la caché de un uniprocesador, se ejecuta en un multiprocesador. Los datos requeridos por la parte del programa que se ejecuta en cada procesador pueden caber en la memoria caché de ese procesador, reduciendo la latencia media de memoria y mejorando el rendimiento. Si el uniprocesador con el que se estaba comparando el multiprocesador tenía tanta memoria caché como la memoria caché total en el multiprocesador, el programa no mostraría aceleración superlineal.
2. Mejor estructura: algunos programas realizan menos trabajo cuando se ejecutan en un multiprocesador que cuando se ejecutan en un uniprocesador, lo que les permite lograr aceleraciones superlineales. Por ejemplo, los programas que buscan la mejor respuesta a un problema mediante el estudio de todas las posibilidades a veces muestran aceleración superlineal porque la versión multiprocesador examina las posibilidades en un orden diferente, que le permite descartar más posibilidades sin examinarlas. Debido a que la versión de multiprocesador tiene que examinar menos posibilidades totales que el programa de uniprocesador, puede completar la búsqueda con una aceleración mayor que la lineal. Reescribir el programa de uniprocesador para examinar las posibilidades en el mismo orden que el programa multiprocesador mejoraría su rendimiento, reduciendo la velocidad a lineal o menos.

## 12.4 Sistemas multiprocesador

Los multiprocesadores consisten en un conjunto de procesadores conectados por una red de comunicaciones, como se muestra en la figura 12-2. Los primeros multiprocesadores a menudo usaban procesadores que se habían diseñado específicamente para su uso en un multiprocesador para mejorar la eficiencia. En los últimos años esto ha cambiado, y la mayoría de los multiprocesadores actuales usan los mismos procesadores que se encuentran en los sistemas de uniprocesador contemporáneos, aprovechando los grandes volúmenes de ventas de los subprocesadores para bajar los precios. A medida que aumenta el número de transistores que pueden colocarse en un chip, las características para admitir sistemas multiprocesador se integran en procesadores destinados principalmente al mercado de uniprocesador, lo que lleva a sistemas multiprocesador más eficientes construidos alrededor de estos procesadores.

---

## Página 5

Figure 2: Multiprocesador básico.

<!-- figura -->

El diseño de redes para multiprocesadores es un tema complejo que está más allá del alcance de este libro. Para este capítulo, trataremos a la red como una "caja negra" que permite que cualquier procesador se comunique con cualquier otro procesador, ignorando los detalles de cómo se hace esto.

Los multiprocesadores pueden tener sistemas de memoria distribuidos o centralizados. En un sistema de memoria centralizado, como se muestra en la figura 12-3, hay un sistema de memoria para todo el multiprocesador, y las referencias de memoria de todos los procesadores van a ese sistema de memoria. En un sistema de memoria distribuida, como se muestra en la figura 12-4, cada procesador tiene su propio sistema de memoria al que puede acceder directamente. Para obtener datos que están almacenados en la memoria de algún otro procesador, un procesador debe comunicarse con él para solicitar los datos.

Los sistemas de memoria centralizados tienen la ventaja de que todos los datos en la memoria son accesibles para cualquier procesador, y que nunca hay un problema con la existencia de múltiples copias de un dato dado. Sin embargo, el ancho de banda del sistema de memoria centralizada no crece a medida que aumenta el número de procesadores en la máquina y la latencia de la red se agrega a la latencia de cada referencia de memoria. Para abordar estas limitaciones, muchos procesadores de memoria centralizada proporcionan un caché local para cada procesador y solo envían a la memoria principal las solicitudes que faltan en el caché del procesador a través de la red. Las solicitudes que entran en la memoria caché se manejan rápidamente y no viajan por la red, lo que reduce la cantidad de datos que la red debe transportar y permite que la memoria principal admita más procesadores. Sin embargo, más de un caché puede tener una copia de una ubicación de memoria dada, creando el mismo problema de coherencia que ocurre en los sistemas de memoria distribuida.

---

## Página 6

Figure 3: Multiprocesador de memoria centralizada.

<!-- figura -->

Figure 4: Multiprocesador de memoria distribuida.

<!-- figura -->

Los sistemas de memoria distribuida ofrecen la ventaja de que cada procesador tiene su propio sistema de memoria local. Esto significa que hay más ancho de banda total en el sistema de memoria que en un sistema de memoria centralizado, y que la latencia para completar una solicitud de memoria es menor, porque la memoria de cada procesador se encuentra físicamente cerca de ella. Sin embargo, estos sistemas tienen la desventaja de que solo algunos de los datos en la memoria son accesibles directamente por cada procesador, ya que un procesador solo puede leer y escribir en su sistema de memoria local. El acceso a datos en la memoria de otro procesador requiere comunicación a través de la red. Además, existe la posibilidad de que dos o más copias de un dato dado puedan existir en diferentes memorias de procesadores, lo que lleva a diferentes procesadores que tienen valores diferentes para la misma variable. Esto se denomina problema de coherencia y es una fuente importante de complejidad en los sistemas de memoria compartida, que se analizan en la Sección 12.6. Los sistemas de paso de mensajes, que se tratan en la Sección 12.5, no tienen tanto problema con la coherencia como los sistemas de memoria compartida, porque no permiten que los procesadores lean y escriban datos contenidos en la memoria de otros procesadores.

---

## Página 7

Los sistemas de memoria centralizados suelen ser el mejor diseño cuando la cantidad de procesadores en el sistema es pequeña. Para estos sistemas, un solo sistema de memoria puede cumplir con las demandas de ancho de banda de los procesadores, particularmente si cada procesador tiene una memoria caché local. Cuando un sistema de memoria centralizado puede satisfacer las demandas de ancho de banda de los procesadores, la reducción en el diseño y la complejidad de programación que proviene de no tener que administrar múltiples memorias independientes es un fuerte argumento a favor de este tipo de sistema de memoria. A medida que crece el número de procesadores, se hace imposible que un sistema de memoria centralizado satisfaga las necesidades de ancho de banda de los procesadores, y se hace necesario utilizar un sistema de memoria distribuida. Los sistemas de memoria distribuida también se utilizan cuando la latencia de la red es lo suficientemente larga como para usar un sistema de memoria centralizado que haría que las latencias de memoria fueran inaceptablemente largas, incluso si un sistema de memoria centralizado pudiera satisfacer las necesidades de ancho de banda de los procesadores.

## 12.5 Sistemas de paso de mensajes

Existen dos modelos principales de programación para sistemas multiprocesador: memoria compartida y paso de mensajes. En los sistemas de memoria compartida, el sistema de memoria maneja la comunicación entre procesadores al permitir que todos los procesadores vean datos escritos por cualquier procesador. Por el contrario, los sistemas de paso de mensajes se comunican a través de mensajes explícitos. Para enviar un mensaje, un procesador ejecuta una operación explícita de ENV ÍO (datos, destino) (generalmente una llamada de procedimiento) que ordena al hardware enviar los datos especificados al procesador de destino. Más tarde, el procesador de destino ejecuta una operación RECEIVE (buffer) para copiar los datos enviados en el buffer especificado, dejándolo disponible para su uso. Si el procesador responsable de enviar los datos no ha ejecutado su operación SEND antes de que se ejecute el RECEIVE, la operación RECEIVE espera a que se complete el envío, imponiendo el orden de las operaciones SEND y RECEIVE. Este proceso se ilustra en la figura 12-5.

---

## Página 8

Figure 5: Paso de mensajes.

<!-- figura -->

En los sistemas de paso de mensajes, cada procesador tiene su propio espacio de direcciones, y los procesadores no pueden leer o escribir datos contenidos en el espacio de direcciones de otro procesador. Debido a esto, muchos sistemas de paso de mensajes se implementan como máquinas de memoria distribuida, ya que pueden aprovechar los beneficios de latencia de asociar una memoria con cada procesador sin la complejidad de tener que permitir que los procesadores accedan a las memorias de los demás.

## 12.6 Sistemas de memoria compartida

En los sistemas de memoria compartida, la comunicación es implícita, en lugar de explícita. Los sistemas de memoria compartida proporcionan un espacio de direcciones único que todos los procesadores pueden leer y escribir. Cuando un procesador escribe una ubicación en el espacio de direcciones, cualquier lectura subsiguiente de esa ubicación por parte de cualquier procesador observa el resultado de la escritura, como se ilustra en la figura 12-6. El sistema realiza cualquier comunicación de interprocesador requerida para hacer que las operaciones de memoria sean visibles en todos los procesadores.

Figure 6: Ejemplo de memoria compartida.

<!-- figura -->

---

## Página 9

## 12.6.1 MODELOS DE CONSISTENCIA DE MEMORIA

Gran parte de la complejidad involucrada en el diseño de un sistema de memoria compartida proviene del hecho de que el multiprocesador debe presentar la ilusión de que hay un único sistema de memoria a pesar del hecho de que hay múltiples memorias físicas en la máquina. Los multiprocesadores de memoria compartida se pueden implementar como memoria centralizada o sistemas de memoria distribuida, pero cualquiera de estos diseños tendrá memorias de caché asociadas con cada procesador para reducir la latencia de la memoria, creando la posibilidad de que existan varias copias de un dato dado en diferentes cachés El sistema de memoria compartida es responsable de especificar las condiciones bajo las cuales pueden existir múltiples copias de un dato, y de hacer cumplir esas condiciones para que los programadores puedan escribir programas que se ejecuten correctamente.

El modelo de coherencia de memoria de un multiprocesador define cuándo las operaciones de memoria ejecutadas en un procesador se hacen visibles en otros procesadores. El modelo de coherencia de memoria más comúnmente usado es la coherencia fuerte, que dicta que el sistema de memoria actúe exactamente como si hubiera solo una memoria en la computadora que los procesadores diferentes toman por turnos. Existen otros modelos de consistencia, la mayoría de los cuales implementan diversas formas de consistencia relajada al permitir que diferentes procesadores tengan diferentes valores para un dato dado hasta que el programa solicite que todas las memorias se hagan consistentes.

## 12.6.2 CONSISTENCIA FUERTE

En sistemas que proporcionan una consistencia fuerte (también llamada consistencia secuencial), el sistema de memoria puede ejecutar múltiples operaciones de memoria en paralelo, pero estas operaciones paralelas deben generar el mismo resultado que si se ejecutaran en un sistema que tenía un solo sistema de memoria compartido por todos los procesadores, como se ilustra en la figura 12-7. Proporcionar una fuerte consistencia en un multiprocesador de memoria compartida generalmente hace que el sistema sea más fácil de programar, ya que los datos escritos por cualquier operación de memoria se vuelven inmediatamente visibles para todos los procesadores en el sistema. Por el contrario, los sistemas con consistencia relajada pueden requerir más esfuerzo de programador, pero a menudo logran un mejor rendimiento que los sistemas con consistencia fuerte porque el modelo de consistencia relajada permite que se realicen más operaciones de memoria en paralelo.

Para implementar una fuerte consistencia, el sistema de memoria debe cumplir dos requisitos:

1. En cualquier procesador, los resultados de un programa deben ser los mismos que si las operaciones de memoria en el programa ocurrieran en el orden en que aparecen en el programa. Los procesadores superescalares fuera de orden generalmente requieren esto de cualquier programa que

---

## Página 10

- ejecuten, por lo que es posible implementar una fuerte consistencia en un procesador fuera de orden.
2. En todos los procesadores, los resultados de todas las operaciones de memoria deben ser los mismos que si se hubieran producido en un orden secuencial. Básicamente, esto significa que si un procesador ve dos operaciones de memoria en un orden particular, todos los procesadores deben ver que esas operaciones suceden en el mismo orden.

Figure 7: Modelo de consistencia fuerte.

<!-- figura -->

La consistencia fuerte permite que las referencias a diferentes direcciones procedan en paralelo, ya que la ejecución de referencias a direcciones diferentes en paralelo da los mismos resultados que si se ejecutaran de forma secuencial. Las lecturas múltiples en la misma dirección también pueden avanzar en paralelo, ya que devolverán el mismo resultado independientemente de si se ejecutan en paralelo o secuencialmente. Sin embargo, lecturas y escrituras en una dirección o varias escrituras en una dirección tienen que ser serializadas para que se pueda ver que cada escritura se ejecutó en un momento específico.

---

## Página 11

## 12.6.3 COHERENCIA DE CACHE

El protocolo de coherencia de caché de un multiprocesador de memoria compartida define cómo se pueden compartir y replicar los datos entre los procesadores. Mientras que el modelo de coherencia de memoria define cuándo los programas que se ejecutan en los procesadores verán las operaciones ejecutadas en otros procesadores, el protocolo de coherencia de caché define el conjunto específico de acciones que se ejecutan para mantener la visión constante del sistema de memoria de cada procesador. En general, los protocolos de coherencia de caché operan en líneas de datos de caché a la vez, comunicando una línea completa entre los procesadores cuando es necesario, en lugar de simplemente enviar una sola palabra.

Los protocolos de coherencia de caché se pueden dividir en dos categorías: basados en la invalidación y en la actualización. En un protocolo basado en la invalidación, como se ilustra en la figura 12-8, se permite que múltiples procesadores tengan copias de solo lectura de una línea de caché si ningún procesador tiene una copia grabable de la línea. Solo un procesador puede tener una copia grabable de una línea determinada en cualquier momento, y ningún procesador puede tener una copia de solo lectura si cualquier procesador tiene una copia grabable. Cuando un procesador desea escribir una línea de la que uno o más procesadores tienen copias (ya sea de solo lectura o de escritura), la línea se invalida, obligando a todos los procesadores que actualmente tienen copias de la línea a renunciar a sus copias para que la solicitud el procesador puede obtener una copia en el estado apropiado.

Figure 8: Protocolo de coherencia de caché basado en invalidación.

| Events                                            | Processor1     | Processor 2    | Processor3     |
|---------------------------------------------------|----------------|----------------|----------------|
| Start                                             | No Copy        | No Copy        | No Copy        |
| Processor1 readsline                              | Read-Only Copy | No Copy        | No Copy        |
| Processor 2 readsline                             | Read-Only Copy | Read-Only Copy | No Copy        |
| Processor3 writes line (other copies invalidated) | No Copy        | No Copy        | Writable Copy  |
| Processor2 readsline                              | No Copy        | Read-Only Copy | Read-Only Copy |

Los protocolos basados en actualizaciones, como se ilustra en la figura 129, permiten que múltiples procesadores tengan copias grabables de una línea. Cuando un procesador escribe una línea de la que uno o más procesadores tienen copias, se produce una actualización, transmitiendo el nuevo valor de los datos en la línea a todos los procesadores de intercambio. Dependiendo de la aplicación, un protocolo basado en la invalidación o en la actualización puede ofrecer un mejor rendimiento.

---

## Página 12

Figure 9: Protocolo de coherencia de caché basado en la actualización.

| Events                                                      | Processor1    | Processor 2   | Processor3    |
|-------------------------------------------------------------|---------------|---------------|---------------|
| Start                                                       | No Copy       | No Copy       | No Copy       |
| Processor1 reads line                                       | Writable Copy | No Copy       | No Copy       |
| Processor 2 readsline                                       | Writable Copy | Writable Copy | No Copy       |
| Processor3 writes line (updates sent to processors 1 and 2) | Writable Copy | Writable Copy | Writable Copy |
| Processor 2 readsline (seesvalue writtenby Processor 3)     | Writable Copy | Writable Copy | Writable Copy |

Los protocolos basados en invalidación generalmente ofrecen un mejor rendimiento en aplicaciones con una ubicación de datos importante, ya que los protocolos basados en actualizaciones requieren una comunicación cada vez que se escribe una línea compartida. Los protocolos basados en invalidación solo incurren en comunicación cuando un procesador que no tiene una copia de una línea necesita acceder a la línea o un procesador con una copia de solo lectura necesita escribir la línea, lo que puede resultar en costos de comunicación mucho más bajos. si los procesadores realizan muchas operaciones de memoria entre el momento en que acceden por primera vez a una línea y el momento en que otro procesador accede a la línea.

Por el contrario, los protocolos basados en actualizaciones pueden lograr un mejor rendimiento en programas donde un procesador actualiza varias veces un dato leído por muchos otros procesadores. En este caso, puede ser más eficiente enviar cada valor nuevo del dato a todos los procesadores que lo necesitan que invalidar todas las copias de la línea que contiene el dato cada vez que se escribe.

## 12.6.4 PROTOCOLO MESI

El protocolo MESI es un protocolo comúnmente utilizado de coherencia de caché basado en invalidación. En MESI, a cada línea en la memoria caché de un procesador se le asigna uno de los cuatro estados para rastrear qué memorias caché tienen copias de la línea: modificada, exclusiva, compartida o no válida. El estado inválido significa que el procesador no tiene una copia de la línea. Cualquier acceso a la línea requerirá que el sistema de memoria compartida envíe un mensaje de solicitud a la memoria que contiene la línea para obtener una copia de la línea. El estado compartido significa que el procesador tiene una copia de la línea, y que uno o más procesadores también tienen copias. El procesador puede leer desde la línea, pero cualquier intento de escribir la línea requiere que las otras copias de la línea se invaliden. Si una línea está en el estado exclusivo, el procesador es el único que tiene una copia de la línea, pero no ha escrito la línea desde que adquirió la copia. El estado modificado significa que el procesador es el único con una copia de la línea, y ha escrito la línea desde que adquirió la copia. Tanto en el estado exclusivo como en el modificado, el procesador puede leer y escribir la línea libremente.

---

## Página 13

MESI distingue entre los estados exclusivo y modificado para que el sistema pueda determinar dónde se almacena el valor más reciente de una línea. Si una línea es exclusiva en la memoria caché de un procesador, la copia de la línea en la memoria principal está actualizada, y el procesador puede descartar la línea si necesita invalidar la línea. Si se modifica, el procesador tiene el valor más reciente de la línea, y debe volver a escribir la línea en la memoria principal cuando se invalide. La Figura 12-10 muestra las transiciones de estado en el protocolo MESI.

Figure 10: Protocolo MESI

<!-- figura -->

---

## Página 14

## 12.6.5 SISTEMAS DE MEMORIA COMPARTIDA BASADOS EN BUS

Un diseño común para los sistemas de memoria compartida es el sistema basado en el bus que se muestra en la figura 12-11. En estos sistemas, se utiliza un bus como la red de comunicaciones que conecta los procesadores entre sí y el sistema de memoria centralizada. Los sistemas de memoria compartida basados en el bus se utilizan porque el bus permite que una cantidad variable de procesadores se comuniquen entre sí sin cambiar el hardware y porque el bus facilita la implementación de la coherencia del caché. La principal desventaja de los sistemas de memoria compartida basados en bus es que el ancho de banda disponible sobre el bus no crece a medida que aumenta el número de procesadores en el sistema, lo que los hace inadecuados para multiprocesadores con más de unos pocos procesadores.

Figure 11: Sistema de memoria compartida basado en bus.

<!-- figura -->

Mantener la coherencia de la memoria caché en un multiprocesador basado en el bus es fácil porque cada procesador en el sistema puede observar el estado del bus de memoria, lo que le permite ver las solicitudes que otros procesadores hacen a la memoria principal. Esto se llama indagación de caché, porque todos los cachés espían las acciones de los otros procesadores. Cuando un procesador hace una referencia de memoria a una dirección que está contenida en el caché de otro procesador, el otro procesador puede ver la solicitud, responder con los datos requeridos y modificar el estado de su copia de manera apropiada sin involucrar a la memoria principal. Por lo tanto, las referencias de memoria en un sistema de memoria compartida basado en el bus en realidad pueden completarse más rápido si algún otro procesador tiene una copia de la línea requerida que si la línea tiene que leerse desde la memoria principal.

---

## Página 15

## 12.6.6 SINCRONIZACION

Un problema con los sistemas de memoria compartida es que hay poco pedido de operaciones entre procesadores. En los sistemas de paso de mensajes, un procesador que ejecuta una operación RECIBIR sabe que el procesador de envío ha ejecutado su ENV ÍO coincidente antes de que la recepción finalice, porque el receptor no puede completarse hasta que se haya completado el ENV ÍO. En los sistemas de memoria compartida, las referencias de memoria pueden ocurrir en cualquier momento, por lo que los programas deben realizar operaciones de sincronización explícitas cuando sea necesario que las operaciones se realicen en un orden particular.

Hay dos operaciones de sincronización comunes: barreras y bloqueos. Las barreras requieren que cada procesador en el multiprocesador llegue al inicio de la operación de barrera antes de que cualquier procesador pueda completar la barrera. Son útiles cuando un programa se ejecuta en fases que deben completarse antes de que pueda comenzar la siguiente fase. Por ejemplo, una simulación meteorológica paralela podría utilizar barreras para garantizar que todos los procesadores hayan terminado de simular el tiempo de una hora determinada antes de permitir que alguno de ellos comience a simular la hora siguiente.

Los bloqueos garantizan que solo un procesador a la vez acceda a una variable determinada o ejecute un procedimiento determinado. Cuando un procesador ejecuta una operación de bloqueo, se detiene hasta que se le haya otorgado acceso al bloqueo, en cuyo punto puede continuar. Cuando el procesador termina con la variable o el procedimiento, ejecuta una operación de desbloqueo para permitir otro acceso al procesador.

Existen varias implementaciones diferentes de barreras y bloqueos, con diferentes implementaciones que se adaptan mejor a diferentes redes, arquitecturas de procesadores y cantidad de procesadores. La elección de un programador de cómo implementar operaciones de sincronización y dónde se deben ubicar las operaciones de sincronización en un programa tiene un gran impacto en el rendimiento de un programa, y este es uno de los desafíos más importantes para aprender a programar multiprocesadores de manera efectiva.

## 12.7 Comparando el paso de mensajes y la memoria compartida

Es probable que el paso de mensajes y la memoria compartida continúen siendo los paradigmas dominantes de comunicación de multiprocesadores en el futuro previsible. Cada enfoque tiene sus ventajas y desventajas que evitan que un método sea dominante sobre el otro. La ventaja más significativa de los sistemas de memoria compartida es que la computadora maneja la comunicación, lo que hace posible escribir un programa paralelo sin tener en cuenta cuándo los datos deben comunicarse de un procesador a otro. Sin embargo, para lograr un buen rendimiento, el programador debe considerar cómo los procesadores utilizan los datos para minimizar la comunicación entre procesadores (solici- tudes, invalidaciones y actualizaciones). Esto es particularmente cierto en los sistemas de memoria compartida con memorias distribuidas, porque el programador también debe pensar en qué memoria del procesador debe tener la copia principal de un dato.

---

## Página 16

La desventaja de los sistemas de memoria compartida es que la capacidad del programador para controlar la comunicación entre procesadores es limitada, ya que el sistema maneja todas las comunicaciones. En muchos sistemas, la transferencia de un gran bloque de datos entre procesadores es más eficiente si se realiza como una comunicación, lo que no es posible en los sistemas de memoria compartida, ya que el hardware controla la cantidad de datos transferidos a la vez. El sistema también controla cuándo ocurre la comunicación, lo que dificulta el envío de datos a un procesador que lo necesitará más adelante para evitar que el procesador tenga que solicitar los datos y luego esperarlos.

Los sistemas de paso de mensajes pueden lograr una mayor eficiencia que los sistemas de memoria compartida al permitir que el programador controle la comunicación entre los procesadores, pero esto tiene el costo de requerir que el programador especifique explícitamente todas las comunicaciones en el programa. Controlar la comunicación puede mejorar la eficiencia al permitir que los datos se comuniquen en el momento en que están disponibles, en lugar de cuando se necesita, y al unir la cantidad de datos comunicados en cada mensaje a las necesidades de la aplicación en lugar del tamaño de línea del sistema que la aplicación se ejecuta. Además, los sistemas de paso de mensajes requieren menos operaciones de sincronización que los sistemas de memoria compartida, porque las operaciones SEND y RECEIVE proporcionan una gran cantidad de la sincronización requerida por sí mismos.

En general, los sistemas de paso de mensajes son muy atractivos para muchos cálculos científicos, porque la estructura regular de estas aplicaciones facilita la determinación de qué datos deben comunicarse entre los procesadores. Los sistemas de memoria compartida son más atractivos para aplicaciones irregulares, debido a la dificultad de determinar qué comunicación se requiere en el momento en que se escribe el programa. Debido a que cada modelo de programación es más adecuado para un conjunto diferente de aplicaciones, muchos multiprocesadores están comenzando a brindar soporte tanto para el paso de mensajes como para la memoria compartida en el mismo sistema. Esto permite a los programadores elegir el modelo de programación que mejor se adapte a su aplicación. También permite la paralelización incremental, en la cual un programa se escribe primero en un estilo de memoria compartida para reducir el tiempo de implementación. Una vez que el programa está funcionando correctamente, las comunicaciones de tiempo crítico se reescriben en el paso de mensajes para optimizar el rendimiento, lo que permite al programador intercambiar esfuerzos de implementación adicionales por un rendimiento mejorado a un grano fino.

## 12.8 Resumen

Este capítulo ha proporcionado una introducción a los multiprocesadores, sistemas que combinan múltiples procesadores para mejorar el rendimiento. El rendimiento de un solo procesador está limitado por la tecnología de fabricación subyacente, y los multiprocesadores ofrecen una técnica para aumentar la velocidad más allá de este límite, aunque con un costo de hardware significativamente mayor. El rendimiento del multiprocesador generalmente se mide por la aceleración del multiprocesador en un sistema de un solo procesador. La aceleración ideal de un procesador múltiple es igual a la cantidad de procesadores en el sistema, aunque la mayoría de los programas logran reducciones de velocidad más bajas debido a los costos de comunicación, sincronización y equilibrio de carga. Algunos programas logran aceleraciones superlineales al ser más eficientes en multiprocesadores que en uniprocesadores.

---

## Página 17

Los dos modelos principales de programación para multiprocesadores son el paso de mensajes y la memoria compartida. Los sistemas de paso de mensajes requieren que el programador inserte operaciones explícitas de SEND y RECEIVE en el programa para comunicar datos entre procesadores, mientras que los sistemas de memoria compartida mantienen un espacio de direcciones compartido que permite que cualquier procesador vea datos escritos por cualquier otro procesador. Los sistemas de paso de mensajes a menudo son más eficientes que los sistemas de memoria compartida, pero los programas de memoria compartida generalmente requieren menos esfuerzo para implementar que los programas de paso de mensajes.

Los sistemas multiprocesador son un área de investigación activa. Los esfuerzos de investigación se enfocan en reducir los costos de comunicación y sincronización para mejorar el rendimiento y en desarrollar técnicas de programación que reduzcan la cantidad de esfuerzo requerido para lograr buenas aceleraciones.

---

## Página 18

## 12.9 Problemas Resueltos

12.1 Explique por qué los costos de comunicación y sincronización hacen que muchos programas logren velocidades más bajas que las velocidades lineales en los multiprocesadores.

## Solución

Una forma de ver esto es que los costos de sincronización y comunicación son un trabajo adicional que tiene que hacer la versión paralela del programa que la versión secuencial (un procesador) no tenía que hacer. Por lo tanto, el trabajo total que tiene que hacer la versión multiprocesador de un programa es la suma del trabajo que el programa secuencial tuvo que hacer más los tiempos de sincronización y comunicación. Cuando este trabajo total se divide entre los n procesadores en un multiprocesador, cada procesador tiene más trabajo que hacer que 1/n del programa original, por lo que la aceleración total es menor que n .

## 12.2 Explique por qué un equilibrio de carga deficiente conduce a una aceleración menor que la lineal.

## Solución

En un multiprocesador, un programa no se completa hasta que cada procesador haya completado su fracción del programa general. Si un programa tiene poca carga equilibrada, algunos de los procesadores tienen más trabajo del que deben hacer, por lo que tardan más tiempo en completar su parte del programa que si el trabajo estuviera dividido en partes iguales, lo que significa que el tiempo total de ejecución del programa es más largo de lo que sería con una división de trabajo par.

12.3 Un programa ejecuta repetidamente un ciclo que tiene 120 iteraciones. Cada iteración toma 10,000 ciclos. En los sistemas multiprocesador, se requieren 50,000 ciclos para sincronizar los procesadores una vez que se han completado todas las iteraciones del ciclo.

- a. ¿Cuál es el tiempo de ejecución de cada ciclo en un sistema uniprocesador?
- b. ¿Cuál es el tiempo de ejecución de cada ciclo en un sistema de 2 procesadores, y cuál es la aceleración sobre el sistema uniprocesador?
- c. ¿Cuál es el tiempo de ejecución de cada bucle en un sistema de 4 procesadores, y cuál es la aceleración sobre el sistema de uniprocesador?

## Solución

---

## Página 19

- a. 120 iteraciones × 10 000 ciclos = 1200000 ciclos.
- b. En un sistema de dos procesadores, cada procesador manejaría 60 iteraciones, para un tiempo de ejecución base de 600,000 ciclos. Al agregar el tiempo de comunicación, se obtiene un tiempo de ejecución de 650,000 ciclos y una aceleración de 1.85.
- c. Cada procesador ejecuta 30 iteraciones, para un tiempo de ejecución de 350,000 ciclos y una aceleración de 3.43.

12.4 Suponga los mismos parámetros para el programa que en el problema 12.3, pero ignore el tiempo de sincronización. En su lugar, suponga que cada iteración tiene un costo de comunicación plana de 500 ciclos por procesador en el sistema (es decir, 1000 ciclos / iteración en un sistema de dos procesadores más 500 ciclos / iteración por cada procesador adicional). ¿Cuál sería la aceleración si el programa se ejecutara en un sistema con dos, cuatro u ocho procesadores?

## Solución

Con dos procesadores, cada procesador ejecuta 60 iteraciones. Cada iteración tiene un tiempo de ejecución base de 10,000 ciclos, más 1000 ciclos, para un tiempo total de ejecución de 660,000 ciclos y una aceleración de 1.82. Con cuatro procesadores, cada procesador ejecuta 30 iteraciones, y el costo de comunicación por iteración es de 2000 ciclos, por lo que el tiempo de ejecución es de 360,000 ciclos y la aceleración es de 3,33. Con ocho procesadores, el tiempo de comunicación es de 4000 ciclos por iteración, hay 15 iteraciones por procesador y el tiempo de ejecución es de 210,000 ciclos. Esto le da una aceleración de 5.71.

12.5 Un programa consta de cinco tareas, que tienen tiempos de ejecución de 2000, 4000, 6000, 8000 y 10,000 ciclos. No es posible dividir la ejecución de una tarea entre múltiples procesadores, pero no hay costos de comunicación o sincronización. Si las tareas se distribuyen entre los procesadores para lograr el tiempo de ejecución más corto, cuál es la aceleración para ejecutar el programa con:

- a. Dos procesadores
- b. Cuatro procesadores
- c. Ocho procesadores

## Solución

En un procesador, el tiempo de ejecución del programa es de 30,000 ciclos, la suma de los tiempos de ejecución de las tareas.

- a. La división de tareas más pareja entre los procesadores da 16,000 ciclos de trabajo a un procesador y 14,000 a otro, por lo que el tiempo de ejecución en dos procesadores es de 16,000 ciclos, lo que da una aceleración de 1.875.

---

## Página 20

- b. En cuatro procesadores, la distribución de tareas más uniforme asigna 10,000 ciclos de trabajo a un procesador, 8000 al segundo y 6000 a cada uno de los otros dos. Esto da un tiempo de ejecución de 10,000 ciclos, para una aceleración de 3.
- c. En una máquina de ocho procesadores, la mejor división es asignar una tarea a cada procesador (dejando tres sin trabajo que hacer), lo que da un tiempo de ejecución de 10,000 ciclos (limitado por la tarea más larga) y una aceleración de 3.

12.6 Un programa hace referencia a 280 KB de datos. Cuando se ejecuta en un multiprocesador, muestra una aceleración menor que la lineal en dos o cuatro procesadores, pero una aceleración superlineal en ocho. ¿Cuál es la explicación más probable para la aceleración superlineal si cada procesador tiene 64 KB de caché?

## Solución

La mayor cantidad de caché en el sistema multiprocesador es la explicación más probable. Con uno, dos o cuatro procesadores, la cantidad total de caché es menor que la cantidad de datos a los que se hace referencia. Con ocho procesadores, hay un total de 512 KB de caché en el sistema, que es mayor que los 280 KB de datos a los que hace referencia el programa. Por lo tanto, todo el conjunto de datos puede caber en la memoria caché en ocho procesadores, lo que mejora el rendimiento y permite la aceleración superlineal.

12.7 Un programa de paso de mensajes se ejecuta en dos procesadores. En este sistema, la demora desde que se envía un mensaje hasta cuando está disponible para ser recibido en el procesador de destino es de 1000 ciclos, y se requieren 500 ciclos para completar una operación RECEPCION si el mensaje que se está recibiendo está disponible.

- a. ¿Cuál es la demora más corta posible entre el momento en que se envía un mensaje y cuando el contenido del mensaje está disponible para ser utilizado por el programa en el procesador de destino?
- b. En el ciclo 100, el programa que se ejecuta en el procesador 0 envía un mensaje al procesador 1. En el ciclo 200, el programa que se ejecuta en el procesador 1 ejecuta una operación RECEIVE para recibir el mensaje. ¿Cuándo se completa la recepción?
- c. ¿Cuándo se completará la operación RECEIVE de la parte b de este ejercicio si el programa que se ejecuta en el procesador 1 ejecutó el RECEIVE en el ciclo 2000 en lugar del ciclo 200?

---

## Página 21

## Solución

- a. 1500 ciclos. El mensaje tarda 1000 ciclos en llegar al procesador de destino y otros 500 en recibirlo el programa que se ejecuta en el procesador de destino.
- b. La forma de abordar este problema es darse cuenta de que la operación RECEIVE se bloquea hasta que el mensaje llega al procesador 1, luego toma 500 ciclos para completarse. Como el mensaje se envió en el ciclo 100, llega al procesador 1 en el ciclo 1100, y el RECEPTOR se completa en el ciclo 1600.
- c. En este caso, el mensaje aún llega al procesador 1 en el ciclo 1100, ya que se envió en el ciclo 100. Sin embargo, el programa que se ejecuta en el procesador 1 espera hasta el ciclo 2000 para ejecutar la operación RECEIVE. Como el mensaje que se está recibiendo ya ha llegado al procesador 1 cuando se ejecuta RECEIVE, el RECEIVE se completa en 500 ciclos, en el ciclo 2500.

12.8 Un programa de paso de mensajes que se ejecuta en dos procesadores ejecuta la siguiente secuencia de tareas:

¿Cuál es el tiempo de ejecución total de este programa (es decir, cuándo se completa la última tarea en el procesador que lleva más tiempo)? Use los parámetros de temporización del mensaje del problema 12.7. Para este problema, suponga que un procesador que envía un mensaje está ocupado durante todo el tiempo de 1000 ciclos que tarda el mensaje en llegar al procesador de destino.

## Solución

El mejor enfoque para este problema es rastrear cómo los eventos proceden en cada procesador. Ambos procesadores comienzan al mismo tiempo. En el ciclo 500, el procesador 1 envía el mensaje 1 al procesador 2, que llega al ciclo 1500. El procesador 1 luego calcula 500 ciclos e intenta recibir el mensaje 2 en el ciclo 2000. El procesador 0 intenta comenzar a recibir el mensaje 1 en el ciclo 1000, pero no llega hasta el ciclo 1500, por lo que RECEIVE se completa en el ciclo 2000. El procesador 1 luego calcula para 2000 ciclos y envía el mensaje 2 comenzando en el ciclo 4000, que llega en el ciclo 5000. El procesador 0 luego calcula 5000 ciclos, completando su tarea en ciclo 10,000. Mientras tanto, el procesador 1 ha estado esperando el mensaje 2 desde el ciclo 2000, y el RECEIVE finalmente se completa en el ciclo 5500. El procesador 1 luego calcula para 7000 ciclos, terminando en el ciclo 12,500.

---

## Página 22

El tiempo total de ejecución para el programa es el mayor de los tiempos de ejecución en los dos procesadores, por lo que el tiempo de ejecución es de 12,500 ciclos.

12.9 Un sistema de memoria compartida de cuatro procesadores implementa el protocolo MESI para la coherencia del caché. Para la siguiente secuencia de referencias de memoria, muestre el estado de la línea que contiene la variable a en la memoria caché de cada procesador después de que se resuelva cada referencia. Todos los procesadores comienzan con la línea que contiene un inválido en su caché.

## Operaciones:

read a (procesador 0)

read a (procesador 1)

read a (procesador 2)

write a (procesador 3)

read a (procesador 0)

## Solución

| Operation                                            | Processor 0   | Processor1   | Processor2   | Processor3   |
|------------------------------------------------------|---------------|--------------|--------------|--------------|
| POreads a Pl reads a P2 reads a P3writes a POreads a | E S S 一 S    | I S S I      | I I S 一 I   | I I I M S    |

12.10 Suponga que el protocolo utilizado en el sistema del problema 12.9 devolvió una copia compartida en lugar de una copia exclusiva cuando se lee una ubicación que no está en la memoria caché de ningún procesador. Entonces, ¿cuál sería el estado de la ubicación de la memoria que contiene a después de cada operación de ese ejercicio?

## Solución

| Operation                                            | Processor0   | Processor1   | Processor2   | Processor3   |
|------------------------------------------------------|--------------|--------------|--------------|--------------|
| POreadsa P1 reads a P2 reads a P3writes a PO reads a | S S S I S    | S S I I      | I I S I I    | I I M S      |

12.11 Para la secuencia de operaciones en el problema 12.9, muestre el estado de la línea en cada procesador si se usa un protocolo de memoria compartida basado en actualizaciones. Supongamos que el protocolo de memoria compartida tiene tres estados: inválido, cuando el nodo no tiene copia de la línea; exclusivo, cuando el nodo es el único nodo que tiene una copia de la línea; y compartido, cuando varios nodos tienen copias de la línea.

---

## Página 23

## Solución

| Operation   | Processor0   | Processor1   | Processor2   | Processor3   |
|-------------|--------------|--------------|--------------|--------------|
| POreadsa    | E            | I            | I            | I            |
| P1 reads a  | S            | S            | I            | I            |
| P2 reads a  | S            | S            | S            | I            |
| P3 writes a | S            | S            | S            | S            |
| PO reads a  | S            | S            | S            | S            |

En la secuencia de operaciones del problema 12.11, ¿cuántos mensajes de actualización se requieren? Cuente un mensaje de actualización para cada nodo que deba ser informado sobre el nuevo valor de una ubicación. (Esto modela la ejecución de un protocolo basado en actualizaciones en un sistema con una red que solo permite la comunicación punto a punto. Los sistemas que brindan soporte para la transmisión de datos a todos los nodos, como los multiprocesadores basados en buses, pueden requerir menos actualizar mensajes.)

## Solución

Los mensajes de actualización solo se producen cuando se escribe una ubicación, y solo hay una escritura en la secuencia de operaciones (la escritura en a por el procesador 3). En el momento en que se produce la escritura, otros tres procesadores tienen copias de a, por lo que los mensajes de actualización deben enviarse a cada uno de ellos. Por lo tanto, se requieren tres mensajes de actualización.

## 12.13

- a. Sugiera algunas explicaciones de por qué los modelos de consistencia relajada pueden permitir un mayor rendimiento que los modelos de consistencia fuerte.
- b. ¿Por qué son más difíciles de programar los modelos de coherencia relajada que los modelos de coherencia fuertes?

(Nota: esta es una pregunta más abierta que la mayoría de las que se encuentran en este texto, y no una para la cual se puede encontrar una respuesta concreta en el capítulo).

---

## Página 24

## Solución

- a. Los modelos de coherencia fuerte requieren que todos los procesadores vean la misma vista de la memoria en todo momento, lo que requiere que cualquier cambio en la memoria se haga visible en todas partes en el multiprocesador a la vez. Esto puede requerir una gran cantidad de mensajes si los cambios a una ubicación dada son frecuentes. Por el contrario, los modelos de consistencia relajada generalmente solo requieren que las vistas de memoria de los diferentes procesadores sean consistentes en momentos específicos, como cuando lo solicita el programa. Esto significa que las operaciones de memoria ejecutadas en un solo procesador deben ser visibles para los otros procesadores cuando el programa lo solicita, lo que puede reducir la cantidad de comunicación requerida. Por ejemplo, si un procesador determinado realizó 10 escrituras en una ubicación particular entre las veces que el programa solicitó que la memoria se hiciera consistente, solo el valor final de la ubicación tendría que transmitirse a los otros procesadores mediante mensajes de actualización o invalidación de líneas de caché . En un sólido modelo de coherencia de memoria, las 10 escrituras tendrían que hacerse visibles para otros procesadores, lo que requeriría más comunicación.
- b. La principal complejidad adicional involucrada en la programación para un modelo de consistencia fuerte es que el programador debe decidir cuándo la memoria debe hacerse consistente y colocar las solicitudes para que la memoria sea consistente en el programa. Además, es posible que diferentes procesadores tengan diferentes valores para una ubicación de memoria que se haya escrito desde la última solicitud para que la memoria sea consistente. Esto puede provocar errores si el programador no tiene cuidado.

12.14 Para programas con cada uno de los siguientes conjuntos de características, ¿sería una mejor opción un multiprocesador de memoria compartida o un multiprocesador de paso de mensajes, siendo todos los demás factores iguales?

- a. Los valores tienden a calcularse mucho antes de que se usen.
- b. La estructura de control es muy complicada, lo que dificulta predecir qué datos necesitará cada procesador.

## Solución

- a. En este caso, un sistema de envío de mensajes podría ofrecer un mejor rendimiento porque un sistema de paso de mensajes podría enviar valores a los procesadores que los necesitarán cuando se calculen los valores, de modo que los valores lleguen a sus destinos antes de que sean necesarios. Esto oculta el retraso de comunicación de los procesadores que necesitan los valores, mejorando el rendimiento. Por el contrario, un sistema de memoria compartida solo comunica datos cuando lo solicita un procesador,

---

## Página 25

por lo que el programa solicitante debe esperar a que se envíen los datos antes de que puedan continuar.

- b. Un sistema de memoria compartida probablemente sea mejor para este programa, ya que comunica implícitamente los datos a los procesadores a medida que lo referencian. El programador no tiene que ser capaz de predecir toda la comunicación requerida por el programa, que puede ser muy difícil en aplicaciones irregulares.

Para implementar un programa como este en un sistema de envío de mensajes, el programador debería enviar todos los valores de datos a cualquier procesador que los necesite o hacer que los programas soliciten datos de los procesadores que los tienen cuando necesitan los datos. Enviar datos a cualquier procesador que pueda necesitarlo resulta en comunicación innecesaria, mientras los programas solicitan los datos que necesitan efectivamente convierte el sistema de paso de mensajes en un sistema de memoria compartida, excepto que los programas deben manejar las solicitudes explícitamente en lugar de confiar en el hardware para manejarlos.
