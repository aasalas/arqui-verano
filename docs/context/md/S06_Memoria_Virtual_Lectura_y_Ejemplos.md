<!-- Fuente: docs/context/presentaciones/Semana_6/Memoria_Virtual__Lectura_y_Ejemplos.pdf | Docling, ocr=True -->
# Memoria_Virtual__Lectura_y_Ejemplos

## Página 1

## CAPÍTULO 10: Memoria Virtual

## 10.1 Objetivos

La memoria virtual es una técnica que se utiliza tanto para permitir que el almacenamiento magnético, como los discos duros, sirva como un nivel en el sistema de memoria, como para proporcionar protección entre los programas que se ejecutan en el mismo sistema, de modo que un programa no pueda modificar los datos de otro.

Después de completar este capítulo, deberías:

- Entender la memoria virtual, las direcciones virtuales y las direcciones físicas .
- Ser capaz de resolver problemas que involucren memoria virtual y traducción de direcciones .
- Entender los búferes de traducción adelantada (TLB) y ser capaz de resolver problemas relacionados con ellos.
- Entender y ser capaz de razonar sobre la forma en que la memoria virtual proporciona protección en los sistemas informáticos modernos.

## 10.2 Introducción

El costo de la memoria era una limitación significativa en los primeros sistemas informáticos. Antes del desarrollo de las DRAM semiconductoras, la tecnología de memoria más frecuente era la memoria de núcleos, en la que se utilizaba un anillo de material magnético en forma de rosquilla para almacenar cada bit de datos. El gasto de producir estos anillos magnéticos y el costo involucrado en ensamblarlos en dispositivos de memoria condujo a capacidades de memoria limitadas en muchas máquinas, a menudo menores a las requeridas por los programas.

Para abordar este problema, se desarrolló la memoria virtual. En un sistema de memoria virtual, los discos duros u otros medios magnéticos forman la capa inferior de la jerarquía de memoria, con las DRAM o la memoria de núcleos formando el nivel de memoria principal de la jerarquía. Los programas no pueden acceder directamente a los datos almacenados en los medios magnéticos. En su lugar, el espacio de direcciones de un programa se divide en páginas , bloques contiguos de datos que se almacenan en los medios magnéticos. En los sistemas modernos, las páginas suelen tener un tamaño de 2 a 8 KB, aunque algunos sistemas brindan soporte para páginas de múltiples tamaños. Cuando se hace referencia a una página de datos, el sistema la copia en la memoria principal, permitiendo el acceso. Esto puede requerir que otra página de datos se copie de la memoria principal a los medios magnéticos para hacer espacio para la página entrante.

---

## Página 2

Cada programa tiene su propio espacio de direcciones virtuales, que es el conjunto de direcciones que los programas utilizan para las operaciones de carga y almacenamiento. El espacio de direcciones físicas es el conjunto de direcciones utilizadas para referenciar ubicaciones en la memoria principal, y los términos dirección virtual y dirección física se utilizan para describir las direcciones en los espacios de direcciones virtuales y físicos. El espacio de direcciones virtuales se divide en páginas, algunas de las cuales se han copiado en marcos de página (ranuras en la memoria principal donde se puede almacenar una página de datos) porque han sido referenciadas recientemente, y algunas de las cuales residen solo en el disco. Las páginas siempre están alineadas en un múltiplo de la longitud de la página, por lo que nunca se superponen. Los términos página virtual y página física se utilizan para describir una página de datos en los espacios de direcciones virtuales y físicos, respectivamente. Se dice que las páginas que se han cargado en la memoria principal desde el disco han sido mapeadas en la memoria principal.

La memoria virtual permite que una computadora actúe como si su memoria principal fuera mucho más grande de lo que realmente es. Cuando un programa hace referencia a una dirección virtual, no puede darse cuenta, excepto midiendo la latencia de la operación, si la dirección virtual residía en la memoria principal de la computadora o si tuvo que ser recuperada de los medios magnéticos. Así, la computadora puede intercambiar páginas hacia y desde la memoria principal según sea necesario, lo que permite a los programas referenciar más datos de los que se pueden almacenar en la memoria principal en un momento dado.

