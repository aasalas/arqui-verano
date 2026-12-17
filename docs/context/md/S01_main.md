<!-- Fuente: docs/context/presentaciones/Semana_1/main.pdf | Docling, ocr=True -->
# main

## Página 1

## Arquitectura de computadoras: Notas de clase

Pof: Ronny García Ramírez

February 17, 2026

## 1 Introducción a las computadoras Modernas

## 1.1 Algo de historia

"La ciencia de la computación no trata sobre las computadoras más de lo que la astronomía trata sobre los telescopios" Edsger Wybe Dijkstra

Figura 1: Máquina de Babbage, tomada de wikipedia

<!-- figura -->

El uso de máquinas para hacer cálculos y resolver algoritmos no se subscribe solamente al uso de la tecnología electrónica moderna sino que existen registros de "computadoras" mecánicas que utilizaban mecanismos no electrónicos para resolver problemas complejos, por ejemplo al rededor de 1820 Charles Babbage propone su "motor de diferencia" o "máquina diferencial". Un motor de diferencias es una calculadora mecánica diseñada para tabular funciones polinomiales. El nombre se deriva del método de las diferencias divididas, una forma de interpolar o tabular funciones mediante el uso de un pequeño conjunto de coeficientes polinomiales. La mayoría de las funciones matemáticas comúnmente utilizadas por ingenieros, científicos y navegantes, incluidas las funciones logarítmicas y trigonométricas, se pueden aproximar por polinomios, por lo que un motor de diferencia puede calcular muchas tablas útiles de números. La dificultad histórica de producir tablas sin errores por equipos de matemáticos y "computadoras" humanas estimuló el deseo de Charles Babbage de crear un mecanismo para automatizar el proceso. En 1889 el Ingeniero de minas, Herman Hollerith, desarrolló un mecanismo que usaba conexiones eléctricas para incrementar un contador, registrando información. Una idea clave era que un dato se podía registrar por la presencia o ausencia de un agujero en una ubicación específica en una tarjeta. Por ejemplo, si la ubicación específica de un hoyo indica el estado civil, entonces un hoyo allí puede indicar que está casado, mientras que no tener un hoyo indica ser soltero. Hollerith determinó que los datos en ubicaciones especificadas en una tarjeta, las filas y columnas ahora familiares, podrían ser contados u ordenados electromecánicamente. Una descripción de este sistema, un sistema eléctrico de tabulación, fue presentado por Hollerith a la Universidad de Columbia como su tesis doctoral. Hollerith inventó el primer mecanismo automático de alimentación de tarjetas y el primer golpe de tecla. El Tabulador estaba cableado para operar en las tarjetas usadas en el censo nacional EEUU de 1890. Un panel de control en su Tabulador simplificó el cableado para diferentes trabajos. El panel de control extraíble de la década de 1920 admitía el precableado y el cambio de trabajo casi instantáneo. Estas invenciones se encontraban entre los fundamentos de la industria de procesamiento de datos y las tarjetas perforadas de Hollerith (más tarde utilizadas para la entrada / salida de computadoras) continuaron en uso durante casi un siglo. En 1911 cuatro corporaciones, incluida la firma de Hollerith, se fusionaron para formar una quinta compañía, ComputingTabulating-Recording Company (CTR). CTR pasó a llamarse International Business Machines Corporation (IBM) en 1924.

---

## Página 2

Otro ejemplo famoso de computadoras mecánicas fue la usada durante la segunda guerra mundial por los aliados para desencriptar los códigos nazis generados con la máquina "enigma"; esta máquina fue inicialmente desarrol- lada por el Polaco Marian Rejewski y posteriormente modificada por Alan Turing y Gordon Welchman en 1939.

---

## Página 3

## 1.2 La máquina de turing

Una máquina de Turing es un modelo matemático de computación que define una máquina abstracta la cual manipula símbolos en una tira de cinta de acuerdo con una tabla de reglas. A pesar de la simplicidad del modelo, dado cualquier algoritmo de computadora, se puede construir una máquina de Turing capaz de simular la lógica de ese algoritmo. La máquina de Turing fue propuesta en 1936 por Alan Turing, quien la llamó máquina-a (máquina automática). Al proporcionar una descripción matemática de un dispositivo muy simple capaz de cálculos arbitrarios, pudo probar las propiedades del cálculo en general y en particular, la incomputabilidad del Entscheidungsproblem ("problema de decisión"). De esta manera las máquinas de Turing han sido utilizadas para demostrar limitaciones fundamentales sobre el poder del cálculo mecánico.

La máquina funciona en una cinta de memoria infinita dividida en celdas discretas. La máquina coloca su cabeza sobre una celda y "lee" el símbolo en esa posición. Luego, según el símbolo y su lugar actual en una tabla finita de instrucciones especificadas por el usuario, la máquina escribe un símbolo (por ejemplo, un dígito o una letra de un alfabeto finito) en la celda (algunos modelos permiten borrar símbolos o no escribirlos). Luego, mueve la cinta una celda hacia la izquierda o derecha (algunos modelos no permiten movimiento, algunos modelos mueven la cabeza), luego (según lo determinado por el símbolo observado y el lugar de la máquina en la tabla) procede a una instrucción posterior o detiene el cálculo.

