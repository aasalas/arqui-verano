<!-- Fuente: docs/context/presentaciones/Semana_10/Ejercicios.pdf | Docling, ocr=True -->
# Ejercicios

## Página 1

## Ejemplos del Capítulo

Ejemplo 1 (página 148) Considere el siguiente fragmento de programa: Code snippet ADD rl, r2, r3 LD r4, (r5) SUB r7, rl, r9 MUL r5, r4, r4 SUB r1, r12, r10 ST (r13), r14 OR r15, r14, r12 ¿Cuánto tiempo tardaría este programa en emitirse en un procesador que permite ejecutar dos instrucciones simultáneamente? ¿Y en un procesador que permite ejecutar cuatro instrucciones simultáneamente? Asuma que el procesador puede ejecutar instrucciones en cualquier orden que no viole las dependencias de datos, que todas las instrucciones tienen latencias de un ciclo y que todas las unidades de ejecución del procesador pueden ejecutar cualquiera de las instrucciones del fragmento.

Ejemplo 2 (página 155) En un procesador superescalar de ejecución fuera de orden con 8 unidades de ejecución, ¿cuál es el tiempo de ejecución de la siguiente secuencia con y sin renombramiento de registros si cualquier unidad de ejecución puede ejecutar cualquier instrucción y la latencia de todas las instrucciones es de un ciclo? Asuma que el archivo de registros de hardware contiene suficientes registros para reasignar cada registro de destino a un registro de hardware diferente y que la profundidad del pipeline es de 5 etapas. Code snippet LD r7, (r8) MUL r1, r7, r2 SUB r7, r4, r5 ADD r9, r7, r8 LD r8, (r12) DIV r10, r8, r10

Ejemplo 3 (página 158) Muestre cómo un compilador planificaría la siguiente secuencia de operaciones para su ejecución en un procesador VLIW con 3 unidades de ejecución. Asuma que todas las operaciones tienen una latencia de dos ciclos y que cualquier unidad de ejecución puede ejecutar cualquier operación.

---

## Página 2

Code snippet ADD r1, r2, r3 SUB r16, r14, r7 LD r2, (r4) LD r14, (r15) MUL r5, r1, r9 ADD r9, r10, r11 SUB r12, r2, r14

## Problemas:

7.1. ¿Qué es el paralelismo a nivel de instrucción? ¿Cómo lo explotan los procesadores para mejorar el rendimiento?

7.2. ¿Cuál es la cadena más larga de operaciones dependientes (incluya las dependencias de nombre) en el siguiente fragmento de programa? Code snippet LD r7, (r8) SUB r10, r11, r12 MUL r13, r7, r11 ST (r9), r13 ADD r13, r2, rl LD r5, (r6) SUB r3, r4, r5

7.3. Si el fragmento de código del Problema 7.2 se ejecutara en un procesador superescalar con un número infinito de unidades de ejecución y latencias de un ciclo para todas las operaciones, ¿cuánto tiempo tardaría en emitirse? (En otras palabras, ¿qué limitaciones imponen las dependencias del fragmento de programa sobre el tiempo de emisión?)

7.4. ¿Cuánto tiempo tardará el siguiente fragmento de código en emitirse en un procesador superescalar en orden con dos unidades de ejecución, donde todas las instrucciones tienen latencias de 1 ciclo y cualquier unidad de ejecución puede ejecutar cualquier instrucción? Code snippet LD r1,(r2) SUB r4, r5, r6 ADD r3, r1, r7 MUL r8, r3, r3 ST (r11), r4

---

## Página 3

ST (r12), r8 ADD r15, r14, r13 SUB r10, r15, r10 ST (r9), r10

7.5. ¿Cuánto tiempo tardará la siguiente secuencia de código en emitirse en un procesador superescalar en orden con 4 unidades de ejecución, donde cualquier unidad de ejecución puede ejecutar cualquier operación, las operaciones de carga tienen una latencia de 2 ciclos y todas las demás operaciones tienen una latencia

de 1 ciclo? Code snippet ADD r1, r2, r3 SUB r5, r4, r5 LD r4, (r7) MUL r4, r4, r4 ST (r7), r4 LD r9, (r10) LD r11, (r12) ADD r11, r11, r12 MUL r11, r11, r11 ST (r12), r11