## 10.3 Traducción de Direcciones

Los programas que se ejecutan en un sistema con memoria virtual utilizan direcciones virtuales como argumentos para las instrucciones de carga y almacenamiento, pero la memoria principal utiliza direcciones físicas para registrar las ubicaciones donde realmente se almacenan los datos. Siempre que un programa realiza una referencia a la memoria, la dirección virtual que utiliza debe convertirse en la dirección física equivalente, un proceso conocido como traducción de direcciones .

Cuando un programa de usuario ejecuta una instrucción que hace referencia a la memoria, el sistema operativo accede a la tabla de páginas, una estructura de datos en la memoria que contiene el mapeo de direcciones virtuales a físicas, para determinar si la página virtual que contiene la dirección referenciada por la operación está actualmente mapeada en una página física. Si es así, el sistema operativo determina la dirección física que corresponde a la dirección virtual a partir de la tabla de páginas, y la operación continúa, utilizando la dirección física para acceder a la memoria principal. Si la página virtual que contiene la dirección referenciada no está actualmente mapeada en una página física, ocurre un fallo de página

---

## Página 3

(page fault), y el sistema operativo recupera la página que contiene los datos solicitados de la memoria, cargándola en un marco de página y actualizando la tabla de páginas con la nueva traducción. Una vez que la página ha sido leída en la memoria principal desde el disco y la tabla de páginas actualizada, se puede determinar la dirección física de la página y completar la referencia de memoria. Si todos los marcos de página en el sistema ya contienen datos, uno de ellos debe ser desalojado a los medios magnéticos para hacer espacio para la página entrante.

<!-- figura -->

---

## Página 4

Fig. 10-2. Address translation.

<!-- figura -->

Debido a que tanto las páginas virtuales como las físicas siempre están alineadas en un múltiplo de su tamaño, la tabla de páginas no necesita mantener el rastro de la dirección virtual o física completa de una página. En cambio, las direcciones virtuales se dividen en un identificador de página virtual llamado número de página virtual, o VPN, y un conjunto de bits que describe el desplazamiento (offset) desde el inicio de la página virtual hasta la dirección virtual. Las páginas físicas se dividen de manera similar en un número de página física (PPN) y un desplazamiento.

Cuando se traduce una dirección virtual, el sistema operativo busca la entrada correspondiente al VPN en la tabla de páginas y devuelve el PPN correspondiente. Los bits de desplazamiento de la dirección virtual se concatenan luego al PPN para generar la dirección física.

Fig. 10-3.  Virtual and physical addresses.

<!-- figura -->

EJEMPLO En un sistema con direcciones virtuales de 64 bits y direcciones físicas de 43 bits

---

## Página 5

(similar a algunos de los primeros procesadores de 64 bits), ¿cuántos bits se requieren para el VPN y el PPN si las páginas tienen un tamaño de 8 KB?

Solución: log2(8 KB) = 13, por lo que se requieren 13 bits para el campo de desplazamiento tanto de la dirección virtual como física. Por lo tanto, se requieren 51 (64 - 13) bits para el número de página virtual, y 30 bits para el número de página física.

Fig. 10-4. Converting virtual addresses to physical addresses.

<!-- figura -->

## 10.4 Paginación por Demanda vs. Intercambio (Swapping)

El sistema de memoria virtual descrito anteriormente es un ejemplo de paginación por demanda (demand paging), el tipo de memoria virtual más utilizado en la actualidad. En la paginación por demanda, las páginas de datos solo se llevan a la memoria principal cuando un programa accede a ellas. Cuando ocurre un cambio de contexto, el sistema operativo no copia ninguna de las páginas del programa antiguo en el disco ni ninguna de las páginas del nuevo programa en la memoria principal. Simplemente comienza a ejecutar el nuevo programa y recupera las páginas de ese programa a medida que se referencian.

