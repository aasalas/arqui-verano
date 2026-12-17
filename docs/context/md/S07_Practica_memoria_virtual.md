<!-- Fuente: docs/context/presentaciones/Semana_7/Práctica_memoria_virtual.pdf | Docling, ocr=True -->
# Práctica_memoria_virtual

## Página 1

## Sección 1: Preguntas

1. 10.1 ¿Cuál es la diferencia entre una dirección virtual y una física?
2. 10.2 En una computadora multiprogramada, notas que dos programas están haciendo referencia a la misma dirección virtual pero parecen obtener resultados diferentes cuando cargan desde la dirección. ¿Es esto un problema?
3. 10.3 Si un procesador tiene direcciones virtuales de 32 bits, direcciones físicas de 28 bits y páginas de 2 KB, ¿cuántos bits se requieren para los números de página virtual y física?
4. 10.4 Un sistema tiene direcciones virtuales de 48 bits, direcciones físicas de 36 bits y 128 MB de memoria principal. Si el sistema utiliza páginas de 4096 bytes, ¿cuántas páginas virtuales y físicas pueden admitir los espacios de direcciones? ¿Cuántos marcos de página de memoria principal hay?
5. 10.5 ¿Por qué la gran mayoría de los sistemas utilizan páginas virtuales y físicas que tienen el mismo tamaño?
6. 10.6 Dado el siguiente conjunto de mapeos de direcciones para una arquitectura en la que las direcciones virtuales y físicas son de 32 bits y las páginas tienen un tamaño de 4 KB, ¿cuál es la dirección física que corresponde a cada una de las siguientes direcciones virtuales? a. 0x22433007 b. 0x13385abc c. 0xabc89011 (Mapeos provistos: 0xabc89 -&gt; 0x97887; 0x13385 -&gt; 0x99910; 0x22433 -&gt; 0x00001; 0x54483 -&gt; 0x1a8c2)
7. 10.7 Un sistema tiene direcciones virtuales de 32 bits, direcciones físicas de 24 bits y páginas de 2 KB. a. ¿Qué tamaño tiene cada entrada de la tabla de páginas si se utiliza una tabla de un solo nivel? (Redondea hacia arriba al byte más cercano). b. ¿Cuántas entradas de tabla de páginas se requieren para este sistema? c. ¿Cuánto almacenamiento se requiere para la tabla de páginas (tabla de un solo nivel)?
8. 10.8 Para un sistema con direcciones virtuales y físicas de 22 bits y tamaños de página de 1 KB, ¿cuántos niveles se requerirían en una tabla de páginas multinivel? ¿Cuánto almacenamiento adicional se requeriría para la tabla de páginas multinivel en comparación con una tabla de páginas de un solo nivel para el sistema? Redondea el tamaño de una entrada de tabla de páginas hasta una potencia de 2 bytes para simplificar los cálculos.
9. 10.9 Un sistema tiene páginas de 4096 bytes y utiliza una tabla de páginas multinivel. Si el sistema requiere una tabla de páginas de 4 niveles, ¿cuáles son el número mínimo y

---

## Página 2

máximo de bits en sus direcciones virtuales? Asume entradas de 64 bits.

10. 10.10 Un procesador dado tiene direcciones físicas y virtuales de 32 bits. El tamaño de la página es 1 KB, y el TLB del procesador tiene 128 entradas, y es asociativo por conjuntos de 4 vías. ¿Cuánto almacenamiento se requiere para el TLB?
11. 10.11 Si el TLB de un procesador tiene una tasa de aciertos del 90 por ciento, y toma 200 ciclos buscar en la tabla de páginas, ¿cuál es el tiempo promedio de traducción de direcciones?
12. 10.12 El TLB de un procesador toma 2.2 ns para traducir una dirección en un acierto de caché. La matriz de etiquetas de la caché toma 2.5 ns para acceder, la lógica de acierto/fallo toma 1.0 ns, la matriz de datos tiene un tiempo de acceso de 3.4 ns y toma 0.5 ns devolver los datos. ¿Cuál es la latencia del acierto de caché en los diferentes diseños?
13. 10.13 ¿Cómo evita el sistema de memoria virtual que los programas accedan a los datos de los demás?
14. 10.14 ¿Por qué los sistemas que utilizan la paginación por demanda generalmente ofrecen un mayor rendimiento que los que utilizan memoria virtual mediante intercambio (swapping)?
15. 10.15 Todos los diseños de tabla de páginas y TLB presentados en este capítulo han asumido un sistema de memoria virtual de escritura diferida (write-back), proporcionando un bit sucio para registrar si cada página ha sido modificada. Sugiere una explicación de por qué no se utilizan sistemas de memoria virtual de escritura simultánea (write-through).
16. 10.16 ¿Qué sucede en un sistema con TLB cuando ocurre un fallo de TLB pero la página sí está mapeada, en contraste con cuando la página no está mapeada?
17. 10.17 ¿Por qué las tablas de páginas invertidas pueden ser ventajosas frente a las tablas de páginas multinivel en términos de almacenamiento requerido?