7.6. ¿Cuánto tiempo tardarían las siguientes instrucciones en ejecutarse en un procesador superescalar en orden con dos unidades de ejecución, donde cada unidad de ejecución puede ejecutar cualquier operación, las operaciones de carga

tienen una latencia de 3 ciclos y todas las demás operaciones tienen una latencia de 2 ciclos? Asuma que el procesador tiene un pipeline de 6 etapas. Code snippet LD r4, (r5) LD r7, (r8) ADD r9, r4, r7 LD r10, (r11) MUL r12, r13, r14 SUB r2, r3, rl ST (r2), r15 MUL r21, r4, r7 ST (r22), r23 ST (r24), r21

7.7. ¿Cuánto tiempo tardaría en emitirse el programa del Problema 7.6 si el procesador estuviera limitado de modo que, como máximo, una de las instrucciones emitidas en un ciclo pudiera ser una operación de memoria (carga o almacenamiento), y como máximo una de las instrucciones pudiera ser una operación no de memoria? (es decir, si una de las unidades de ejecución ejecutara solo instrucciones de memoria y una de las unidades de ejecución ejecutara solo instrucciones no de memoria). Todos los demás parámetros del procesador son los mismos que en el Problema 7.6.

---

## Página 4

7.8. ¿Cuánto tiempo tardaría el fragmento de código del Problema 7.4 en emitirse en un procesador superescalar de ejecución fuera de orden con todos los demás parámetros iguales a los del ejercicio original? Asuma que la ventana de instrucciones del procesador es lo suficientemente grande como para cubrir todo el fragmento de código y que el procesador adopta el enfoque "codicioso" (greedy) para emitir instrucciones discutido en el capítulo.

7.9. ¿Cuánto tiempo tardará en emitirse el fragmento de código del Problema 7.5 en un procesador de ejecución fuera de orden cuyos otros parámetros son los mismos que los del ejercicio original? Use la suposición de planificación "codiciosa" y asuma que la ventana de instrucciones del procesador es lo suficientemente grande como para cubrir todo el fragmento del programa.

7.10. ¿Cuánto tiempo tardarían en emitirse las instrucciones del Problema 7.6 en un procesador superescalar de ejecución fuera de orden con 2 unidades de ejecución, donde todas las latencias de operación son las mismas que en el Problema 7.6? Use la suposición de planificación "codiciosa" y asuma que la ventana de instrucciones del procesador es lo suficientemente grande como para cubrir todo el fragmento del programa.

7.11. Suponga que el procesador del Problema 7.10 tuviera 1 unidad de ejecución que ejecutara instrucciones de memoria y 1 unidad de ejecución que ejecutara instrucciones no de memoria. Si todos los demás parámetros del procesador permanecen iguales, ¿cuánto tiempo tardaría en emitirse el fragmento de código?

7.12. ¿Cuántos registros de hardware se requieren para permitir que el renombramiento de registros rompa todas las dependencias WAR y WAW en el siguiente conjunto de instrucciones? Code snippet LD r1, (r2) ADD r3, r4, r1 SUB r4, r5, r6 MUL r7, r4, r8

---

## Página 5

ASH r8, r9, r10 SUB r11, r8, r12 DIV r12, r13, r14 ST (r15), r12

7.13. Muestre cómo el hardware de renombramiento de registros transformaría el fragmento de código del ejercicio anterior. Asuma que el procesador tiene suficientes registros de hardware para realizar el renombramiento requerido.

7.14. ¿Cuánto tiempo tardarían la secuencia de código original del Problema 7.12 y la secuencia de código renombrada del ejercicio anterior en emitirse en un procesador superescalar de ejecución fuera de orden con 4 unidades de ejecución, cada una de las cuales puede ejecutar cualquier operación? Asuma que todas las instrucciones tienen latencias de 1 ciclo, use la suposición de planificación "codiciosa" y asuma que la ventana de instrucciones del procesador es lo suficientemente grande como para cubrir toda la secuencia de código.

7.15. Muestre cómo un compilador planificaría el código del Problema 7.5 para su ejecución en un procesador VLIW con el mismo número de unidades de ejecución y latencias de instrucción que se especificaron en el ejercicio original. A diferencia de los problemas de ejecución fuera de orden, debe asumir que el compilador examina todos los ordenamientos de instrucciones posibles para encontrar la mejor planificación. Asegúrese de incluir los NOPs (instrucciones sin operación) para las operaciones no utilizadas.