El intercambio (swapping) es una técnica relacionada que utiliza medios magnéticos para almacenar el estado de los programas que no se están ejecutando actualmente. En un sistema que utiliza el intercambio, el sistema operativo trata todos los datos de un programa como una unidad atómica y mueve todos los datos hacia o desde la memoria principal de una sola vez.

---

## Página 6

Los sistemas de paginación por demanda tienen la ventaja de que solo obtienen del disco las páginas de datos que un programa realmente utiliza. Si un programa solo necesita referenciar una fracción de sus datos durante cada intervalo de tiempo de ejecución, esto puede reducir significativamente la cantidad de tiempo que se pasa copiando datos desde y hacia el disco. Además, los sistemas que utilizan el intercambio típicamente no pueden usar su almacenamiento magnético para permitir que un solo programa referencie más datos de los que caben en la memoria principal. Para la mayoría de las aplicaciones, las ventajas de la paginación por demanda superan las desventajas.

## 10.5 Tablas de Páginas

El sistema operativo utiliza una estructura de datos conocida como tabla de páginas para llevar la cuenta de cómo las direcciones virtuales se asignan a las físicas. Debido a que cada programa tiene su propio mapeo de direcciones, se requieren tablas de páginas separadas para cada programa en el sistema. La implementación más simple es solo una matriz de entradas en la tabla de páginas, una entrada por cada página virtual, y se conoce como tabla de páginas de un solo nivel .

Las entradas de la tabla de páginas generalmente contienen un número de página física, un bit válido y un bit de modificación (dirty bit). El bit válido codifica si la página virtual correspondiente a la entrada está actualmente mapeada en la memoria física. El bit sucio registra si la página ha sido escrita o no desde que fue traída a la memoria principal.

---

## Página 7

<!-- figura -->

Fig. 10-5. Single-level page table.

_(página gráfica: sin texto extraíble)_

---

## Página 8

Virtual Address

Fig. 10-6.  Address translation using a page table.

<!-- figura -->

---

## Página 9

## 10.5.1 Tablas de Páginas Multinivel

Las tablas de páginas pueden requerir una gran cantidad de almacenamiento. Por ejemplo, una tabla de páginas de un solo nivel para un sistema con un espacio de direcciones de 32 bits y páginas de 4 KB requeriría 2^20 entradas. Para abordar este problema, los diseñadores utilizan tablas de páginas multinivel, que permiten que gran parte de la tabla de páginas se almacene en la memoria virtual y se mantenga en el disco cuando no esté en uso. En una tabla de páginas multinivel, la tabla en sí se divide en páginas y se organiza en una jerarquía.

Virtual Address

<!-- figura -->

VPN

Group 1

Group 2

Group 3

Offset

Group size = log2 of number of page table entries that fit in a page

Fig. 10-7. Address division for multilevel page tables.

Para realizar una traducción de direcciones, el VPN de una dirección se divide en grupos de bits, donde cada grupo contiene un número de bits igual al logaritmo en base 2 del número de entradas de la tabla de páginas en una página de datos. El grupo de bits de mayor orden se utiliza luego para seleccionar una entrada en la página de nivel superior de la tabla de páginas. Esta entrada contiene la dirección de la página de datos que contiene el siguiente conjunto de entradas que se buscarán. El proceso se repite hasta que se encuentra el nivel más bajo, que contiene el PPN para la página deseada.

EJEMPLO En un sistema con direcciones de 32 bits y páginas de 4 KB, ¿cuántos niveles se requieren en una tabla de páginas multinivel? Asume que cada entrada en la tabla de páginas ocupa 4 bytes de almacenamiento. Solución: Con páginas de 4 KB y entradas de 4 bytes, cada página puede contener 2^10 entradas, por lo que cada grupo de bits en el VPN tiene 10 bits de longitud. El campo de desplazamiento para páginas de 4 KB es de 12 bits, por lo que el VPN requerido para este sistema tiene una longitud de 20 bits. Por lo tanto, hay 2 grupos de bits en cada VPN, y 2 niveles en la tabla de páginas.