Entre los componentes básicos para la definición de una máquina de turing se pueden citar:

```
Q = {A, B, C, H} Conjunto de estados. Γ = {0 , 1, K} Alfabeto b = K Símbolo de entrada en blanco Σ = {1 , 0} Símbolos de entrada q0 = A Estado inicial S = H Estado de Parada δ = Función de transición(mostrada en la tabla 1.2)
```

Si bien las máquinas de Turing pueden expresar cálculos arbitrarios, su diseño minimalista las hace inadecuadas para el el diseño de computadoras en la práctica. Las computadoras del mundo real se basan en diseños que solo por nombrar una diferencia con respecto de las máquinas de Turing, usan memoria de acceso aleatorio.

---

## Página 4

Table 1: Ejemplo de una la tabla de transición para una máquina de Turing la cual que toma un número, lo multiplica por ocho y le suma uno

| Estado Actual   | Símbolo Leído   |   Escribe | Se Mueve   | Estado Siguiente   |
|-----------------|-------------------|-----------|------------|--------------------|
| A               | 0                 |         0 | Derecha    | A                  |
| A               | 1                 |         1 | Derecha    | A                  |
| A               | K                 |         0 | Derecha    | B                  |
| B               | 0                 |         0 | Derecha    | C                  |
| B               | 1                 |         0 | Derecha    | C                  |
| B               | K                 |         0 | Derecha    | C                  |
| C               | 0                 |         1 | Derecha    | H                  |
| C               | 1                 |         1 | Derecha    | H                  |
| C               | K                 |         1 | Derecha    | H                  |

La completitud de Turing es la capacidad de un sistema de instrucciones para simular una máquina de Turing. Un lenguaje de programación que es completo según esta definición es teóricamente capaz de expresar todas las tareas que pueden realizar las computadoras; casi todos los lenguajes de programación son completos si se ignoran las limitaciones de la memoria finita.

Entre los logros destacados de Turing y sus modelos de computación se puede destacar que en 1936 Turing demuestra que no existe ningún algoritmo general capaz de decidir si una formula es un teorema a partir de una serie de axiomas. Esta conclusión la hace usando máquinas de Turing.

## 1.3 Tour por computadora moderna

Una vieja historia en la india cuenta que un grupo de hombres ciegos oyó que un animal extraño, llamado elefante, había sido llevado a la ciudad, pero ninguno de ellos era consciente de su forma. Por curiosidad, dijeron: "Debemos inspeccionar y conocer por medio del tacto". Entonces, lo buscaron, y cuando lo encontraron lo buscaban a tientas. En el caso de la primera per- sona, cuya mano se posó en la trompa, dijo "Este ser es como una serpiente gruesa". Para otro cuya mano llegó a su oído, parecía una especie de abanico. En cuanto a otra persona, cuya mano estaba sobre su pierna, dijo, el elefante es un pilar como el tronco de un árbol. El ciego que puso su mano sobre su costado dijo: "el elefante es una pared". Otro que sintió su cola, lo describió como una cuerda. El último sintió su colmillo, afirmando que el elefante es duro y como una lanza.

---

## Página 5

¿Cuál de los hombres tenía razón? ciertamente todos tenían una parte de la verdad, sin embargo ninguno la idea correcta. En un mundo en el que el uso de computadoras se ha vuelto ubicuo, el concepto de arquitectura de computadores se ha vuelto en muchos casos como la descripción del elefante por parte de los hombres ciegos, algunos han programado en algún momento, o han montado su propio sistema de computación con partes comerciales, otros han instalado sistemas operativos, y en general todos han usado aplicaciones computacionales de diversos tipos y en general todos tienen una idea de lo que es la arquitectura de computadoras. La intensión de este primer capítulo es dar una introducción general del entorno en el cual se desarrollaran los conceptos de arquitectura de computadoras, con el objetivo de que facilitar su posterior absorción desde la perspectiva del usuario final, y pasar gradualmente a la perspectiva del diseñador de la micro-arquitectura y del arquitecto de computadoras.

## 1.4 ¿Qué pasa cuando se enciende una computadora?

En el momento que se enciende una computadora, el procesador saltará a una dirección por defecto en la que se encuentra la primera instrucción que debe ejecutar, esta instrucción normalmente lo llevará a la ejecución del primer programa que toda computadora debe ejecutar, este programa es llamado el "BIOS" (Basic Input Output System). El BIOS inicializa y prueba los componentes básicos de hardware del sistema y carga un gestor de arranque, o un sistema operativo, desde un dispositivo de memoria masiva. Los sistemas operativos más recientes no usan el BIOS después de la carga, sino que acceden directamente a los componentes de hardware usando sus propias bibliotecas de controladores o "drivers".

