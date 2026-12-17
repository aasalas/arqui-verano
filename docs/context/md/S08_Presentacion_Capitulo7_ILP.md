<!-- Fuente: docs/context/presentaciones/Semana_8/Presentacion_Capitulo7_ILP.pdf | Docling, ocr=True -->
# Presentacion_Capitulo7_ILP

## Página 1

## Una Introducción a las Arquitecturas Paralelas

Basado en la Taxonomía de Flynn y el Capítulo 7 de Schaum's Outline of Computer Architecture

---

## Página 2

## Taxonomía de Flynn

## Clasifica las arquitecturas de computadoras según el número de flujos de instrucciones y datos:

- – SISD (Single Instruction, Single Data): Un solo procesador ejecuta un único flujo de instrucciones sobre datos almacenados en una única memoria. Ej: CPU de un solo núcleo tradicional.
- – SIMD (Single Instruction, Multiple Data): Una única instrucción opera sobre múltiples flujos de datos simultáneamente. Ej: Procesadores vectoriales y GPUs.
- – MISD (Multiple Instruction, Single Data): Múltiples instrucciones operan sobre un único flujo de datos. Es un modelo raro en la práctica. Ej: Arreglos sistólicos.
- – MIMD (Multiple Instruction, Multiple Data): Múltiples procesadores ejecutan diferentes instrucciones sobre diferentes datos de forma asíncrona. Ej: CPUs multinúcleo y sistemas distribuidos.

---

## Página 3

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 4

## Capítulo 7: Paralelismo a Nivel de Instrucción (ILP)

Técnicas para ejecutar instrucciones independientes al mismo tiempo.

---

## Página 5

## ¿Qué es el Paralelismo a Nivel de Instrucción (ILP)?

- Concepto Fundamental
- – ILP explota el hecho de que muchas instrucciones en un programa secuencial son independientes de las que las preceden inmediatamente.
- – Los procesadores con ILP pueden ejecutar estas instrucciones independientes en paralelo, reduciendo el tiempo de ejecución total.
- – Se logra mediante el uso de múltiples unidades de ejecución que operan simultáneamente.

---

## Página 6

Fig. 7-1. Instruction-level parallel processor.

<!-- figura -->

---

## Página 7

Fig. 7-2.  Instruction-level parallelism example.

<!-- figura -->

---

## Página 8

## Limitaciones del ILP

- Factores que Restringen el Paralelismo
- – Dependencias de Datos (RAW): Una instrucción necesita el resultado de una anterior. Limitan fundamentalmente el paralelismo disponible.
- – Dependencias de Nombre (WAR y WAW): Ocurren por la reutilización de registros debido al número finito de estos. Limitan el reordenamiento de instrucciones.
- – Ramas (Saltos): El procesador no sabe qué instrucciones ejecutar después de una rama hasta que esta se resuelve, lo que causa detenciones.
- – Limitaciones de Hardware: El número y tipo de unidades de ejecución restringe cuántas y qué tipo de instrucciones pueden ejecutarse en paralelo.

---

## Página 9

## EXAMPLE

Consider the following program fragment :

```
ADD rl，r2,r3 LDr4,(r5) SUB r7,rl,r9 MUL r5，r4，r4 SUB rl, rl2， r10 ST(rl3),r14 OR r15, r14, r12
```

How long would this program take to issue on a processor that allows two instructions to be executed simultaneously? How about on a processor that allows four instructions to be executed simultaneously? Assume that the s     ss   s dependencies, that all instructions have latencies of one cycle, and that all of the processor's execution units can execute any of the instructions in the fragment.

---

## Página 10

## Procesadores Superescalares

- Extracción de Paralelismo por Hardware
- – Dependen del hardware para encontrar y ejecutar instrucciones paralelas desde programas secuenciales.
- – La lógica de emisión de instrucciones examina una "ventana" de instrucciones para determinar cuáles pueden ejecutarse simultáneamente en cada ciclo.
- – Su mayor ventaja es la compatibilidad: pueden ejecutar programas compilados para procesadores secuenciales y aun así obtener mejoras de rendimiento.

---

## Página 11

## Ejecución: En Orden vs. Fuera de Orden

- En Orden (In-Order)
- – Las instrucciones se ejecutan en el orden en que aparecen en el programa. Una dependencia puede detener a todas las instrucciones posteriores.
- Fuera de Orden (Out-of-Order)
- – Permite ejecutar instrucciones en cualquier orden que no viole las dependencias de datos.
- – Ofrece un rendimiento mucho mejor, ya que las instrucciones independientes pueden "adelantarse" a las que están detenidas.
- – Requiere hardware mucho más complejo, incluyendo ventanas de instrucción más grandes y lógica para manejar excepciones (retiro en orden).

---

## Página 12

## Renombramiento de Registros