---

## Página 10

third level.

Address translation with multilevel page table. Fig. 10-8.

<!-- figura -->

---

## Página 11

## 10.5.2 Tablas de Páginas Invertidas

Incluso con tablas de páginas multinivel, la cantidad de almacenamiento requerida para contener las tablas de páginas que pueden mapear todo el espacio de direcciones de un procesador moderno es enorme. Las tablas de páginas invertidas son una técnica que reduce en gran medida la cantidad de almacenamiento requerido. Una tabla de páginas invertida consta de un conjunto de entradas, una por cada marco de página física en el sistema. Cada entrada en la tabla de páginas invertida contiene el VPN de la página virtual mapeada en ese marco de página. Por lo tanto, la cantidad de almacenamiento requerida para la tabla de páginas depende de la cantidad de memoria principal en el sistema, no del tamaño del espacio de direcciones virtuales.

## 10.6 Búferes de Traducción Adelantada (TLBs)

Una desventaja importante de usar tablas de páginas para la traducción de direcciones es que se debe acceder a la tabla de páginas en cada referencia de memoria. Para reducir esta penalización, los procesadores que utilizan memoria virtual incorporan búferes de traducción adelantada (Translation Lookaside Buffers, TLBs) que actúan como cachés para la tabla de páginas. Siempre que un programa realiza una referencia a la memoria, la dirección virtual se envía al TLB para determinar si contiene una traducción para la dirección. Si es así, el TLB devuelve la dirección física de los datos y la referencia a memoria continúa. Si no, ocurre un fallo de TLB (TLB miss) y el sistema busca en la tabla de páginas para una traducción.

## 10.6.1 Fallos de TLB vs. Fallos de Página

En un sistema que contiene un TLB, hay tres escenarios posibles:

1. Acierto en el TLB (TLB Hit): El TLB contiene una traducción para la dirección virtual.
2. Fallo de TLB, pero la página está mapeada: El sistema accede a la tabla de páginas para encontrar la traducción, la copia en el TLB y continúa.
3. Fallo de TLB, y la página no está mapeada: El sistema accede a la tabla de páginas, determina que la dirección no está mapeada, y ocurre un fallo de página. El sistema operativo entonces carga la página desde el disco.

Los fallos de TLB y los fallos de página son manejados de manera muy diferente porque el tiempo para resolver cada evento es distinto. Los fallos de TLB toman un tiempo relativamente corto, generalmente unos pocos cientos de ciclos. Los fallos de página requieren acceder al disco, lo cual típicamente toma varios milisegundos.

---

## Página 12

<!-- figura -->

## 10.6.2 Organización del TLB

Los TLBs están organizados de manera similar a las cachés, teniendo una asociatividad y un número de conjuntos. Los tamaños de los TLB se describen generalmente en términos del número de entradas. Una entrada de TLB típica contiene un PPN, un bit válido, un bit sucio y el VPN de la página para la cual es una traducción.

Fig. 10-10. TLB entry.

<!-- figura -->

Los TLBs suelen ser mucho más pequeños que la(s) caché(s) de un sistema porque cada entrada en un TLB hace referencia a muchos más datos que una línea de caché.

EJEMPLO Suponga que un TLB tiene una tasa de aciertos del 95 por ciento y la penalización por fallo del TLB es de 150 ciclos. Asume que, en un acierto del TLB, la traducción de direcciones toma un tiempo cero. ¿Cuál es el tiempo promedio requerido para una traducción de direcciones? Solución: Al igual que con las cachés, el tiempo promedio para una traducción de direcciones es (Thit * Phit) + (Tmiss * Pmiss). Conectando las probabilidades y los números de retraso, obtenemos un tiempo de traducción de dirección promedio de 7.5 ciclos, una reducción de 20x con respecto al tiempo de traducción sin el TLB.

## 10.6.3 Superpáginas (Bloques de Páginas)

---

## Página 13