La mayoría de las implementaciones de BIOS están diseñadas específicamente para funcionar con una "tarjeta madre" particular, mediante la interacción con varios dispositivos que componen el sistema complementario. El BIOS tradicional en sistemas más recientes se ha sustituido por la Interfaz de firmware extensible unificada (UEFI), que provee algunas ventajas técnicas como ampliación de la capacidad de manejo de memoria, entre otras. Sin embargo tanto el UEFI como el BIOS siguen cumpliendo con la misma función de carga del sistema operativo e inicialización básica de los componentes del sistema.

---

## Página 6

## 1.5 El sistema Operativo u Operador

Una vez que el BIOS o el UEFI inicializa los periféricos y los registros básicos del sistema, este carga al sistema operativo u operador. Para entender en contexto al sistema operativo es necesario pequeño viaje en el tiempo. Las primeras computadoras carecían de cualquier forma de sistema operativo. Cada usuario tenía el uso exclusivo de la máquina durante un período de tiempo programado; el programa y los datos se cargaban en el sistema usando tarjetas de papel perforadas, cinta magnética o de papel. Un "operador " preparaba el programa que se cargaría en la máquina y la configuraría para funcionar hasta que el programa se completara o se bloqueara. Se desarrollaron lenguajes simbólicos, ensambladores y compiladores para que los programadores tradujeran el código de programa simbólico en un código de máquina que previamente habría sido codificado a mano. Las máquinas se fueron haciendo más y más rápidas, y versiónes posteriores incluían bibliotecas de código de soporte en tarjetas perforadas o cintas magnéticas, que se vincularían al programa del usuario para ayudar en operaciones tales como entrada/salida; y eventualmente se cambiaría al "operador" por una pieza de software que se encargara de administrar los recursos del sistema. A esta pieza de software se le llamo sistema operador o como se tradujo (mal) al español: sistema operativo.

El sistema operativo funciona como una capa de software que abstrae una serie de funciones tales como manejo de periféricos, memoria y la ejecución de tareas. Entre las tareas del sistema operativo se pueden mencionar:

Administración de recursos: El OS debe administrar los recursos del sistema como manejo de hilos de ejecución, tiempo de ejecución, acceso a memoria, (entre otros), entre todos los usuarios (programas) que utilizan el sistema.

Creación de programas: EL OS provee una variedad de utilidades como editores y "debuggers" para asistir el proceso de creación de programas.

Ejecución de programas: Para ejecutar un programa es necesario inicializar componentes de entrada y salida, cargar las instrucciones en la memoria principal del sistema, entre otros. El OS maneja estos pasos por el usuario.

---

## Página 7

Acceso a componentes de entrada/salida: Cada componente tiene su propio protocolo de comunicación, conjunto de registros de configuración y lenguaje particular. El OS se encarga de manejar todo esto para que el programador solamente piense en términos de simple lectura y escritura.

Acceso controlado a archivos: Aparte de controlar el acceso a las diferentes formas de memoria que puedan existir en el sistema, (discos duros, cintas magnéticas, etc) el OS provee la capacidad de proteger los archivos de programas que puedan dañarlos, o de usuarios que no deban accederlos.

Detección y manejo de errores: Un sinnúmero de errores pueden ocurrir durante la operación de un sistema de computo, por ejemplo: errores de acceso a memoria, fallas de funcionamiento de dispositivos, desbordamiento en operaciones aritméticas entre muchos otros. El OS debe ser capaz de detectar, reportar y en muchos casos corregir dichos errores en una manera que proteja al sistema y al usuario.

Medición de rendimiento: Normalmente los sistemas operativos cuentan con un conjunto de capacidades para medir parámetros como la velocidad de respuesta un programa o un periférico. Este tipo de información es valiosa para anticipar mejoras futuras o para sintonizar el sistema.

## 1.5.1 Interfaces estándar de sistemas operativos

Dos interfaces claves en los OS son la interfaz binaria de aplicación (ABI) y la interfaz de programación de aplicaciones (API). La ABI es una interfaz entre dos módulos de programa; por ejemplo un OS, y un programa que está siendo ejecutado por un usuario. Un ABI define cómo se accede a las estructuras de datos o rutinas computacionales en el código máquina,en cambio, una API define este acceso en el código fuente, que es un formato de relativamente alto nivel, relativamente independiente del hardware, a menudo de lectura humana. Un aspecto común de un ABI es la convención de llamadas , que determina cómo se proporcionan los datos como entrada o lectura como salida de las rutinas computacionales; ejemplos son las convenciones de llamadas x86. Una especificación API puede tomar muchas formas, pero a menudo incluye especificaciones para rutinas , estructuras de datos , clases de objetos , variables o llamadas remotas. POSIX y la API de Microsoft Windows son ejemplos de APIs.

---

## Página 8

