<!-- Fuente: docs/context/presentaciones/Semana_5/Enunciados_cache_con_solución.pdf | Docling, ocr=True -->
# Enunciados_cache_con_solución

## Página 1

## Enunciados de los Problemas (Capítulo 9)

(Tomado del Capítulo 8 del libro: "Computer Architecture" de Nicholas Carter)

- 9.1 Tamaño de la Caché ¿Por qué el aumento de la capacidad de una caché tiende a incrementar su tasa de aciertos?
- 9.2 Asociatividad ¿Por qué el aumento de la asociatividad de una caché generalmente incrementa su tasa de aciertos?

## 9.3 Longitud de Línea

- a. ¿Por qué el aumento de la longitud de línea de una caché a menudo incrementa su tasa de aciertos?
- b. ¿Por qué el aumento de la longitud de línea de una caché a veces reduce el rendimiento del sistema, incluso si la tasa de aciertos de la caché aumenta?
- c. ¿Por qué el aumento de la longitud de las líneas de una caché podría disminuir la tasa de aciertos?
- 9.4 Alineación Para una caché con líneas de 128 bytes, proporcione la dirección de la primera palabra en la línea que contiene las siguientes direcciones:
- a. 0xa23847ef
- b. 0x7245e824
- c. 0xeefabcd2
- 9.5 Líneas frente a Longitud de Línea Para una caché con una capacidad de 32 KB, ¿cuántas líneas tiene la caché para longitudes de línea de 32, 64 o 128 bytes?
- 9.6 Tecnología DRAM y Tiempo de Carga de Línea Suponga una DRAM sin modo de página con una latencia de 10 ciclos de procesador por referencia, y una DRAM de modo de página

---

## Página 2

con una latencia de 10 ciclos para la primera referencia a una fila y 5 ciclos para cada referencia subsiguiente.

- a. Si la memoria principal transfiere una palabra de 4 bytes a la caché por cada referencia, ¿cuánto tiempo toma buscar una línea de 64 bytes con cada tipo de DRAM? (Asuma alineación y que cada línea está en una fila distinta).
- b. ¿Cuántos datos tendría que transferir una memoria DRAM sin modo de página por solicitud para igualar o mejorar el tiempo de búsqueda de la DRAM de modo de página del inciso (a)?
- c. ¿Cómo cambian las respuestas a (a) y (b) si la caché tiene líneas de 256 bytes?
- 9.7 Conjuntos frente a Asociatividad Si una caché tiene una capacidad de 16 KB y una longitud de línea de 128 bytes, ¿cuántos conjuntos (sets) tiene si es asociativa por conjuntos de 2, 4 u 8 vías?
- 9.8 Tamaños de la Matriz de Etiquetas (Tag Array) Una caché tiene 64 KB de capacidad, líneas de 128 bytes y es asociativa por conjuntos de 4 vías. El sistema usa direcciones de 32 bits.
- a. ¿Cuántas líneas y conjuntos tiene la caché?
- b. ¿Cuántas entradas se requieren en la matriz de etiquetas?
- c. ¿Cuántos bits de etiqueta se requieren en cada entrada?
- d. Si la caché es de escritura directa (write-through), ¿cuántos bits se requieren por entrada y cuál es el almacenamiento total de la matriz de etiquetas con política LRU? ¿Y si es de escritura diferida (write-back)?
- 9.9 Direccionamiento Para la caché del problema 9.8, indique el número del conjunto que se buscará y el byte dentro de la línea para las siguientes direcciones:
- a. 0xabc89987

---

## Página 3