Un problema con los TLBs es que la cantidad de datos referenciados por los programas está creciendo rápidamente con el tiempo, pero el tamaño de las páginas crece bastante lentamente. Para abordar este problema, algunos procesadores ahora brindan la capacidad de mapear bloques más grandes de datos, llamados superpáginas o bloques de páginas, en cada entrada del TLB.

## 10.7 Protección

Además de permitir que los sistemas traten los medios magnéticos como un nivel de la jerarquía de memoria, la memoria virtual también es muy útil en sistemas informáticos multiprogramados porque proporciona protección de memoria, evitando que un programa acceda a los datos de otro. Cada programa tiene su propio espacio de direcciones virtuales, pero el espacio de direcciones físicas se comparte. El sistema de traducción de direcciones garantiza que las páginas virtuales utilizadas por cada programa se mapeen en páginas físicas diferentes.

## Esto tiene dos beneficios:

1. Evita que los programas accedan a los datos de los demás.
2. Un programa puede crear y utilizar direcciones en su propio espacio de direcciones virtuales sin interferencia de otros programas.

La desventaja de este enfoque es que el mapeo de direcciones virtuales a físicas se convierte en parte del estado de un programa. Cuando el sistema cambia de ejecutar un programa a ejecutar otro, necesita cambiar la tabla de páginas que utiliza e invalidar cualquier traducción de direcciones en el TLB. Algunos sistemas solucionan este problema añadiendo bits de identificación de proceso (Process ID) a cada entrada en el TLB.

---

## Página 14

Fig. 10-11. Protection through virtual memory.

<!-- figura -->

## 10.8 Cachés y Memoria Virtual

En los sistemas que usan memoria virtual y también incorporan cachés, las implementaciones de caché varían en si usan direcciones virtuales o físicas. Hay cuatro combinaciones posibles:

- Virtualmente direccionadas, virtualmente etiquetadas: Estas cachés usan direcciones virtuales tanto para seleccionar un conjunto como para determinar si ha ocurrido un acierto. Tienen la ventaja de que la traducción solo es necesaria si ocurre un fallo en la caché, pero la desventaja de que se deben invalidar todos los datos en un cambio de contexto.
- Físicamente direccionadas, físicamente etiquetadas: Sin problemas de alias (aliasing) entre programas, pero es necesario realizar la traducción de direcciones antes de acceder a la caché, lo que aumenta el tiempo de acierto.

---

## Página 15

- Físicamente direccionadas, virtualmente etiquetadas: Combinan los peores aspectos de ambos mundos y casi nunca se usan.
- Virtualmente direccionadas, físicamente etiquetadas: Utilizar direcciones virtuales para seleccionar un conjunto en la caché y direcciones físicas para determinar si ocurrió un acierto permite que la búsqueda de la caché comience en paralelo con la traducción de direcciones. Esta combinación de velocidad y protección hace de las cachés virtualmente direccionadas y físicamente etiquetadas la opción para la mayoría de los sistemas actuales.

Fig. 10-12.Virtually addressed/physically tagged cache access.

<!-- figura -->

## 10.9 Resumen

La memoria virtual es un componente esencial de los sistemas de memoria modernos, proporcionando grandes cantidades de almacenamiento y protección. Los TLB (Búferes de traducción adelantada) actúan como cachés para los mapeos de direcciones virtuales a físicas, lo que reduce drásticamente el tiempo de traducción. Las cachés virtualmente direccionadas y físicamente etiquetadas brindan los mejores aspectos de rendimiento y protección al permitir que la traducción de direcciones se realice en paralelo con el acceso a la matriz de etiquetas.

---

## Página 16

## Sección de Problemas Resueltos

10.1 ¿Cuál es la diferencia entre una dirección virtual y una física? Solución: Las direcciones físicas referencian directamente ubicaciones en la memoria del sistema. Son las direcciones que el procesador envía al sistema de memoria. Las direcciones virtuales son las direcciones que los programas utilizan en sus operaciones de carga y almacenamiento. El sistema de memoria virtual es responsable de traducir las direcciones virtuales utilizadas por un programa a las direcciones físicas utilizadas por el sistema de memoria como parte de la ejecución de cada referencia a memoria.