## 1.6 Ejecución de un programa de computadora

Desde el punto de vista de la ejecución de un programa de computadora existen básicamente dos familias de lenguajes de programación (desde el punto de vista del paradigma de programación existen más), los lenguajes compilados, y los lenguajes interpretados.

## 1.6.1 Ejecución de un programa compilado

Un lenguaje compilado es uno en el que es necesario pasar por un proceso de traducción del código desde el lenguaje nativo al lenguaje de máquina. Este proceso de traducción se llama compilación, y entre los lenguajes que lo utilizan podemos citar "C", "C++", "Fortran", etc. Compilar un programa es un proceso de varias etapas. A nivel general, el proceso se puede dividir en cuatro etapas separadas: pre-procesamiento , compilación , ensamblaje y enlace. Los compiladores de C tradicionales orquestan este proceso invocando a otros programas para manejar cada etapa.

Pre-procesamiento: La primera etapa de compilación se llama preprocesamiento. En esta etapa, las líneas que comienzan con un carácter especial (En C y C++ es "#") son interpretadas por el preprocesador como comandos de preprocesador . Estos comandos forman un lenguaje de macro simple con su propia sintaxis y semántica. Este lenguaje se usa para reducir la repetición en el código fuente al proporcionar funcionalidad a los archivos en línea, definir macros y omitir el código de forma condicional. Antes de interpretar comandos, el preprocesador realiza un procesamiento inicial. Esto incluye por ejemplo en "C" unir líneas continuas (líneas que terminan con a ) y eliminar comentarios.

Compilación: En esta etapa, el código preprocesado se traduce en instrucciones de ensamblaje (o de lenguaje ensamblador, que es el lenguaje nativo de la máquina) específicas para la arquitectura del procesador de destino. Estos forman un lenguaje intermedio legible por humanos. La existencia de este paso permite por ejemplo que el código C contenga instrucciones de ensamblaje en línea y que se utilicen diferentes ensambladores correspondientes a diferentes arquitecturas de computadoras, haciendo el código original más o menos independiente de la arquitectura de la máquina en la que se está corriendo. Algunos compiladores también admiten el uso de un ensamblador integrado, en el que la etapa de compilación genera código de máquina directamente, evitando la sobrecarga de generar las instrucciones de ensamblaje intermedio e invocar al ensamblador.

---

## Página 9

Montaje: Durante la etapa de ensamblaje, se utiliza un ensamblador para traducir las instrucciones de ensamblaje al código de máquina o código de objeto. El resultado consiste en instrucciones reales que debe ejecutar el procesador de destino. El contenido de este archivo está en formato binario.

Enlace: El código objeto generado en la etapa de ensamblaje se compone de instrucciones de la máquina que el procesador entiende pero algunas piezas del programa están fuera del mismo (por ejemplo la llamada a funciones en otras bibliotecas). Para producir un programa ejecutable, las piezas existentes tienen que reorganizarse y las que faltan se completan. Este proceso se llama vincular (o "Linking"). El vinculador o "Linker" organizará las piezas de código de objeto para que las funciones en algunas bibliotecas puedan llamar funciones con éxito en otras bibliotecas. El resultado de esta etapa es el programa ejecutable final. En esta etapa podemos distinguir entre dos tipos de bibliotecas, las estáticas y las dinámicas. La principal diferencia entre las bibliotecas estáticas y las dinámicas es que las estáticas serán incluidas dentro del código del ejecutable que las llama, mientras que las dinámicas están cargadas en la memoria principal y serán compartidas entre todos los códigos que las utilicen. No es el objetivo de este texto entrar en detalle en el manejo de las librerías dinámicas y estáticas, sin embargo es una herramienta básica de un buen programador, por lo que se espera que el estudiante motivado investigue un poco al respecto. Una vez que el código se encuentra listo para ser ejecutado el sistema operativo (en el caso de que exista) cargará la dirección en la que este código se encuentra guardado en el contador de programa para que sea ejecutado directamente por la unidad central de procesamiento del sistema.

## 1.6.2 Ejecución de un programa Interpretado

Un lenguaje interpretado es un tipo de lenguaje de programación para el cual la mayoría de sus implementaciones ejecutan instrucciones sin compilar previamente usando una pieza de software llamado "interprete". El intérprete ejecuta el programa directamente, traduciendo cada enunciado en una secuencia de una o más sub-rutinas ya compiladas en código máquina. En general esto evita lidiar con las diferencias que puedan existir entre sistemas operativos y diferentes arquitecturas de computadoras porque el "interprete" debe asegurar que el programa escrito en el lenguaje interpretado se pueda ejecutar adecuadamente en el ambiente en el que este se encuentra instalado.

---

## Página 10

Por supuesto el interprete es en sí mismo un programa compilado. Ejemplos de lenguajes interpretados son: Python, Ruby, Perl, Java, entre otros.

## 1.6.3 Arquitectura vs organización/micro-arquitectura de computadoras