---

## Página 3

## Sección 2: Respuestas

- 10.1 Las direcciones físicas referencian directamente ubicaciones en la memoria del sistema. Son las direcciones que el procesador envía al sistema de memoria. Las direcciones virtuales son las direcciones que los programas utilizan en sus operaciones de carga y almacenamiento. El sistema de memoria virtual es responsable de traducir las direcciones virtuales utilizadas por un programa a las direcciones físicas utilizadas por el sistema de memoria como parte de la ejecución de cada referencia a memoria.
- 10.2 En casi todos los casos, esto no es un problema sino el comportamiento previsto del sistema. Por defecto, cada programa tiene su propio espacio de direcciones virtuales, y el sistema de memoria virtual administra las traducciones de direcciones virtuales a físicas de manera que no haya dos programas que se mapeen en la misma dirección física, para evitar que accedan a los datos del otro. Por lo tanto, la explicación más probable para el comportamiento observado es que los dos programas están accediendo a la misma dirección virtual pero a diferentes direcciones físicas.
- 10.3 El logaritmo en base 2 de 2048 es 11, por lo que se requieren 11 bits de cada dirección para especificar el desplazamiento dentro de la página. Por lo tanto, se requieren 21 bits (32 - 11) para especificar el número de página virtual y 17 bits para el número de página física.
- 10.4 4096 = 2^12, por lo que 12 bits de las direcciones virtuales y físicas se utilizan para el desplazamiento dentro de una página. El VPN tiene una longitud de 36 bits (48 -12), por lo que el espacio de direcciones virtuales puede admitir 2^36 páginas virtuales. El PPN tiene una longitud de 24 bits (36 -12), por lo que el espacio de direcciones físicas puede admitir 2^24 páginas físicas. Para obtener el número de marcos de página en el sistema, dividimos la cantidad de memoria principal por el tamaño de cada página. 128 MB / 4 KB = 32,768 marcos de página.
- 10.5 Tanto las direcciones virtuales como las físicas se pueden dividir en un número de página que identifica la página que contiene una dirección y un desplazamiento que identifica la ubicación de la dirección dentro de la página. Si las páginas virtuales y físicas en un sistema son del mismo tamaño, entonces el desplazamiento de una dirección virtual puede concatenarse en el número de página física que corresponde a la página virtual que contiene la dirección para producir la dirección física. Si fueran de tamaños diferentes, se requeriría algún medio más complicado para generar la dirección física.

---

## Página 4

## ● 10.6

- a. En este sistema, los 12 bits bajos de la dirección (0x007, en este caso) son el desplazamiento dentro de la página, y los 20 bits altos (0x22433) definen el número de página virtual. Mirando en la tabla, vemos que el PPN es 0x00001; concatenando el desplazamiento obtenemos la dirección física (0x00001007).
- b. 0x99910abc.
- c. 0x97887011.

## ● 10.7

- a. Un tamaño de página de 2 KB significa que se requieren 11 bits para el campo de desplazamiento. Por lo tanto, se requieren 13 bits para el PPN. Cada entrada necesita mantener el PPN y los bits válidos y sucios, para un total de 15 bits, que se redondea a 16 bits o 2 bytes.
- b. Con un tamaño de página de 2 KB, el espacio de direcciones virtuales puede albergar 2^21 páginas, requiriendo 2^21 entradas en la tabla de páginas.
- c. Cada entrada de la tabla de páginas requiere 2 bytes de almacenamiento, por lo que la tabla ocupa 2^22 bytes, o 4 MB.
- 10.8 Con páginas de 1 KB, el sistema tiene VPNs y PPNs de 12 bits. Dado que cada entrada debe contener un PPN, un bit válido y un bit sucio, la entrada redondea a 4 bytes. Esto significa que se pueden almacenar 256 entradas en una página, y los grupos de bits utilizados para indexar cada nivel son de 8 bits de longitud (log2(256) = 8). Por lo tanto, el VPN se dividirá en 3 grupos de bits para una tabla de 3 niveles. El almacenamiento total adicional requerido para la tabla multinivel (nivel superior e intermedio) es 1 KB + 64 KB, lo que da una sobrecarga de 65 KB.
- 10.9 Con 4096 bytes por página (12 bits de desplazamiento) y 64 bits por entrada, una página puede contener 512 entradas. Se utilizan hasta 9 bits del VPN para abordar cada nivel (2^9 = 512). El número máximo de bits en la dirección virtual es por lo tanto 4 grupos * 9 bits por grupo + 12 bits de desplazamiento = 48 bits. El número mínimo posible es simplemente 1 bit más de lo que cabría en una tabla de 3 niveles, es decir, (3 grupos * 9 bits + 12 bits) + 1 = 40 bits. Las direcciones deben tener entre 40 y 48 bits de longitud.
- 10.10 Con direcciones de 32 bits y páginas de 1 KB, el VPN y PPN son de 22 bits cada uno. Con 128 entradas y asociatividad de 4 vías, hay 32 conjuntos en el TLB, por lo que se utilizan 5 bits del VPN para seleccionar un conjunto. Por lo tanto, solo tenemos que almacenar 17 bits del VPN, pero necesitamos los 22 bits del PPN, dando un total de 41