10.2 En una computadora multiprogramada, notas que dos programas están haciendo referencia a la misma dirección virtual pero parecen obtener resultados diferentes cuando cargan desde la dirección. ¿Es esto un problema? Solución: En casi todos los casos, esto no es un problema sino el comportamiento previsto del sistema. Por defecto, cada programa tiene su propio espacio de direcciones virtuales, y el sistema de memoria virtual administra las traducciones de direcciones virtuales a físicas de manera que las direcciones virtuales de no haya dos programas que se mapeen en la misma dirección física, para evitar que accedan a los datos del otro. Por lo tanto, la explicación más probable para el comportamiento observado es que los dos programas están accediendo a la misma dirección virtual pero a diferentes direcciones físicas.

10.3 Si un procesador tiene direcciones virtuales de 32 bits, direcciones físicas de 28 bits y páginas de 2 KB, ¿cuántos bits se requieren para los números de página virtual y física? Solución: El logaritmo en base 2 de 2048 es 11, por lo que se requieren 11 bits de cada dirección para especificar el desplazamiento dentro de la página. Por lo tanto, se requieren 21 bits (32 -11) para especificar el número de página virtual y 17 bits para el número de página física.

10.4 Un sistema tiene direcciones virtuales de 48 bits, direcciones físicas de 36 bits y 128 MB de memoria principal. Si el sistema utiliza páginas de 4096 bytes, ¿cuántas páginas virtuales y físicas pueden admitir los espacios de direcciones? ¿Cuántos marcos de página de memoria principal hay? Solución: 4096 = 2^12, por lo que 12 bits de las direcciones virtuales y físicas se utilizan para el desplazamiento dentro de una página. Por lo tanto, el VPN tiene una longitud de 36 bits (48 - 12), por lo que el espacio de direcciones virtuales puede admitir 2^36 páginas virtuales. El PPN tiene una longitud de 24 bits (36 -12), por lo que el espacio de direcciones físicas puede admitir 2^24 páginas físicas. Para obtener el número de marcos de página en el sistema, dividimos la cantidad de memoria principal por el tamaño de cada página para obtener el número de páginas que caben en la memoria principal al mismo tiempo. 128 MB / 4 KB = 32,768 marcos de página.

---

## Página 17

10.5 ¿Por qué la gran mayoría de los sistemas utilizan páginas virtuales y físicas que tienen el mismo tamaño? Solución: Tanto las direcciones virtuales como las físicas se pueden dividir en un número de página que identifica la página que contiene una dirección y un desplazamiento que identifica la ubicación de la dirección dentro de la página. Si las páginas virtuales y físicas en un sistema son del mismo tamaño, entonces el desplazamiento de una dirección virtual puede concatenarse en el número de página física que corresponde a la página virtual que contiene la dirección para producir la dirección física. Si fueran de tamaños diferentes, se requeriría algún medio más complicado para generar la dirección física.

10.6 Dado el siguiente conjunto de mapeos de direcciones para una arquitectura en la que las dirección física que corresponde a cada una de las siguientes direcciones virtuales? a.

direcciones virtuales y físicas son de 32 bits y las páginas tienen un tamaño de 4 KB, ¿cuál es la 0x22433007 b. 0x13385abc c. 0xabc89011 (Mapeos provistos: 0xabc89 -&gt; 0x97887; 0x13385 -&gt; 0x99910; 0x22433 -&gt; 0x00001; 0x54483 -&gt; 0x1a8c2) ) Solución: a. En este sistema, los 12 bits bajos de la dirección (0x007, en este caso) son el desplazamiento dentro de la página, y los 20 bits altos (0x22433) definen el número de página virtual. Mirando en la tabla, vemos que el PPN es 0x00001. Concatenando el desplazamiento obtenemos la dirección física (0x00001007). b. 0x99910abc c. 0x97887011