Es importante hacer distinción entre la Arquitectura y la micro-arquitectura u organización de una computadora. Cuando se habla de la arquitectura de una computadora normalmente se está haciendo referencia a las características visibles de la misma en función del programador, o puesto de otra manera, los atributos que tienen un impacto directo en la manera en que se ejecutan los programas. La arquitectura del set de instrucciones ("instruction set architecture ISA") es el que define los formatos, códigos de instrucción, registros, los efectos de las instrucciones en los registros y la memoria, y los algoritmos para controlar la ejecución de las mismas. En muchos casos se usa el ISA para referirse a la arquitectura del computador. La micro-arquitectura o la organización de la computadora tiene que ver con las características de hardware que si bien es cierto serán centrales en el rendimiento del mismo, no son visibles desde el punto de vista del programador; por ejemplo: los protocolos de comunicación internos entre los periféricos, las arquitecturas de los circuitos aritméticos en la ALU (siempre y cuando realicen la misma función).

Entre los ejemplos de arquitectura de computadoras podemos citar X86(Intel y AMD), RISCV, OpenRISC, ARM, MIPS, entre otras. Mientras que por ejemplo entre las micro-arquitecturas se puede mencionar la diferencia entre las generaciones sucesivas de procesadores con arquitectura X86, en los que de manera general (con pequeñas adiciones progresivas de instrucciones y funcionalidades) se mantiene la misma arquitectura, entendiendo que el set de instrucciones y las reglas de programación se mantienen prácticamente invariantes, sin embargo, el rendimiento mejora en generaciones posteriores. También se podría comparar generaciones contemporáneas de procesadores x86 de las empresas INTEL y AMD, los cuales si bien es cierto ejecutan el mismo conjunto de instrucciones, pueden tener características muy diferentes de consumo de potencia, rendimiento, área, manejo de temperatura, frecuencia de reloj, entre muchos otros parámetros.

---

## Página 11

## 2 Arquitectura del set de instrucciones (ISA)

## 2.1 Risc vs CISC

Antes de la década de 1980, había un gran enfoque en la reducción de la "brecha semántica" entre los lenguajes utilizados para programar computadoras y los lenguajes de máquina. Se creía que hacer lenguajes de máquina más cercanos a los de programación de alto nivel producirían un mejor rendimiento al reducir el número de instrucciones requerido para implementar un programa y facilitaría la compilación de los lenguajes de alto nivel a lenguaje de máquina. El resultado final de esto fue el diseño de conjuntos de instrucciones que contenían instrucciones muy complejas. A medida que la tecnología de los compiladores mejoró, los investigadores comenzaron a considerar si sistemas con instrucciones complejas, conocidas como "complex instruction set computers" (CISC), realmente mejoraron el rendimiento comparado con los sistemas basados en conjuntos de instrucciones más simples. Esta segunda clase de sistema se conocía como "Reduced instruction set computers" (RISC). El argumento principal a favor de las computadoras CISC es que las computadoras CISC generalmente requieren menos instrucciones que las computadoras RISC para realizar un algoritmo determinado, por lo que una computadora CISC tendrá un rendimiento más alto que una arquitectura RISC que ejecute instrucciones al mismo ritmo. Además, programas escritos para las arquitecturas CISC tienden a ocupar menos espacio en la memoria que el mismo programa escritos para una arquitectura RISC. El principal argumento a favor de las arquitecturas RISC es que sus conjuntos de instrucciones más simples a menudo les permiten ser implementados a velocidades de reloj más altas que las arquitecturas CISC, lo que les permite ejecutar más instrucciones en la misma cantidad de tiempo. Si el reloj más veloz de un procesador RISC le permite ejecutar sus programas en menos tiempo que el tiempo que requiere la arquitectura CISC (normalmente con menos instrucciones), el procesador RISC tendrá un mejor rendimiento. Hubo una gran controversia en la comunidad de la arquitectura de computadores durante la década de 1980 y principios de la década de 1990 sobre cuál de los dos enfoques era mejor, y dependiendo de cómo se mire, se puede decir que los dos enfoques tienen sus puntos a favor. La gran mayoría de las ISA introducidas desde la década de 1980 han sido arquitecturas RISC, argumentando que RISC es superior. Por otro lado, la arquitectura INTEL x86 (IA-32), que utiliza un conjunto de instrucciones CISC, es la arquitectura dominante en términos de número de procesadores vendidos. En los últimos 20 años, ha habido una buena cantidad de convergencia entre Arquitecturas RISC y CISC en términos de rendimiento, por lo que es algo difícil determinar si una arquitectura es RISC o CISC basándose solo en el rendimiento. Las arquitecturas RISC han incorporado algunas de las instrucciones complejas más útiles de las arquitecturas CISC , confiando en su micro-arquitectura para implementar estas instrucciones con poco impacto en el ciclo de reloj, y las arquitecturas CISC han descartado instrucciones complejas que no se usaron con la suficiente frecuencia para justificar su implementación. Una clara diferencia entre las arquitecturas RISC y CISC es que las arquitecturas RISC son arquitecturas de carga-almacenamiento (load-store), lo que significa que solo las instrucciones de carga y almacenamiento pueden acceder al sistema de memoria. mientras que las arquitecturas CISC pueden contener instrucciones complejas y específicas que como parte de su funcionamiento accedan a la memoria o los dispositivos de entrada/salida. Una arquitectura CISC podría permitir una operación ADD de la forma ADD (r1), (r2), (r3), donde los paréntesis alrededor de un nombre de registro indican que el registro contiene la dirección en la memoria donde se puede encontrar el operando o debe ser colocado el resultado. Usando esta notación, la instrucción ADD (r1), (r2), (r3) ordena al procesador agregar el valor contenido en la ubicación de la memoria cuya dirección se almacena en r2 al valor contenido en la ubicación de la memoria cuya dirección se almacena en r3 , y almacena el resultado en la memoria en la dirección contenida en r1. La diferencia entre las arquitecturas de carga-almacenamiento y las arquitecturas que pueden combinar referencias de memoria con otras operaciones, es un excelente ejemplo de las ventajas y desventajas entre las arquitecturas RISC y CISC. Debido a que las arquitecturas RISC se implementan utilizando el modelo de carga-almacenamiento, un procesador RISC requeriría varias instrucciones para implementar la operación CISC ADD única descrita anteriormente. Sin embargo, el hardware requerido para implementar el procesador CISC sería más complejo, ya que tendría que ser capaz de obtener operandos desde la memoria, por lo que el procesador CISC probablemente tendría un tiempo de ciclo más largo (o requeriría más ciclos para ejecutar cada instrucción) que el procesador RISC.