---

## Página 5

bits por entrada (17 + 22 + 2 bits adicionales). 41 * 128 = 5.125 KB.

- 10.11 Utilizando nuestra ecuación estándar, el tiempo promedio de traducción es (Thit * Phit) + (Tmiss * Pmiss). Dado que Thit es 0 en este caso, la ecuación se simplifica a Tmiss * Pmiss = 200 ciclos * 0.1 = 20 ciclos.

## ● 10.12

- Si la caché es virtualmente direccionada/virtualmente etiquetada, la latencia es 3.5 ns (determinar el acierto) + 0.5 ns (devolver los datos) = 4.0 ns.
- En el caso virtualmente direccionado/físicamente etiquetado, la traducción del TLB (2.2 ns) se oculta bajo el acceso a la matriz de etiquetas (2.5 ns). La latencia será 2.5 ns (acceso a la etiqueta) + 1 ns (lógica) + 0.5 ns (devolver datos) = 4.0 ns.
- En el caso físicamente direccionado/físicamente etiquetado, la traducción de direcciones debe completarse antes de que comience el acceso a la caché, por lo que es 2.2 ns (TLB) + 2.5 ns (matriz de etiquetas) + 1.0 ns (lógica) + 0.5 ns (devolver datos) = 6.2 ns.
- 10.13 Cada programa tiene su propio espacio de direcciones virtuales. El sistema de memoria virtual se encarga de garantizar que las direcciones virtuales de diferentes programas se traduzcan a direcciones físicas diferentes, de modo que ninguna dirección virtual de dos programas se asigne a la misma dirección física al mismo tiempo. Esto evita que los programas accedan a los datos de otros.
- 10.14 Los sistemas de paginación por demanda copian las páginas en la memoria principal a medida que los programas acceden a ellas, mientras que los sistemas de intercambio copian toda la memoria utilizada por un programa en la memoria principal cuando el sistema cambia de contexto al programa. Cuando un programa solo hace referencia a algunos de sus datos durante su porción de tiempo, el sistema de paginación por demanda copiará menos datos del disco duro, mejorando el rendimiento.
- 10.15 Los sistemas de memoria virtual no son de escritura simultánea debido a la enorme diferencia de velocidades entre la memoria principal y los discos duros. Los discos duros tienen tiempos de acceso de varios milisegundos, mientras que los tiempos de acceso a la memoria principal suelen estar en el rango de los cientos de nanosegundos. Si cada escritura a la memoria principal tuviera que enviarse al disco, el disco sería incapaz de seguir el ritmo, y el procesador tendría que detenerse a esperar que las escrituras fuesen manejadas por el disco duro. Recolectar todas las escrituras en una página y escribir la página modificada en el disco una vez cuando es desalojada reduce enormemente el número de escrituras al disco.

---

## Página 6

- 10.16 Si ocurre un fallo de TLB, pero la página está mapeada, el sistema accede a la tabla de páginas para encontrar la traducción, la copia en el TLB y continúa , lo cual toma un tiempo relativamente corto, generalmente unos pocos cientos de ciclos. En cambio, si la página no está mapeada, ocurre un fallo de página ; esto requiere acceder al disco para que el sistema operativo cargue la página, lo cual típicamente toma varios milisegundos.
- 10.17 Las tablas de páginas invertidas son una técnica que reduce en gran medida la cantidad de almacenamiento requerido. Esto se debe a que una tabla de páginas invertida consta de un conjunto de entradas, una por cada marco de página física en el sistema. Por lo tanto, la cantidad de almacenamiento requerida depende de la cantidad de memoria principal en el sistema, no del tamaño del espacio de direcciones virtuales , lo que soluciona el problema de que una tabla que mapee todo el espacio de direcciones de un procesador moderno sea enorme.