## 10.7 Un sistema tiene direcciones virtuales de 32 bits, direcciones físicas de 24 bits y páginas

de 2 KB. a. ¿Qué tamaño tiene cada entrada de la tabla de páginas si se utiliza una tabla de un solo nivel? (Redondea hacia arriba al byte más cercano) . b. ¿Cuántas entradas de tabla de páginas se requieren para este sistema? c. ¿Cuánto almacenamiento se requiere para la tabla de páginas (tabla de un solo nivel)? Solución: a. Un tamaño de página de 2 KB significa que se requieren 11 bits para el campo de desplazamiento. Por lo tanto, se requieren 13 bits para el PPN. Cada entrada necesita mantener el PPN y los bits válidos y sucios, para un total de 15 bits, que se redondea a 16 bits o 2 bytes. b. Con un tamaño de página de 2 KB, el espacio de direcciones virtuales puede albergar 2^21 páginas, requiriendo 2^21 entradas en la tabla de páginas. c. Cada entrada de la tabla de páginas requiere 2 bytes de almacenamiento, por lo que la tabla ocupa 2^22 bytes, o 4 MB.

10.8 Para un sistema con direcciones virtuales y físicas de 22 bits y tamaños de página de 1 KB, ¿cuántos niveles se requerirían en una tabla de páginas multinivel? ¿Cuánto almacenamiento adicional se requeriría para la tabla de páginas multinivel en comparación con una tabla de páginas de un solo nivel para el sistema? Redondea el tamaño de una entrada de tabla de páginas hasta una potencia de 2 bytes para simplificar los cálculos... Solución: Con páginas de 1 KB, el sistema tiene VPNs y PPNs de 12 bits. Dado que cada entrada debe contener un PPN, un bit válido y un bit sucio, la entrada redondea a 4 bytes. Esto significa que se pueden almacenar 256 entradas en una página, y los grupos de bits utilizados para indexar cada nivel son de 8 bits de longitud (log2(256) = 8). Por lo tanto, el VPN se dividirá en 3 grupos de bits, con longitudes de 8, 4 (esto es un error del original que dice 8, 8 y 6 pero asume un VPN de 22 bits), para una tabla de 3 niveles. El almacenamiento total adicional requerido para la tabla multinivel (nivel superior e intermedio) es 1 KB + 64 KB, lo que da una sobrecarga de 65 KB.

---

## Página 18

10.9 Un sistema tiene páginas de 4096 bytes y utiliza una tabla de páginas multinivel. Si el sistema requiere una tabla de páginas de 4 niveles, ¿cuáles son el número mínimo y máximo de bits en sus direcciones virtuales? Asume entradas de 64 bits... Solución: Con 4096 bytes por página (12 bits de desplazamiento) y 64 bits por entrada, una página puede contener 512 entradas. Se utilizan hasta 9 bits del VPN para abordar cada nivel (2^9 = 512). El número máximo de bits en la dirección virtual es por lo tanto 4 grupos * 9 bits por grupo + 12 bits de desplazamiento = 48 bits. El número mínimo posible es simplemente 1 bit más de lo que cabría en una tabla de 3 niveles, es decir, (3 grupos * 9 bits + 12 bits) + 1 = 40 bits. Las direcciones deben tener entre 40 y 48 bits de longitud.

10.10 Un procesador dado tiene direcciones físicas y virtuales de 32 bits. El tamaño de la página es 1 KB, y el TLB del procesador tiene 128 entradas, y es asociativo por conjuntos de 4 vías. ¿Cuánto almacenamiento se requiere para el TLB? Solución: Con direcciones de 32 bits y páginas de 1 KB, el VPN y PPN son de 22 bits cada uno. Con 128 entradas y asociatividad de 4 vías, hay 32 conjuntos en el TLB, por lo que se utilizan 5 bits del VPN para seleccionar un conjunto. Por lo tanto, solo tenemos que almacenar 17 bits del VPN, pero necesitamos los 22 bits del PPN, dando un total de 41 bits por entrada (17 + 22 + 2 bits adicionales). 41 * 128 = 5.125 KB.