7.16. Muestre cómo un compilador planificaría el siguiente programa para su ejecución en un VLIW con 4 unidades de ejecución, cada una de las cuales puede ejecutar cualquier tipo de instrucción. Las instrucciones de carga tienen una latencia de 3 ciclos, y todas las demás instrucciones tienen una latencia de 1 ciclo. Tenga en cuenta que, en un VLIW, el valor antiguo del registro de destino de una operación permanece disponible para ser leído hasta que la operación se completa. Code snippet SUB r4, r7, r8 MUL r10, r11, r12 DIV r14, r13, r15 ADD r9, r3, r2 LD r7, (r20) LD r8, (r21) LD r11, (r22)

---

## Página 6

LD r12, (r23) LD r13, (r24) LD r15, (r25) LD r3, (r30) LD r2, (r31) ST (r26), r4 ST (r27), r10 ST (r28), r14 ST (r29), r9

7.17. ¿Por qué desenrollar (unrolling) un bucle a menudo mejora el rendimiento?

7.18. Muestre cómo un compilador desenrollaría el siguiente bucle infinito 4 veces. Asegúrese de incluir el código de preámbulo (el código que calcula todos los punteros requeridos para las operaciones dentro de cada iteración del bucle desenrollado). Asuma que el procesador tiene tantos registros arquitectónicos como sea necesario.

## Code snippet

loop: LD r1, (r2) LD r3, (r4) LD r5, (r6) ADD r1, r1, r3 ADD r1, r1, r5 DIV r1, r1, r7 ST (r0), r1 ADD r2, #4, r2 ADD r4, #4, r4 ADD r6, #4, r6 ADD r0, #4, r0 BR loop

7.19. Muestre cómo un compilador planificaría las versiones original y desenrollada del bucle del ejercicio anterior para su ejecución en un procesador VLIW de 4 vías que puede ejecutar una instrucción en cualquier unidad de ejecución. Asuma latencias de 3 ciclos para operaciones LD, y 2 ciclos para DIV y ADD. Asuma que el retardo de la rama del procesador es lo suficientemente largo como para que todas las operaciones en una iteración se completen antes de que comience la siguiente iteración. Como en los otros problemas de VLIW, asuma que el compilador examina todos los ordenamientos de operaciones posibles para encontrar uno que se ajuste en el menor número de instrucciones.

---

## Página 7

_(página gráfica: sin texto extraíble)_

---

## Página 8

## RESPUESTAS:

## Respuestas de los Ejemplos del Capítulo

Respuesta al Ejemplo 1 (página 148) En un procesador que permite ejecutar dos instrucciones simultáneamente, este

programa tardaría cuatro ciclos en emitirse. Una secuencia de emisión posible es:

- Ciclo 1: ADD rl, r2, r3 y LD r4, (r5)
- Ciclo 2: SUB r7, rl, r9 y MUL r5, r4, r4
- Ciclo 3: SUB r1, r12, r10 y ST (r13), r14
- Ciclo 4: OR r15, r14, r12

Si el procesador puede ejecutar cuatro instrucciones simultáneamente, el programa puede emitirse en dos ciclos, de la siguiente manera:

- Ciclo 1: ADD rl, r2, r3 , LD r4, (r5) , ST (r13), r14 , OR r15, r14, r12
- Ciclo 2: SUB r7, rl, r9 , MUL r5, r4, r4 , SUB rl, r12, r10

No es posible emitir este fragmento en un solo ciclo debido a las dependencias RAW entre las instrucciones ADD/SUB y LD/MUL . Respuesta al Ejemplo 2 (página 155) En este ejemplo, las dependencias de nombre (WAR) son una limitación significativa. Sin renombramiento de registros, la secuencia de ejecución se ve forzada, resultando en un tiempo de ejecución total de 8 ciclos. Después del renombramiento de registros, el programa se divide en tres conjuntos de dos instrucciones dependientes cada uno: (LD hw7 , MUL hw1), (SUB hw17 , ADD hw9) y (LD hw18 , DIV hw10). Las instrucciones SUB y la segunda LD ahora pueden emitirse en el mismo ciclo que la primera LD. Las instrucciones MUL , ADD y DIV se emiten en el siguiente ciclo. Esto resulta en un tiempo de emisión de 2 ciclos. El tiempo de ejecución total es: 5 ciclos (latencia del pipeline) + 2 ciclos (tiempo de emisión) - 1 = 6 ciclos . Respuesta al Ejemplo 3 (página 158)