---

## Página 12

## 2.2 Micro-código

Al momento de llevar este curso todos los estudiantes de electrónica deberían estar familiarizados con las máquinas de estado micro-programadas; que a diferencia de las máquinas de estados en las que diseña la lógica de siguiente estado usando "decodificadores combinacionales" se utiliza una arquitectura programable en la que se pueden codificar instrucciones de salto condicional entre otras. Normalmente la lógica de control en los microprocesadores se diseña utilizando una unidad de control que contiene una máquina de estados micro-programada. La unidad de control recibirá como entrada la salida de la unidad de de-codificación de instrucciones que le indicará la instrucción que se debe ejecutar y a partir de ahí se ejecutará el micro-código relacionado con dicha instrucción. El uso de micro-código en la implementación de lógica de control permite realizar "parches" para corregir errores en la ejecución de instrucciones sin necesidad de cambiar el hardware que las ejecuta.

---

## Página 13

Figura 2: Unidad de procesamiento micro-programada apara arquitectura RISCV

<!-- figura -->

En la figura 2 se observa una arquitectura básica, multi-ciclo, no segmentada, en la que todas las líneas de control en rojo serán manejadas por una máquina de estados micro-programada dentro de la unidad de control. En la figura 3 se ilustra la arquitectura de una máquina micro-programada básica, en caso de tener dudas con respecto a su funcionamiento refierase a [?].

---

## Página 14

Figura 3: Máquina de estados micro-programada tomada de [?]

<!-- figura -->

Es interesante en este punto volver a la discusión sobre la diferencia entre CISC y RISC para resaltar que la diferencia finalmente entre los dos tipos de ISA puede eventualmente resumirse en tener secciones de micro-código más largas para la ejecución que podrían ser eventualmente equivalentes a haber ejecutado múltiples instrucciones más sencillas.

## 2.3 Tipos de Arquitecturas del set de instrucciones (ISA)

Basándonos en las posibilidades de almacenamiento interno de datos de una unidad de procesamiento, es posible diferenciar entre entre: pilas, acumuladores, o registros. Los argumentos de una operación lógica o aritmética pueden ser implícitos o explícitos. Por ejemplo los argumentos en una arquitectura de pila son implícitos, (normalmente los que se encuentran en la cima de la pila) , mientras que en una arquitectura de acumulador, uno de los operandos (el acumulador) es implícito , mientras que el otro es explicito. La arquitectura basada en registros de propósito general utilizará solamente argumentos explícitos ya sean registros o posiciones de memoria.

En la figura 4 se presentan las diferentes alternativas de máquinas basadas en las opciones de almacenamiento interno y un pseudo código de las operaciones que requeriría el realizar la operación C=A+B. Es posible observar que existen dos tipos de arquitecturas para las computadoras que usan registros, una de estas es capaz de acceder a la memoria como parte de cualquier instrucción, llamada arquitectura de registro-memoria, y la otra accede a la memoria solamente por medio de instrucciones de carga y almacenamiento; llamada arquitectura de carga-almacenamiento. Existe además una tercera clase de arquitectura que no se encuentra entre las computadoras comerciales que se encuentran en la actualidad, en la que todos los operandos se encuentran almacenados en la memoria, a esta arquitectura se le llama de memoria-memoria. Como puede ser evidente en este momento, el principal problema con esta arquitectura es que el costo de acceder a la memoria principal en cada operación es muy alto; es por esto que no se cubrirá esta arquitectura con detalle.