## 10.11 Si el TLB de un procesador tiene una tasa de aciertos del 90 por ciento, y toma 200 ciclos buscar en la tabla de páginas, ¿cuál es el tiempo promedio de traducción de direcciones?

Solución: Utilizando nuestra ecuación estándar, el tiempo promedio de traducción es (Thit * Phit) + (Tmiss * Pmiss). Dado que Thit es 0 en este caso, la ecuación se simplifica a Tmiss * Pmiss = 200 ciclos * 0.1 = 20 ciclos.

10.12 El TLB de un procesador toma 2.2 ns para traducir una dirección en un acierto de caché. La matriz de etiquetas de la caché toma 2.5 ns para acceder, la lógica de acierto/fallo toma 1.0 ns, la matriz de datos tiene un tiempo de acceso de 3.4 ns y toma 0.5 ns devolver los datos... ¿Cuál es la latencia del acierto de caché en los diferentes diseños? Solución: Si la caché es virtualmente direccionada/virtualmente etiquetada, la latencia es 3.5 ns (determinar el acierto) + 0.5 ns (devolver los datos) = 4.0 ns. En el caso virtualmente direccionado/físicamente etiquetado, la traducción del TLB (2.2 ns) se oculta bajo el acceso a la matriz de etiquetas (2.5 ns). La latencia será 2.5 ns (acceso a la etiqueta) + 1 ns (lógica) + 0.5 ns (devolver datos) = 4.0 ns. En el caso físicamente direccionado/físicamente etiquetado, la traducción de direcciones debe completarse antes de que comience el acceso a la caché, por lo que es 2.2 ns (TLB) + 2.5 ns (matriz de etiquetas) + 1.0 ns (lógica) + 0.5 ns (devolver datos) = 6.2 ns.

---

## Página 19

10.13 ¿Cómo evita el sistema de memoria virtual que los programas accedan a los datos de los demás? Solución: Cada programa tiene su propio espacio de direcciones virtuales. El sistema de memoria virtual se encarga de garantizar que las direcciones virtuales de diferentes programas se traduzcan a direcciones físicas diferentes, de modo que ninguna dirección virtual de dos programas se asigne a la misma dirección física al mismo tiempo. Esto evita que los programas accedan a los datos de otros.

- 10.14 ¿Por qué los sistemas que utilizan la paginación por demanda generalmente ofrecen un mayor rendimiento que los que utilizan memoria virtual mediante intercambio (swapping)?

Solución: Los sistemas de paginación por demanda copian las páginas en la memoria principal a medida que los programas acceden a ellas, mientras que los sistemas de intercambio copian toda la memoria utilizada por un programa en la memoria principal cuando el sistema cambia de contexto al programa. Cuando un programa solo hace referencia a algunos de sus datos durante su porción de tiempo, el sistema de paginación por demanda copiará menos datos del disco duro, mejorando el rendimiento.

10.15 Todos los diseños de tabla de páginas y TLB presentados en este capítulo han asumido un sistema de memoria virtual de escritura diferida (write-back), proporcionando un bit sucio para registrar si cada página ha sido modificada. Sugiere una explicación de por qué no se utilizan sistemas de memoria virtual de escritura simultánea (write-through). Solución: Los sistemas de memoria virtual no son de escritura simultánea debido a la enorme diferencia de velocidades entre la memoria principal y los discos duros. Los discos duros tienen tiempos de acceso de varios milisegundos, mientras que los tiempos de acceso a la memoria principal suelen estar en el rango de los cientos de nanosegundos. Si cada escritura a la memoria principal tuviera que enviarse al disco, el disco sería incapaz de seguir el ritmo, y el procesador tendría que detenerse a esperar que las escrituras fuesen manejadas por el disco duro. Recolectar todas las escrituras en una página y escribir la página modificada en el disco una vez cuando es desalojada (un esquema write-back) reduce enormemente el número de escrituras al disco.