La planificación se muestra en la Figura 7-7 del libro. Es importante notar que la instrucción LD r14, (r15) se planifica en la instrucción VLIW antes de la operación SUB r16, r14, r7, a pesar de que la SUB aparece antes en el programa original y lee el registro de destino de la LD. Esto es posible porque las operaciones VLIW no sobrescriben sus registros de destino hasta que completan su latencia (en este caso, dos ciclos). Por lo tanto, la SUB puede leer el valor antiguo de r14 y generar el resultado correcto. Planificar las operaciones de esta manera fuera de orden permite que el programa se complete en menos instrucciones VLIW.

---

## Página 9

_(página gráfica: sin texto extraíble)_

---

## Página 10

## Respuestas a los Problemas Resueltos

7.1. El paralelismo a nivel de instrucción se refiere al hecho de que muchas instrucciones en un programa secuencial son independientes, lo que significa que no es necesario ejecutarlas en el orden en que aparecen. Los procesadores explotan esto ejecutando estas instrucciones independientes en paralelo, utilizando múltiples unidades de ejecución, lo que reduce el tiempo total de ejecución del programa.

7.2. La cadena de dependencias más larga tiene cuatro instrucciones: LD r7, (r8) -&gt; MUL r13, r7, r11 -&gt; ST (r9), r13 -&gt; ADD r13, r2, rl

La dependencia entre ST y ADD es una dependencia de nombre (WAR).

7.3. La cadena más larga es de cuatro instrucciones, pero una de las dependencias es WAR (ST (r9), r13 y ADD r13, r2, rl). Las instrucciones con dependencia WAR pueden emitirse en el mismo ciclo. Por lo tanto, la LD se emite en el primer ciclo, la MUL en el segundo, y tanto la ST como la ADD pueden emitirse en el tercero. El tiempo de emisión total es de 3 ciclos .

- 7.4. La secuencia de emisión tardaría 6 ciclos:
- Ciclo 1: LD r1, (r2) y SUB r4, r5, r6
- Ciclo 2: ADD r3, r1, r7 (depende de LD, debe esperar) · Ciclo 3: MUL r8, r3, r3 (depende de ADD) y ST (r11), r4 · Ciclo 4: ST (r12), r8 (depende de MUL) y ADD r15, r14, r13 · Ciclo 5: SUB r10, r15, r10 (depende de ADD)
- Ciclo 6: ST (r9), r10 (depende de SUB)
- 7.5. La secuencia de emisión tardaría 8 ciclos:
- Ciclo 1: ADD r1, r2, r3 , SUB r5, r4, r5 , LD r4, (r7)
- Ciclo 2: (Nada, esperando la latencia de 2 ciclos de LD)
- Ciclo 3: MUL r4, r4, r4 (depende de LD)
- Ciclo 4: ST (r7), r4 , LD r9, (r10) , LD r11, (r12)
- Ciclo 5: (Nada, esperando la latencia de 2 ciclos de LD)

---

## Página 11

- Ciclo 6: ADD r11, r11, r12
- Ciclo 7: MUL r11, r11, r11
- Ciclo 8: ST (r12), r11
- 7.6. La latencia del pipeline es de 6 ciclos. La secuencia tarda 9 ciclos en emitirse. El tiempo total de ejecución es: 6 (latencia pipeline) + 9 (tiempo de emisión) - 1 = 14 ciclos.

La planificación de emisión es:

- Ciclo 1: LD r4, (r5) , LD r7, (r8)
- Ciclo 2-3: (Nada, esperando latencia de 3 ciclos de LD)
- Ciclo 4: ADD r9, r4, r7 , LD r10, (r11)
- Ciclo 5: MUL r12, r13, r14 , SUB r2, r3, r1
- Ciclo 6: (Nada, esperando latencia de 2 ciclos de SUB)
- Ciclo 7: ST (r2), r15 , MUL r21, r4, r7
- Ciclo 8: ST (r22), r23
- Ciclo 9: ST (r24), r21
- 7.7. Con unidades de ejecución restringidas (una para memoria, una para nomemoria), el programa tardaría 11 ciclos en emitirse. Las dos LD iniciales no pueden emitirse juntas y deben ocupar ciclos separados.
- 7.8. El procesador fuera de orden puede adelantar las instrucciones independientes. La secuencia tardaría 5 ciclos en emitirse.
- 7.9. La secuencia tardaría 6 ciclos en emitirse. El ordenamiento "codicioso" emite las instrucciones más tempranas primero, incluso si otro ordenamiento fuera ligeramente mejor.