---

## Página 15

Figura 4: Diferentes modelos de máquina y las instrucciones que tomaría ejecutar la operación C=A+B

<!-- figura -->

---

## Página 16

## 2.3.1 Arquitectura del set de instrucciones basado en la pila

A pesar de que muchas computadoras antes de los años 1980 utilizaron arquitecturas de pila, a partir de esta década prácticamente todas las computadoras comerciales utilizaron arquitecturas basadas en registros del estilo carga-almacenamiento. En una arquitectura de pila es necesario ordenar la ejecución en una manera particular para poder ejecutar las operaciones. Por ejemplo en la figura 5 se observa el orden en el que se deben de ejecutar las instrucciones en una arquitectura de pila para obtener el resultado de la operación (a+b*c)/(a+d*c-e). Esto se debe a que los operandos quedan escondidos en la pila, y es necesario ejecutarlos en en orden correcto. Además puede ser necesario hace "push" de los operandos en más de una ocasión desde la memoria lo cual incrementa el tráfico desde la memoria al procesador, el consumo de potencia y el retardo de la ejecución.

## 2.3.2 Arquitectura del set de instrucciones basado en Registro

Las arquitecturas basadas en registros tienen la ventaja de ser capaces de almacenar datos internamente en la unidad de procesamiento y poder reutilizarlos sin las restricciones que tienen las arquitecturas basadas en la pila; esto reduce el tráfico de datos desde la memoria, el consumo de potencia, y el retardo de la ejecución. Además de lo anterior imagine que tiene que ejecutar una operación como (A*B)-(B*C)-(A*D). En una arquitectura basada en registros es posible realizar las multiplicaciones en cualquier orden, lo cual puede ser más eficiente debido a la posición de los operandos o características del "pipeline".

---

## Página 17

Figura 5: Ejecución parcial la operación (a+b*c)/(a+d*c-e)

<!-- figura -->

---

## Página 18

## 3 Introducción a los ensambladores

En la primera clase introdujo el concepto del lenguaje ensamblador como una serie de nemónicos que facilitan la traducción del código, desde el punto de vista de su funcionalidad, al lenguaje de máquina que es capaz de entender el sistema. Cada lenguaje ensamblador tiene una codificación particular que dependerá de las características propias del ISA, por ejemplo si se tiene longitud fija del set de instrucciones como en el caso de RISCV y MIPS, o si en cambio se tiene una longitud variable del tamaño de la instrucción como en el caso de X86. Por ejemplo en el caso de RISCV para la base 32I se tienen 6 tipos generales de codificaciones representadas en la figura 6 la R (dedicada a instrucciones de registro-registro), la I (dedicada a instrucciones con operandos inmediatos cortos y cargas), la S (dedicada a instrucciones de almacenamiento),la B (dedicada a instrucciones de ramificación condicional), la U (dedicada a instrucciones con inmediatos largos) y finalmente la J (dedicada a saltos incondicionales).

Figura 6: Codificación de las instrucciones RISCV

<!-- figura -->