- Eliminación de Dependencias Falsas
- – Es una técnica de hardware que reduce el impacto de las dependencias de nombre (WAR y WAW).
- – Mapea los registros arquitectónicos (visibles para el programador) a un conjunto más grande de registros físicos de hardware.
- – Cada vez que una instrucción escribe en un registro, se le asigna un nuevo registro físico, rompiendo así la dependencia con instrucciones anteriores que usaban el mismo registro arquitectónico.
- – Permite a los procesadores fuera de orden reordenar más instrucciones y explotar más paralelismo.

---

## Página 13

Fig. 7-3.Register renaming.

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 14

Fig. 7-4. Register renaming example

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 15

## EXAMPLE

On an out-of-order superscalar processor with 8 execution units, what is the execution time of the following sequence with and without register renaming if any execution unit can execute any instruction and the latency of all instructions is one cycle? Assume that the hardware register file contains enough registers to remap each destination register to a different hardware register and that the pipeline depth is 5 stages.

```
LD r7，(r8) MUL rl，r7，r2 SUB r7，r4,r5 ADD r9， r7， r8 LD r8，(r12) DIV r10， r8， r10
```

---

## Página 16

## Procesadores VLIW (Very Long Instruction Word)

- Paralelismo Explícito por Software
- – Dependen del compilador para encontrar y empaquetar múltiples operaciones independientes en una sola instrucción muy larga (VLIW).
- – Cada operación dentro de la VLIW se ejecuta en una unidad de ejecución específica en el mismo ciclo.
- – Ventajas: La lógica de emisión de instrucciones es mucho más simple que en los superescalares, permitiendo ciclos de reloj más rápidos.
- – Desventajas: Falta de compatibilidad de software. Un programa compilado para una máquina VLIW no funcionará correctamente en otra con diferente número de unidades de ejecución o latencias.

---

## Página 17

Fig. 7-5. VLIW instruction.

| Operation 1   | Operation 2   | Operation3   | Operation4   |
|---------------|---------------|--------------|--------------|

Fig. 7-6. VLIWprocessor.

<!-- figura -->

---

## Página 18

## EXAMPLE

Showhowa compilerwould schedulethefollowingsequenceofoperations for execution on aVLiW processor with 3 executionunits.Assume that all operationshavea latencyof twocycles,and that anyexecutionunitcanexecute any operation.

```
ADD rl， r2，r3 SUB r16,r14.r7 LD r2，(r4) LD r14, (r15) MUL r5， rl， r9 ADDr9,r10,r11 SUBr12.r2，r14
```

---

## Página 19

## Técnicas de Compilación: Loop Unrolling

- Aumento del Paralelismo en Bucles
- – Transforma un bucle con N iteraciones en un bucle con N/M iteraciones, donde cada nueva iteración realiza el trabajo de M iteraciones originales.

## – Beneficios:

- Aumenta el número de instrucciones entre ramas, dando más oportunidades para encontrar paralelismo.
- Crea múltiples cadenas de instrucciones dependientes que pueden ejecutarse en paralelo si las iteraciones originales eran independientes.
- Reduce la sobrecarga del bucle (menos saltos condicionales).

---

## Página 20

```
Original Loop Unrolled Loop for（i=0；i<100;i++){ for（i=0；i<100;i+=2）{ a[i]=b[i]+c[i]; a[i]=b[i]+c[i]; a[i+1]=b[i+1]+c[i+1]
```

Fig. 7-8. C-language loop unrolling example.

## Unrolled Loop

```
for(i=0;i<100；i+=8){ a[i]=b[i]+c[i]; [1+！]+[1+1]q=[1+！] Original Loop a[i+2]=b[i+2]+c[i+2]; for（i=0;i<100;i++){ a[i+3]=b[i+3]+c[i+3] a[i]=b[i]+c[i]; a[i+4]=b[i+4]+c[i+4]; [s+!]+[s+！]q=[s+!] [9+！]+[9+！]q=[9+！] a[i+7]=b[i+7]+c[i+7] for（i=（（100/8)x8);i<100;i++){ a[i]=b[i]+c[i];
```

Fig. 7-10.Uneven loop unrolling.

---

## Página 21

## Software pipelining

_(página gráfica: sin texto extraíble)_

---

## Página 22

## Resumen y Conclusiones

- El ILP es clave para mejorar el rendimiento ejecutando instrucciones independientes simultáneamente.
- – Limitado por dependencias de datos, de nombre y ramas.

## · Arquitecturas Principales:

- – Superescalar: El hardware encuentra paralelismo. La ejecución fuera de orden y el renombramiento de registros son cruciales para el rendimiento.
- – VLIW: El compilador planifica el paralelismo explícitamente. Más simple y rápido, pero con problemas de compatibilidad.
- Los compiladores son fundamentales en ambas arquitecturas para maximizar el rendimiento mediante optimizaciones como el 'loop unrolling'.