- Ciclo 1: LD r1, (r2) , SUB r4, r5, r6

- Ciclo 2: ADD r3, r1, r7 ,

```
ST (r11), r4
```

- Ciclo 3: MUL r8, r3, r3 , ADD r15, r14, r13

- Ciclo 4: ST (r12), r8 , SUB r10, r15, r10

- Ciclo 5: ST (r9), r10

---

## Página 12

7.10. La secuencia tardaría 6 ciclos en emitirse. El procesador fuera de orden puede reordenar las instrucciones para llenar los huecos causados por las latencias de las cargas.

7.11. Con unidades de ejecución restringidas, la secuencia tardaría 8 ciclos en emitirse, ya que las operaciones de memoria y no memoria no pueden agruparse libremente.

7.12. El código utiliza 15 registros arquitectónicos. Hay tres dependencias WAR (ADD/SUB en r4 , MUL/ASH en r8 , SUB/DIV en r12). No hay dependencias WAW. Por lo tanto, se necesitan 15 + 3 = 18 registros de hardware para romper todas las dependencias de nombre.

7.13. El código transformado sería:

Code snippet

LD hw1, (hw2) ADD hw3, hw4, hw1 SUB hw16, hw5, hw6 MUL hw7, hw16, hw8 ASH hw17, hw9, hw10 SUB hw11, hw17, hw12 DIV hw18, hw13, hw14 ST (hw15), hw18 (Los números de registro de hardware hw16 , hw17 ,

hw18 son arbitrarios y se asignan para eliminar las dependencias de nombre).

## 7.14.

- Sin renombramiento: La secuencia tarda 5 ciclos en emitirse. Las instrucciones con dependencias WAR pueden emitirse en el mismo ciclo pero no fuera de orden.
- Con renombramiento: La secuencia puede emitirse en 2 ciclos, ya que las dependencias de nombre se eliminan y el procesador puede reordenar agresivamente las instrucciones.

7.15. La secuencia de código se puede planificar en 5 instrucciones VLIW. Un ejemplo de planificación correcta es:

---

## Página 13

- Instrucción 1: SUB r4, r5, r5 , LD r4, (r7) , LD r9, (r10) , LD r11, (r12)
- Instrucción 2: ADD r1, r2, r3 , NOP , NOP , NOP
- Instrucción 3: MUL r4, r4, r4 , ADD r11, r11, r12 , NOP , NOP
- Instrucción 4: ST (r7), r4 , MUL r11, r11, r11 , NOP , NOP
- Instrucción 5: ST (r12), r11 , NOP , NOP , NOP

7.16. Esta secuencia puede planificarse en 4 instrucciones VLIW. El compilador aprovecha que los valores antiguos de los registros están disponibles durante la latencia de las instrucciones de carga para planificar las operaciones aritméticas en paralelo con las cargas que sobrescribirán sus operandos.

7.17. El loop unrolling mejora el rendimiento por tres razones principales:

1. Aumenta el número de instrucciones entre las ramas del bucle, dando al planificador más instrucciones con las que trabajar.
2. Si las iteraciones originales son independientes, crea múltiples flujos de instrucciones que pueden ejecutarse en paralelo.
3. Reduce la sobrecarga del bucle al ejecutar menos instrucciones de salto condicional.

7.18. La solución implica crear un preámbulo para calcular los punteros para las 4 iteraciones desenrolladas. Luego, el cuerpo del nuevo bucle contiene las operaciones de 4 iteraciones originales (4 cargas, 4 sumas, 4 divisiones, 4 almacenamientos). Finalmente, los punteros se incrementan en 16 bytes (4 iteraciones * 4 bytes) en lugar de 4.

## 7.19.

- Bucle Original: La planificación óptima requiere 10 instrucciones VLIW por iteración.
- Bucle Desenrrollado: La planificación del cuerpo del bucle desenrollado requiere 12 instrucciones VLIW .

Al desenrollar el bucle, se logra hacer 4 veces más trabajo por cada iteración del nuevo bucle con solo un aumento del 20% en el tiempo de ejecución por iteración, lo que representa una mejora significativa en el rendimiento general.

---

## Página 14

_(página gráfica: sin texto extraíble)_