| 31                                  | 27                                  | 262524                              | 20                                  | 19                                  | 15                                  | 1412                                |                                     | 11 7                                | 6                |        |        |
|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|------------------|--------|--------|
| funct7 rs2                          | funct7 rs2                          | funct7 rs2                          | funct7 rs2                          | funct7 rs2                          | funct7 rs2                          | rs1                                 |                                     | funct3                              | P.I              | opcode | R-type |
| imm[11:0]                           | imm[11:0]                           | imm[11:0]                           | imm[11:0]                           | imm[11:0]                           | imm[11:0]                           |                                     | rs1                                 | funct3                              | rd               | opcode | I-type |
| imm 11:5 rs2                        | imm 11:5 rs2                        | imm 11:5 rs2                        | imm 11:5 rs2                        | imm 11:5 rs2                        | imm 11:5 rs2                        |                                     | rs1                                 | funct3                              | imm 4:0]         | opcode | S-type |
| imm[12&#124;10:5 rs2                | imm[12&#124;10:5 rs2                | imm[12&#124;10:5 rs2                | imm[12&#124;10:5 rs2                | imm[12&#124;10:5 rs2                | imm[12&#124;10:5 rs2                |                                     | rs1                                 | funct3                              | imm[4:1&#124;11] | opcode | B-type |
| imm 31:12                           | imm 31:12                           | imm 31:12                           | imm 31:12                           | imm 31:12                           | imm 31:12                           | imm 31:12                           | imm 31:12                           | imm 31:12                           | P.I              | opcode | U-type |
| imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | imm[20&#124;10:1&#124;11&#124;19:12 | p.1              | opcode | J-type |

De este ejemplo se puede ver que las instrucciones en los lenguajes ensambladores no solamente implican un nemónico en la codificación sino que dependiendo del tipo de instrucción esta puede tener una codificación diferente. No es el objetivo de esta sección ahondar en los detalles de un ensamblador en particular porque cada ensamblador tiene características muy particulares (En uno de los proyectos de clase van a profundizar en el uso de alguno de ellos); sin embargo es posible en todos los casos reconocer instrucciones que se pueden clasificar por su funcionalidad en cuatro tipos generales:

- Procesamiento de datos: Contienen instrucciones utilizadas cálculos. Por ejemplo operaciones aritméticas, lógicas o de conversión de datos (binario a complemento a dos, BCD, etc...).

---

## Página 19

- Almacenamiento de Datos: Almacenamiento en memoria.
- Movimiento de Datos: Instrucciones utilizadas para la comunicación con periféricos.
- Control: Instrucciones que alteran el flujo del programa. Por ejemplo Branches y Jumps.

## 3.1 Modos de direccionamiento

Los modos de direccionamiento en un ensamblador se refieren a las maneras mediante la cual se pueden acceder los operandos en las instrucciones. No todos los ensambladores utilizan todos los modos de direccionamiento posibles, los modos de direccionamiento incluidos en el ISA dependerán de las características y los objetivos del sistema. Entre los modos de direccionamiento más comunes se pueden mencionar:

- Direccionamiento inmediato: Es la forma más sencilla de direccionamiento; en este modo se incluye el operando dentro de la instrucción. Entre las principales ventajas de este modo de direccionamiento se encuentra el hecho de que no es necesario acceder a la memoria lo cuál hace expedita la ejecución de los comandos, sin embargo limita el tamaño de los operandos a lo que se pueda soportar en la codificación de la instrucción.
- Direccionamiento Directo: es en el que se accede a la memoria directamente; es decir que la dirección de la memoria que debe ser accedida viene incluida en la instrucción. La ventaja de este modo de direccionamiento es que es simple, sin embargo el tamaño de la dirección a la que se debe acceder se limitará a lo que permita el tamaño de la instrucción.
- Direccionamiento indirecto: En este modo se accede a una posición de memoria que contiene un puntero a la dirección de memoria que realmente se debe acceder. Este modo de alguna manera arregla el problema de espacio que tiene e modo de direccionamiento directo, ya que se pueden acceder todas las posiciones de memoria desde el puntero, sin embargo es lento.

---

## Página 20

- Direccionamiento por registro: En este modo se utiliza en la instrucción una referencia a un registro interno del sistema que contiene el operando que se desea acceder. Esta es una manera rápida de acceder el operando ya que no se requiere hacer accesos a la memoria, sin embargo se tiene una cantidad limitada de registros.
- Direccionamiento por registro indirecto: En este modo en la instrucción se referencia un registro que contiene un puntero a la dirección de memoria que debe ser accedida. Este modo provee una capacidad de direccionamiento amplia (del tamaño del registro) pero necesita un acceso de memoria adicional.
- Direccionamiento por desplazamiento: Este modo de direccionamiento incluye en la instrucción una referencia a un registro y un operando inmediato. El operando inmediato que se le suma al contenido del registro para obtener la dirección de memoria que debe ser accedida. En algunos casos es necesario desplazar el argumento inmediato en un número de bits antes de sumarlo. Este tipo de direccionamiento es útil en algunas aplicaciones como en el uso de paginación, sin embargo en algunos casos requiere de lógica especial para ser implementado. Los métodos de desplazamiento más comunes son:
- – Direccionamiento por desplazamiento relativo: Consiste en utilizar el contador de programa como base para desplazar la dirección por un valor dado.
- – Direccionamiento por desplazamiento de registro base: Consiste en referenciar un registro que contiene una dirección base, y desplazarla por un valor inmediato (como se explicó al principio).
- – Direccionamiento por desplazamiento por indexación: en este modo, la dirección base está contenida dentro de la instrucción y el desplazamiento está contenido dentro del registro referenciado. Este modo es utilizado para procesos iterativos, como múltiples operaciones en un conjuntos de datos. Existen 3 formas de indexar:
- ∗ Auto-indexado: El incremento/decremento es realizado por le hardware en el mismo ciclo de instrucción.

---

## Página 21

- ∗ Post-indexado: Se realiza el direccionamiento e indexado en una misma instrucción. el indexado ocurre después de la indirección.
- ∗ Pre-indexado: igual al post-indexado, pero la indexación ocurre antes de la indirección.
- Direccionamiento por Pila (Stack): Esta forma de direccionamiento utiliza la pila para almacenar la dirección del operando. Esta técnica de direccionamiento es similar a al direccionamieno por registro en que no requiere acceso a memoria sin embargo tiene aplicaciones limitadas y requiere el correcto manejo de la pila