- b. 0x32651987
- c. 0x228945db
- d. 0x48569cac
- 9.10 Tiempo de Acceso a la Caché Suponga que toma 2.5 ns acceder a la matriz de etiquetas, 4 ns a la de datos, 1 ns para la comparación hit/miss y 1 ns para devolver los datos.
- a. ¿Cuál es el camino crítico en un acierto de caché?
- b. ¿Cuál es la latencia de acierto de la caché?
- c. ¿Cuál sería la latencia si ambos accesos a matrices fueran de 3 ns?
- 9.11 Tasa de Aciertos frente a Tiempo de Acceso Una caché tiene latencia de 10 ns y una tasa de fallos del 5%. Un cambio reduce los fallos al 3% pero aumenta la latencia a 15 ns. ¿Bajo qué condiciones de tiempo de fallo (Tmiss) es beneficioso este cambio?
- 9.12 Tasa de Aciertos frente a Tiempo de Búsqueda de Línea Una caché tiene una tasa de aciertos del 95%, líneas de 128 bytes y latencia de 5 ns. La memoria tarda 100 ns por la primera palabra y 10 ns por las subsiguientes.
- a. ¿Cuál es el Tmiss?
- b. ¿Si duplicar la línea reduce los fallos al 3%, se reduce el tiempo de acceso promedio?
- 9.13 Fallos Obligatorios, de Capacidad y de Conflicto Un programa tiene 1,000,000 de referencias con una tasa de fallos del 7% (1/4 obligatorios, 1/4 de capacidad, 1/2 de conflicto).
- a. ¿Cuál es el máximo de fallos eliminables si solo se aumenta la asociatividad?

---

## Página 4

- b. ¿Y si se aumentan tanto el tamaño como la asociatividad?

9.14 Escritura Diferida frente a Escritura Directa Una caché tiene líneas de 4 palabras. La memoria DRAM de modo de página tarda 100 ns por la primera palabra y 10 ns por las siguientes. El 25% de las líneas expulsadas están sucias y fueron escritas 5 veces en promedio.

- a. ¿Cuál es el tiempo promedio para buscar una línea en ambos casos?
- b. ¿Cuál gasta más tiempo escribiendo datos?
- c. ¿Cuántas escrituras por línea harían que la respuesta a (b) cambie?

9.15 Cachés Unificadas frente a Harvard Un sistema reemplaza cachés separadas de 16 KB por una unificada de 48 KB, pero los fallos totales aumentan.

- a. Explique esto si el programa ocupa 10 KB de instrucciones y 64 KB de datos.
- b. Explique esto si el programa ocupa 10 KB de instrucciones y 15 KB de datos.
- 9.16 Alineación de Datos Analice el siguiente programa:

```
main() { int a[128], b[128], c[128], i; for (i=0; i<128; i++) { a[i]=b[i]+c[i]; } }.
```

Suponga que el programa está corriendo en un sistema con caché de datos de 32 KB y de instrucciones de 16 KB (mapeo directo, líneas de 128 bytes, enteros de 4 bytes).

- a. ¿Afecta la ubicación del código la tasa de aciertos de alguna caché?
- b. ¿Es posible ubicar los arreglos para que no haya fallos de capacidad o conflicto?

---

## Página 5

- c. ¿Cuál es la asociatividad máxima para la que aún pueden ocurrir fallos de conflicto?
- d. ¿Cómo cambian las respuestas si se usa una caché unificada de 48 KB?

## II. Soluciones de los Problemas (Capítulo 9)

9.1 Solución Permite almacenar más datos. Si el programa referencia más datos que la capacidad de la caché, el aumento incrementa la fracción de datos que pueden mantenerse en ella, subiendo la tasa de aciertos. Si el programa ya cabe, el cambio no ayuda a menos que elimine conflictos específicos.

9.2 Solución Reduce los fallos de conflicto al permitir que cada dirección se almacene en más lugares dentro de un conjunto, evitando que varias direcciones compitan por un único espacio limitado.

## 9.3 Solución

- a. Debido a la localidad espacial: al traer una línea más larga, se cargan direcciones adyacentes que probablemente se usarán pronto.
- b. Porque aumenta el tiempo de búsqueda de la línea y se puede estar trayendo datos innecesarios que desperdician ancho de banda.
- c. Porque reduce el número total de líneas disponibles en la caché, aumentando la probabilidad de que dos direcciones mapeen al mismo lugar y causen conflictos.

9.4 Solución Se ponen a 0 los 7 bits menos significativos (log2 de 128 = 7):

- a. 0xa2384780
- b. 0x7245e800
- c. 0xeefabc80

---

## Página 6

## 9.5 Solución Número de líneas = capacidad / longitud de línea:

- 32 KB / 32 bytes = 1024 líneas
- 32 KB / 64 bytes = 512 líneas
- 32 KB / 128 bytes = 256 líneas

## 9.6 Solución

- a. Se requieren 16 peticiones (64 / 4).
- o DRAM normal: 16 * 10 = 160 ciclos.
- o DRAM modo página: 10 + (15 * 5) = 85 ciclos.
- b. 85 ciclos permiten 8.5 peticiones en DRAM normal (se redondea a 8). Debe transferir 64 bytes / 8 peticiones = 8 bytes (2 palabras) por petición.
- c. Para 256 bytes (64 peticiones):
- o DRAM normal: 640 ciclos. DRAM modo página: 10 + (63 * 5) = 325 ciclos.
- o DRAM normal requeriría 2 palabras por petición (640 / 2 = 320 ciclos).

9.7 Solución Total líneas = 16 KB / 128 bytes = 128 líneas. Conjuntos = líneas / asociatividad:

- 2 vías: 64 conjuntos
- 4 vías: 32 conjuntos
- 8 vías: 16 conjuntos

## 9.8 Solución

---

## Página 7

- a. 512 líneas (64 KB / 128). 128 conjuntos (512 / 4).
- b. 512 entradas (una por línea).
- c. log2(128 conjuntos) = 7 bits para conjunto. log2(128 bytes/línea) = 7 bits para byte. Etiqueta = 32 - 7 - 7 = 18 bits.
- d. Write -through: 18 (etiqueta) + 2 (edad LRU) + 1 (validez) = 21 bits. Total = 10,752 bits.
- o Write -back: 21 + 1 (sucio) = 22 bits. Total = 11,264 bits.

## 9.9 Solución Byte = bits 0-6. Conjunto = bits 7-13:

- a. Byte = 0x7, Conjunto = 0x33 (51).
- b. Byte = 0x7, Conjunto = 0x33 (51).
- c. Byte = 0x5b (91), Conjunto = 0xb (11).
- d. Byte = 0x2c (44), Conjunto = 0x39 (57).

## 9.10 Solución

- a. La matriz de datos (4 ns) es más lenta que la determinación de acierto (2.5 ns etiquetas + 1 ns lógica = 3.5 ns).
- b. Latencia = tiempo datos + tiempo devolución = 4 + 1 = 5 ns.
- c. Camino crítico: comparación (3 + 1 = 4 ns). Latencia = 4 + 1 = 5 ns.

---

## Página 8

9.11 Solución Tiempo promedio (actual) = (10 * 0.95) + (Tmiss * 0.05). Tiempo promedio (nuevo) = (15 * 0.97) + (Tmiss * 0.03).

- Es beneficioso si Tmiss &gt; 252.5 ns.

## 9.12 Solución

- a. Tmiss = 5 ns (detección) + 100 ns (primera word) + 31 * 10 ns (restantes) + 5 ns (reejecución) = 420 ns.
- b. Original = (0.95 * 5) + (0.05 * 420) = 25.75 ns. Duplicado (Tmiss = 740 ns) = (0.97 * 5) + (0.03 * 740) = 27.1 ns. No es beneficioso.

## 9.14 Solución

- a. Búsqueda básica = 130 ns. Write-through = 130 ns. Write-back = 130 + (0.25 * 130) = 162.5 ns.
- b. Write -through: cada escritura tarda 100 ns (total 5 * 100 = 500 ns). Write-back: escribe la línea una vez al final (130 ns). Gasta más la de escritura directa.
- c. El punto de equilibrio es 1.3 escrituras por línea (130 / 100).

## 9.16 Solución

- a. No, las cachés separadas evitan conflictos código-datos.
- b. Sí, los tres arreglos suman 1.5 KB. Deben mapear a conjuntos distintos para evitar conflictos.
- c. Asociatividad de 2 vías (el peor caso es que los 3 arreglos mapeen al mismo conjunto).
- d. En la unificada, la ubicación del código sí puede afectar al competir con los datos. Se pueden tener conflictos con asociatividad de 3 vías o menos.

---

## Página 9

_(página gráfica: sin texto extraíble)_
