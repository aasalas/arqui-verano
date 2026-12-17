<!-- Fuente: docs/context/presentaciones/Semana_15/Practica_Arquitectura_Computadoras.html | Docling, ocr=True -->
# Practica_Arquitectura_Computadoras

# Práctica integral: del ISA a los multiprocesadores

90 ejercicios con solución paso a paso basados en las notas de clase (introducción, ISA y ensambladores), los capítulos 6 a 12 del libro de arquitectura de computadoras (Schaum) y el capítulo 2 del libro de sistemas operativos (Schaum, administración de procesos). Intente cada ejercicio antes de abrir su solución.

**90** ejercicios **26** teóricos **64** prácticos Dificultad: ●○○ básica · ●●○ media · ●●● avanzada

[**A**](#sec-A) [Introducción, ISA y ensambladores](#sec-A) [*Notas de clase («main») · ej. 1-12*](#sec-A) [**B**](#sec-B) [Segmentación (pipelining)](#sec-B) [*Arquitectura · cap. 6 · ej. 13-23*](#sec-B) [**C**](#sec-C) [Paralelismo a nivel de instrucción](#sec-C) [*Arquitectura · cap. 7 · ej. 24-33*](#sec-C) [**D**](#sec-D) [Sistemas de memoria](#sec-D) [*Arquitectura · cap. 8 · ej. 34-42*](#sec-D) [**E**](#sec-E) [Memorias caché](#sec-E) [*Arquitectura · cap. 9 · ej. 43-54*](#sec-E) [**F**](#sec-F) [Memoria virtual](#sec-F) [*Arquitectura · cap. 10 · ej. 55-64*](#sec-F) [**G**](#sec-G) [Entrada/Salida](#sec-G) [*Arquitectura · cap. 11 · ej. 65-72*](#sec-G) [**H**](#sec-H) [Multiprocesadores](#sec-H) [*Arquitectura · cap. 12 · ej. 73-80*](#sec-H) [**I**](#sec-I) [Administración de procesos](#sec-I) [*Sistemas Operativos · cap. 2 · ej. 81-90*](#sec-I)

Todas

A

B

C

D

E

F

G

H

I

Todos

Teóricos

Prácticos

90 visibles

Mostrar soluciones

Tema

A

## Introducción, ISA y ensambladores

Notas de clase («main») · ejercicios 1-12

1 Teórico Notas de clase §1.6.3

Explique la diferencia entre **arquitectura** y **micro-arquitectura (organización)** de una computadora. Dé dos ejemplos de cada una y explique por qué un procesador Intel y uno AMD pueden ejecutar el mismo binario y aun así tener rendimientos muy distintos.

Solución paso a paso

1. **Arquitectura (ISA):** son los atributos visibles para el programador, que afectan directamente cómo se ejecutan los programas: conjunto de instrucciones, códigos de operación, registros, efecto de cada instrucción sobre registros y memoria, modos de direccionamiento. Ejemplos: x86, RISC-V, ARM, MIPS, OpenRISC.
2. **Micro-arquitectura:** características de hardware que influyen en el rendimiento pero *no* son visibles al programador: profundidad del *pipeline* , tamaño de cachés, implementación del sumador de la ALU, protocolos internos de buses, frecuencia de reloj. Ejemplos: generaciones sucesivas de x86 (p. ej. dos núcleos de Intel de distinta generación), o un núcleo Intel frente a uno AMD contemporáneo.
3. **Mismo binario, distinto rendimiento:** como ambos implementan la misma ISA x86, el código máquina es válido en los dos. Pero cada fabricante implementa la ISA con una micro-arquitectura distinta (número de etapas, ancho superescalar, cachés, predictor de saltos, frecuencia, consumo), lo que cambia el tiempo de ejecución, la potencia y la temperatura sin cambiar el resultado del programa.

2 Práctico Notas de clase §1.2, Tabla 1

Considere la máquina de Turing de la Tabla 1 de las notas (estados Q={A,B,C,H}, alfabeto Γ={0,1,K}, blanco K, estado inicial A, parada H):

| Estado   | Lee   |   Escribe | Mueve   | Siguiente   |
|----------|-------|-----------|---------|-------------|
| A        | 0     |         0 | D       | A           |
| A        | 1     |         1 | D       | A           |
| A        | K     |         0 | D       | B           |
| B        | 0/1/K |         0 | D       | C           |
| C        | 0/1/K |         1 | D       | H           |

a) Simule la máquina para la cinta inicial `1 0 1 K K K ...` con la cabeza sobre el primer símbolo. b) ¿Qué número representa la cinta al final? c) ¿Cuántas transiciones realiza para una entrada de *n* bits?

Solución paso a paso

1. **Simulación** (la cabeza avanza una celda a la derecha en cada paso): `Paso Estado Lee Escribe Cinta resultante 1 A 1 1 1 0 1 K K K → A 2 A 0 0 1 0 1 K K K → A 3 A 1 1 1 0 1 K K K → A 4 A K 0 1 0 1 0 K K → B 5 B K 0 1 0 1 0 0 K → C 6 C K 1 1 0 1 0 0 1 → H (parada)`
2. **Resultado:** la cinta contiene `101001` ₂ = 41. La entrada era 101₂ = 5, y 8·5 + 1 = 41 ✓. Añadir tres dígitos a la derecha equivale a desplazar 3 posiciones a la izquierda (×8), y el último 1 suma 1.
3. **Número de transiciones:** el estado A recorre los *n* bits (n transiciones), luego hay una transición en A al encontrar K, una en B y una en C: **n + 3** transiciones.

3 Teórico Notas de clase §1.2, §1.4, §1.5

a) ¿Qué significa que un lenguaje o conjunto de instrucciones sea **Turing-completo** ? ¿Por qué se dice que casi todos los lenguajes lo son "si se ignoran las limitaciones de memoria"? b) Describa qué ocurre desde que se enciende la computadora hasta que el sistema operativo toma el control (BIOS/UEFI). c) Enumere cuatro funciones del sistema operativo.

Solución paso a paso

1. **Turing-completo:** capaz de simular una máquina de Turing; por tanto puede expresar cualquier cómputo que una computadora pueda realizar. La máquina de Turing supone una cinta *infinita* ; las computadoras reales tienen memoria finita, por eso la equivalencia es válida solo si se ignora ese límite.
2. **Arranque:** al encender, el procesador salta a una dirección por defecto donde está la primera instrucción, que lleva a ejecutar el BIOS (o su reemplazo moderno UEFI). Este inicializa y prueba el hardware básico de la tarjeta madre y carga un gestor de arranque o el sistema operativo desde almacenamiento masivo. Luego el SO usa sus propios controladores ( *drivers* ) y ya no depende del BIOS. UEFI añade ventajas como mayor capacidad de manejo de memoria, pero cumple la misma función.
3. **Funciones del SO** (cualesquiera cuatro): administración de recursos (hilos, tiempo de CPU, memoria), apoyo a la creación de programas (editores, depuradores), ejecución de programas (carga en memoria, inicialización de E/S), acceso a E/S abstrayendo protocolos de cada dispositivo, acceso controlado a archivos, detección y manejo de errores, medición de rendimiento.

4 Práctico Notas de clase §1.6.1

Un estudiante compila `prog.c` (que usa `sqrt()` de la biblioteca matemática) con los siguientes comandos de gcc:

```
gcc -E prog.c -o prog.i
gcc -S prog.i -o prog.s
gcc -c prog.s -o prog.o
gcc prog.o -lm -o prog
```

a) Asocie cada comando con una de las cuatro etapas de compilación y describa el contenido del archivo generado. b) ¿En qué etapa se detecta cada error?: (i) `fatal error: miheader.h: No such file` ; (ii) falta un punto y coma; (iii) `undefined reference to 'sqrt'` (se olvidó `-lm` ). c) ¿Qué diferencia habría si `libm` se enlaza estática o dinámicamente?

Solución paso a paso

1. **Etapas:**
    - `-E` → **pre-procesamiento** : `prog.i` es C "plano": directivas `#include` / `#define` expandidas, comentarios eliminados, líneas continuadas unidas.
    - `-S` → **compilación** : `prog.s` es lenguaje ensamblador legible, específico de la arquitectura destino.
    - `-c` → **ensamblaje (montaje)** : `prog.o` es código objeto binario (instrucciones de máquina) con referencias externas aún sin resolver.
    - sin opción → **enlace (linking)** : `prog` es el ejecutable final, con las referencias a bibliotecas resueltas.
2. **Errores:** (i) pre-procesador (no encuentra el archivo del `#include` ); (ii) compilación (error de sintaxis al traducir C a ensamblador); (iii) enlace (el *linker* no encuentra el código de `sqrt` ).
3. **Estática vs dinámica:** con biblioteca estática el código de `sqrt` se copia dentro del ejecutable (más grande, autónomo). Con biblioteca dinámica el ejecutable solo guarda una referencia; la biblioteca se carga en memoria principal y es compartida por todos los programas que la usan.

5 Teórico Notas de clase §1.5.1, §1.6.2

a) Explique la diferencia entre una **ABI** y una **API** , y dé un ejemplo de cada una. b) Compare la ejecución de un programa compilado con la de uno interpretado. ¿Por qué el intérprete facilita la portabilidad? ¿Es el intérprete un programa compilado o interpretado?

Solución paso a paso

1. **ABI** (interfaz binaria de aplicación): define cómo se accede a datos y rutinas *a nivel de código máquina* entre dos módulos (p. ej. SO y programa); incluye la convención de llamadas (qué registros o pila llevan argumentos y retorno). Ejemplo: convenciones de llamada x86.
2. **API** : define ese acceso a nivel de *código fuente* , de alto nivel y relativamente independiente del hardware (rutinas, estructuras, clases, variables). Ejemplos: POSIX, API de Windows.
3. **Compilado:** se traduce de antemano todo el programa a código máquina; luego el SO carga la dirección inicial en el PC y la CPU lo ejecuta directamente. **Interpretado:** un intérprete lee cada enunciado y lo ejecuta como una secuencia de subrutinas ya compiladas.
4. **Portabilidad:** el programa interpretado no depende de la ISA ni del SO; es el intérprete, instalado en cada plataforma, quien garantiza la ejecución correcta. El intérprete es, en sí mismo, un programa **compilado** .

6 Teórico Notas de clase §2.1, §2.2

a) Resuma los argumentos principales a favor de las arquitecturas CISC y RISC. b) ¿Qué significa que RISC sea una arquitectura de *carga-almacenamiento* ? c) Explique cómo el **micro-código** permite ver la diferencia CISC/RISC como "secciones de micro-código más largas", y qué ventaja da el micro-código para corregir errores.

Solución paso a paso

1. **CISC:** requiere menos instrucciones por programa y el código ocupa menos memoria. **RISC:** instrucciones simples que permiten frecuencias de reloj más altas, de modo que pueden ejecutar más instrucciones por unidad de tiempo; si eso compensa el mayor número de instrucciones, el RISC gana.
2. **Carga-almacenamiento:** solo las instrucciones `load` / `store` acceden a memoria; las aritméticas operan solo con registros. En CISC una sola instrucción (p. ej. `ADD (r1),(r2),(r3)` ) puede leer y escribir memoria.
3. **Micro-código:** la unidad de control es una máquina de estados micro-programada; cada instrucción decodificada dispara una secuencia de micro-instrucciones. Una instrucción CISC compleja se ejecuta como una secuencia larga de micro-código, equivalente a varias instrucciones RISC simples. Como el control está "programado", se pueden aplicar **parches** al micro-código para corregir errores sin cambiar el hardware.
4. **Convergencia:** RISC ha incorporado algunas instrucciones complejas útiles y CISC ha descartado las poco usadas; hoy es difícil distinguirlas solo por rendimiento.

7 Práctico Notas de clase §2.1; Carter §5 (RISC vs CISC)

Reescriba el siguiente fragmento CISC para un procesador RISC de carga-almacenamiento que solo permite direccionamiento por registro en instrucciones aritméticas (dispone de registros temporales r10...r20):

```
ADD (r1), (r2), (r3)
SUB (r7), (r1), r8
```

Compare el número de instrucciones y de accesos a memoria de datos en ambas versiones.

Solución paso a paso

1. **Identificar referencias a memoria:** la primera instrucción lee M[r2] y M[r3] y escribe M[r1]; la segunda lee M[r1] y escribe M[r7].
2. **Sustituir cada referencia por load/store explícito:** `LD r10, (r2) LD r11, (r3) ADD r12, r10, r11 ST (r1), r12 LD r13, (r1) ; podría omitirse: el valor ya está en r12 SUB r14, r13, r8 ST (r7), r14`
3. **Optimización:** como M[r1] acaba de escribirse con r12, se reemplaza `LD r13,(r1)` y se usa `SUB r14, r12, r8` → 6 instrucciones.
4. **Comparación:** CISC: 2 instrucciones, 5 accesos a datos. RISC: 6 instrucciones (versión optimizada) y 4 accesos a datos (LD, LD, ST, ST), porque se evitó releer M[r1]. El RISC necesita más instrucciones, pero cada una es simple y el hardware puede tener un ciclo más corto.

8 Práctico Notas de clase §2.3, Figura 4

Escriba el código para `C = A + B` (A, B y C en memoria) en las cuatro clases de máquina: **pila** , **acumulador** , **registro-memoria** y **carga-almacenamiento** . Indique para cada una cuáles operandos son implícitos y cuántas instrucciones se necesitan.

Solución paso a paso

1. **Pila** (operandos implícitos: la cima de la pila): `PUSH A PUSH B ADD ; saca dos, apila A+B POP C` 4 instrucciones.
2. **Acumulador** (un operando implícito: el acumulador; el otro explícito): `LOAD A ; ACC ← A ADD B ; ACC ← ACC + B STORE C` 3 instrucciones.
3. **Registro-memoria** (todos explícitos; un operando puede estar en memoria): `LOAD R1, A ADD R3, R1, B STORE R3, C` 3 instrucciones.
4. **Carga-almacenamiento** (todos explícitos; solo LOAD/STORE tocan memoria): `LOAD R1, A LOAD R2, B ADD R3, R1, R2 STORE R3, C` 4 instrucciones, pero A y B quedan en registros para reutilizarse.

9 Práctico Notas de clase §2.3.1, Figura 5

En una máquina de pila, `SUB` y `DIV` sacan la cima (t) y el siguiente (n) y apilan `n − t` o `n / t` . a) Escriba el programa que evalúa `R = (a + b·c) / (a + d·c − e)` , mostrando el contenido de la pila tras cada instrucción. b) ¿Cuántos `PUSH` desde memoria se requieren y qué variables se cargan más de una vez? c) ¿Qué desventaja ilustra esto?

Solución paso a paso

1. **Ordenar en notación postfija:** `a b c * + a d c * + e - /` .
2. **Programa y pila** (cima a la derecha): `PUSH a [a] PUSH b [a b] PUSH c [a b c] MUL [a bc] ADD [a+bc] PUSH a [a+bc a] PUSH d [a+bc a d] PUSH c [a+bc a d c] MUL [a+bc a dc] ADD [a+bc a+dc] PUSH e [a+bc a+dc e] SUB [a+bc a+dc−e] DIV [(a+bc)/(a+dc−e)] POP R []`
3. **Conteo:** 7 PUSH desde memoria (a, b, c, a, d, c, e); **a** y **c** se cargan dos veces.
4. **Desventaja:** los operandos quedan "escondidos" en la pila y no pueden reutilizarse; hay que volver a traerlos de memoria, lo que aumenta el tráfico memoria-procesador, el consumo de potencia y el retardo. Además el orden de evaluación es rígido.

10 Práctico Notas de clase §2.3.2

Para `X = (A·B) − (B·C) − (A·D)` : a) escriba el código para una máquina de carga-almacenamiento; b) escriba el código para una máquina de pila; c) compare número de instrucciones y de accesos a memoria de datos, y explique la ventaja de los registros respecto al orden de las multiplicaciones.

Solución paso a paso

1. **Carga-almacenamiento:** `LD R1, A LD R2, B LD R3, C LD R4, D MUL R5, R1, R2 ; A·B MUL R6, R2, R3 ; B·C MUL R7, R1, R4 ; A·D SUB R5, R5, R6 SUB R5, R5, R7 ST R5, X` 10 instrucciones, 5 accesos a datos (4 LD + 1 ST).
2. **Pila:** `PUSH A; PUSH B; MUL PUSH B; PUSH C; MUL; SUB PUSH A; PUSH D; MUL; SUB POP X` 12 instrucciones, 7 accesos a datos (6 PUSH + 1 POP).
3. **Ventaja de registros:** A y B se cargan una sola vez y se reutilizan; además, las tres multiplicaciones son independientes y pueden hacerse en *cualquier orden* , lo cual el compilador puede aprovechar según la ubicación de operandos o las características del *pipeline* . En la pila el orden está impuesto.

11 Práctico Notas de clase §3.1

Un procesador tiene R1 = 0x200, R2 = 0x10, PC = 0x1000 y la memoria: M[0x100] = 0x300, M[0x200] = 0x50, M[0x210] = 0x77, M[0x300] = 0x99, M[0x1008] = 0x42. Una instrucción `LOAD R5, ...` usa el campo de dirección/valor indicado. Determine el valor cargado en R5 para cada modo:

a) inmediato #0x100; b) directo 0x100; c) indirecto [0x100]; d) por registro R1; e) registro indirecto (R1); f) desplazamiento con registro base 0x10(R1); g) relativo al PC con desplazamiento +8; h) indexado con base 0x200 en la instrucción e índice en R2.

Solución paso a paso

1. **Inmediato:** el operando está en la instrucción → R5 = **0x100** (sin acceso a memoria).
2. **Directo:** dirección efectiva = 0x100 → R5 = M[0x100] = **0x300** .
3. **Indirecto:** M[0x100] = 0x300 es un puntero → R5 = M[0x300] = **0x99** (dos accesos a memoria: lento).
4. **Registro:** R5 = R1 = **0x200** (sin memoria).
5. **Registro indirecto:** R1 contiene la dirección → R5 = M[0x200] = **0x50** .
6. **Desplazamiento (registro base):** DE = R1 + 0x10 = 0x210 → R5 = **0x77** .
7. **Relativo al PC:** DE = PC + 8 = 0x1008 → R5 = **0x42** .
8. **Indexado:** DE = base de la instrucción + índice = 0x200 + R2 = 0x210 → R5 = **0x77** . Con auto-indexado, el hardware además incrementaría R2 en el mismo ciclo (útil en recorridos de arreglos).

12 Práctico Notas de clase §3, Figura 6

Las instrucciones RV32I usan los formatos R, I, S, B, U y J. a) Indique el formato de: `add` , `lw` , `sw` , `beq` , `lui` , `jal` , `addi` . b) Codifique en binario y hexadecimal `add x5, x6, x7` (R: funct7 | rs2 | rs1 | funct3 | rd | opcode; funct7 = 0000000, funct3 = 000, opcode = 0110011). c) ¿Qué cambia para `sub x5, x6, x7` (funct7 = 0100000)? d) Codifique `addi x1, x0, 10` (I: imm[11:0] | rs1 | funct3 | rd | opcode, opcode = 0010011).

Solución paso a paso

1. **Formatos:** add → R; lw → I (cargas); sw → S; beq → B; lui → U; jal → J; addi → I.
2. **add x5,x6,x7** : funct7 = 0000000, rs2 = 7 = 00111, rs1 = 6 = 00110, funct3 = 000, rd = 5 = 00101, opcode = 0110011. `0000000 00111 00110 000 00101 0110011 = 0000 0000 0111 0011 0000 0010 1011 0011 = 0x007302B3`
3. **sub:** solo cambia funct7 a 0100000 (bit 30 = 1) → **0x407302B3** .
4. **addi x1,x0,10** : imm = 0000 0000 1010, rs1 = 00000, funct3 = 000, rd = 00001, opcode = 0010011. `000000001010 00000 000 00001 0010011 = 0x00A00093`
5. **Observación:** la longitud fija (32 bits) y los campos rs1/rs2/rd en la misma posición simplifican la decodificación, a diferencia de x86, de longitud variable.

B

## Segmentación (pipelining)

Arquitectura · cap. 6 · ejercicios 13-23

13 Teórico Carter cap. 6 §6.2-6.3

¿Por qué la segmentación ( *pipelining* ) mejora el rendimiento de un procesador? ¿Mejora la **latencia** de una instrucción individual o el **throughput** ? Explique el papel de los *latches* de pipeline y por qué el beneficio disminuye al aumentar mucho el número de etapas.

Solución paso a paso

1. La segmentación divide el camino de datos en etapas separadas por *latches* ; mientras una instrucción se ejecuta, la siguiente lee registros, otra se decodifica, etc. Se solapan varias instrucciones.
2. Mejora el **throughput** (instrucciones completadas por unidad de tiempo): idealmente 1 instrucción por ciclo, con un ciclo más corto.
3. No mejora la latencia: la *empeora* , porque cada instrucción debe atravesar todas las etapas y cada una suma el retardo del *latch* : latencia = n\_etapas × t\_ciclo.
4. Con muchas etapas, el retardo del *latch* se vuelve una fracción importante del ciclo (t\_ciclo = T/n + t\_latch → t\_latch cuando n crece), además de aumentar los riesgos y el costo de los saltos, por lo que el beneficio marginal cae.

14 Práctico Carter cap. 6 §6.3.1-6.3.2

Un procesador no segmentado tiene un tiempo de ciclo de 30 ns. Se divide en 6 etapas de igual latencia con *latches* de 1 ns. Calcule: a) el tiempo de ciclo; b) la latencia del pipeline; c) el throughput ideal y su mejora respecto al procesador original.

Solución paso a paso

1. **Ciclo:** t = T/n + t\_latch = 30/6 + 1 = **6 ns** .
2. **Latencia:** n × t = 6 × 6 = **36 ns** (20 % más que los 30 ns originales).
3. **Throughput ideal:** 1 / 6 ns ≈ **1.67 × 10⁸ instr/s** . Original: 1/30 ns ≈ 3.33 × 10⁷ instr/s. Mejora = 30/6 = **5×** (no 6×, por el *latch* ).

15 Práctico Carter cap. 6 §6.3.1

Un procesador no segmentado de 30 ns se divide en 5 etapas con latencias 4, 8, 5, 6 y 7 ns; los *latches* tardan 0.5 ns. a) ¿Cuál es el tiempo de ciclo y la latencia? b) ¿Cuál es la mejora en throughput? c) ¿Qué mejora se obtendría si las etapas estuvieran perfectamente balanceadas?

Solución paso a paso

1. **Ciclo:** lo fija la etapa más lenta: 8 + 0.5 = **8.5 ns** .
2. **Latencia:** 5 × 8.5 = **42.5 ns** .
3. **Mejora:** throughput = 1/8.5 ns ≈ 117.6 M instr/s frente a 33.3 M instr/s → 30/8.5 ≈ **3.53×** .
4. **Balanceado:** 30/5 + 0.5 = 6.5 ns → 30/6.5 ≈ **4.62×** . El desbalance cuesta casi un 25 % del beneficio.

16 Práctico Carter cap. 6 §6.3

La lógica de un procesador no segmentado tiene 40 ns de retardo y cada *latch* añade 2 ns. Se desea un tiempo de ciclo ≤ 6 ns. a) ¿Cuántas etapas (iguales) se requieren como mínimo? b) ¿Cuál será la latencia del pipeline? c) ¿Por qué no es posible alcanzar un ciclo de 2 ns?

Solución paso a paso

1. **Planteo:** 40/n + 2 ≤ 6 → 40/n ≤ 4 → **n ≥ 10** etapas.
2. **Latencia:** con n = 10, t = 40/10 + 2 = 6 ns → 10 × 6 = **60 ns** (vs 40 ns sin segmentar).
3. **Límite:** t = 40/n + 2 &gt; 2 ns para cualquier n finito: el retardo del *latch* es una cota inferior del ciclo.

17 Práctico Carter cap. 6 §6.4

Identifique todas las dependencias (RAW, WAR, WAW, RAR) en el fragmento, indicando el registro y el par de instrucciones involucradas:

```
I1: ADD r1, r2, r3
I2: SUB r4, r1, r5
I3: MUL r2, r6, r7
I4: OR  r4, r8, r9
I5: AND r10, r1, r6
```

¿Cuáles pueden causar atascos en el pipeline en orden de 5 etapas del libro?

Solución paso a paso

1. **RAW** (dependencia verdadera): I1→I2 (r1); I1→I5 (r1).
2. **WAR** (antidependencia): I1 lee r2, I3 escribe r2.
3. **WAW** (dependencia de salida): I2 e I4 escriben r4.
4. **RAR:** I3 e I5 leen r6. RAR no impone ningún orden.
5. **Atascos:** en un pipeline en orden donde todas las instrucciones usan el mismo pipeline, solo los **RAW** causan atascos (I2 espera a I1; I5 ya no espera porque I1 terminó). WAR y WAW no causan problemas porque la escritura ocurre en la etapa *writeback* , siempre en orden y después de la lectura de registros de las anteriores.

18 Teórico Carter cap. 6 §6.4-6.4.2

a) Explique por qué WAR y WAW se llaman *dependencias de nombre* y bajo qué condiciones sí generan problemas. b) ¿Qué es el *branch delay* (riesgo de control) y dos formas de reducirlo? c) ¿Qué es un riesgo estructural? d) Describa el **scoreboard** de registros (bit de presencia).

Solución paso a paso

1. **Nombre:** ocurren solo porque hay un número finito de registros que deben reutilizarse; con registros infinitos, cada resultado iría a un registro distinto. Causan problemas si las instrucciones tienen latencias distintas (una corta puede terminar antes que una larga anterior) o en procesadores fuera de orden.
2. **Branch delay:** el procesador no sabe qué instrucción buscar hasta que el salto calcula la nueva dirección (en el pipeline del libro, en EX → 4 ciclos). Se reduce calculando el destino antes (p. ej. en lectura de registros → 3 ciclos) o con predicción de saltos.
3. **Estructural:** dos instrucciones necesitan el mismo recurso de hardware al mismo tiempo (p. ej. un solo puerto de memoria para instrucciones y datos).
4. **Scoreboard:** cada registro tiene un bit de presencia (lleno/vacío). Al entrar a lectura de registros, si todos los operandos están "llenos" se leen y se marca "vacío" el destino; si no, la instrucción espera e inserta burbujas en EX. En *writeback* el destino se marca "lleno".

19 Práctico Carter cap. 6 §6.5

En el pipeline de 5 etapas del libro (latencia de instrucción: 3 ciclos para no-saltos, 4 para saltos, sin forwarding), calcule el tiempo de ejecución en ciclos de:

```
ADD r1, r2, r3
LD  r4, (r1)
SUB r5, r6, r7
MUL r8, r4, r5
ST  (r9), r8
```

Solución paso a paso

1. **Fórmula:** T = latencia del pipeline + tiempo de emisión − 1. La latencia del pipeline es 5 ciclos.
2. **Ciclo de emisión** de cada instrucción (la siguiente se emite en el ciclo posterior a la anterior o cuando terminan las latencias de las que depende, lo que sea más tarde): `ADD n LD n+3 (RAW r1 con ADD: n+3) SUB n+4 (independiente; sigue a LD) MUL n+7 (RAW r4 con LD: n+3+3=n+6; r5 con SUB: n+4+3=n+7) ST n+10 (RAW r8 con MUL: n+7+3)`
3. **Tiempo de emisión:** de n a n+10 → 11 ciclos.
4. **Total:** 5 + 11 − 1 = **15 ciclos** .

20 Práctico Carter cap. 6 §6.5

Un pipeline de 7 etapas tiene latencia de 2 ciclos para no-saltos y 5 para saltos. Calcule el tiempo de ejecución si el salto **no** se toma:

```
SUB r1, r2, r3
BEQ r1, r0, etiq
ADD r4, r1, r5
MUL r6, r4, r4
OR  r7, r8, r9
```

Solución paso a paso

1. **Latencia del pipeline:** 7 ciclos.
2. **Emisión:** `SUB n BEQ n+2 (RAW r1, latencia 2) ADD n+7 (la instrucción tras un salto "depende" del salto: n+2+5) MUL n+9 (RAW r4 con ADD: n+7+2) OR n+10 (independiente; sigue a MUL)`
3. **Tiempo de emisión:** 11 ciclos → T = 7 + 11 − 1 = **17 ciclos** .

21 Práctico Carter cap. 6 §6.5

Con el pipeline de 5 etapas del libro (latencia 3, sin forwarding): a) calcule el tiempo de ejecución del fragmento; b) reordénelo (sin cambiar el resultado) para minimizar el tiempo y recalcule.

```
LD  r1, (r2)
ADD r3, r1, r4
LD  r5, (r6)
SUB r7, r5, r8
OR  r9, r10, r11
```

Solución paso a paso

1. **Original:** LD n; ADD n+3; LD n+4; SUB n+7; OR n+8 → emisión 9 ciclos → 5 + 9 − 1 = **13 ciclos** .
2. **Idea:** separar cada productor de su consumidor con instrucciones independientes. No hay dependencias WAR/WAW que lo impidan (todos los destinos son distintos y ninguno es leído antes).
3. **Reordenado:** `LD r1, (r2) n LD r5, (r6) n+1 OR r9, r10, r11 n+2 ADD r3, r1, r4 n+3 (r1 listo en n+3) SUB r7, r5, r8 n+4 (r5 listo en n+4)`
4. **Total:** emisión 5 ciclos → 5 + 5 − 1 = **9 ciclos** (mejora de 13/9 ≈ 1.44×). Esta planificación es tarea del compilador.

22 Práctico Carter cap. 6 §6.6

a) Explique qué es el **forwarding (bypassing)** y por qué no suele mejorar la latencia de los saltos. b) Recalcule el tiempo de ejecución del código del ejercicio 19 suponiendo forwarding completo en el pipeline de 5 etapas (latencia de no-saltos = 1 ciclo, una sola etapa de ejecución).

Solución paso a paso

1. **Forwarding:** el resultado de la etapa de ejecución se envía directamente a las instrucciones en etapas anteriores sin esperar a escribirlo en el banco de registros. La latencia de no-saltos pasa a ser igual al número de etapas de ejecución. Los saltos no escriben registros (actualizan el PC), así que el bypass no los acelera.
2. **Emisión con latencia 1:** `ADD n LD n+1 (r1) SUB n+2 MUL n+3 (r4 listo n+2, r5 listo n+3) ST n+4 (r8)`
3. **Total:** 5 + 5 − 1 = **9 ciclos** frente a 15 sin forwarding (1.67×).

23 Práctico Carter cap. 6 §6.3-6.5

Un programa de 1000 instrucciones corre en el pipeline de 5 etapas con ciclo de 6 ns (el procesador no segmentado tarda 25 ns por instrucción). El 15 % de las instrucciones produce un dato usado por la siguiente, causando 2 ciclos de atasco cada una, y el 10 % son saltos tomados con 3 ciclos de atasco. a) Calcule el tiempo de ejecución segmentado. b) Calcule la aceleración respecto al no segmentado y respecto al caso ideal sin atascos.

Solución paso a paso

1. **Atascos:** 150 × 2 + 100 × 3 = 300 + 300 = 600 ciclos.
2. **Ciclos totales:** latencia + (instrucciones + atascos) − 1 = 5 + 1600 − 1 = 1604 ciclos.
3. **Tiempo:** 1604 × 6 ns = **9.624 µs** .
4. **No segmentado:** 1000 × 25 ns = 25 µs → aceleración = 25 / 9.624 ≈ **2.6×** .
5. **Ideal:** 1004 × 6 = 6.024 µs → aceleración 4.15×. Los riesgos reducen la ganancia en un ~37 %.

C

## Paralelismo a nivel de instrucción

Arquitectura · cap. 7 · ejercicios 24-33

24 Teórico Carter cap. 7 §7.2-7.4

¿Qué es el **paralelismo a nivel de instrucción (ILP)** ? ¿Qué factores limitan la cantidad de ILP que un procesador puede explotar en un programa?

Solución paso a paso

1. **ILP:** ejecutar simultáneamente instrucciones independientes de un mismo programa secuencial, usando varias unidades de ejecución (complementa al pipelining, que solapa etapas).
2. **Limitaciones:** (1) dependencias de datos (RAW verdaderas; WAR/WAW si no hay renombrado); (2) saltos: el procesador no sabe qué instrucciones vienen después; los bloques entre saltos son cortos; (3) la ventana de instrucciones que el hardware puede examinar es limitada; (4) latencias de instrucciones y de memoria; (5) número y tipo de unidades de ejecución (riesgos estructurales).

25 Práctico Carter cap. 7 §7.3

Suponga un procesador que puede ejecutar instrucciones en cualquier orden que respete las dependencias, todas con latencia 1 y unidades que ejecutan cualquier instrucción. ¿Cuántos ciclos tarda en emitir el fragmento con 2 y con 4 instrucciones por ciclo? Justifique la cota mínima.

```
ADD r1, r2, r3
MUL r4, r1, r5
LD  r6, (r7)
SUB r8, r6, r4
OR  r9, r10, r11
AND r12, r9, r2
```

Solución paso a paso

1. **Dependencias RAW:** ADD→MUL (r1); MUL→SUB (r4); LD→SUB (r6); OR→AND (r9). No hay WAR/WAW.
2. **Camino crítico:** ADD → MUL → SUB = 3 instrucciones encadenadas → mínimo 3 ciclos con cualquier ancho.
3. **2 por ciclo:** 6 instrucciones / 2 = 3 ciclos mínimo, y se alcanza: `Ciclo 1: ADD LD Ciclo 2: MUL OR Ciclo 3: SUB AND`
4. **4 por ciclo:** sigue siendo **3 ciclos** : lo limita el camino crítico, no el ancho.

26 Práctico Carter cap. 7 §7.6.1

Procesador superescalar **en orden** con 2 unidades de ejecución (cualquier instrucción), pipeline de 5 etapas, latencia de LD = 2 ciclos y del resto = 1. Calcule el tiempo de ejecución:

```
LD  r1, (r2)
ADD r3, r1, r4
LD  r5, (r6)
MUL r7, r5, r3
SUB r8, r9, r10
OR  r11, r8, r1
```

Solución paso a paso

1. **Regla en orden:** una instrucción puede emitirse en el mismo ciclo que la anterior si las dependencias lo permiten y hay unidad libre; nunca antes que la anterior.
2. **Emisión:** `LD r1 n ADD r3 n+2 (r1 listo en n+2) LD r5 n+2 (independiente, 2.º slot) MUL r7 n+4 (r5 listo n+4; r3 listo n+3) SUB r8 n+4 (independiente, 2.º slot) OR r11 n+5 (r8 listo n+5)`
3. **Tiempo de emisión:** n ... n+5 = 6 ciclos → T = 5 + 6 − 1 = **10 ciclos** .

27 Práctico Carter cap. 7 §7.6.2

Repita el ejercicio anterior para un procesador **fuera de orden** con 2 unidades, usando la política voraz del libro (recorrer el programa en orden y asignar cada instrucción al primer ciclo en que sus operandos están listos y queda una unidad libre). ¿Qué aceleración logra respecto al procesador en orden?

Solución paso a paso

1. **Asignación voraz:** `LD r1 n (ciclo n: 1/2) ADD r3 n+2 (r1 listo en n+2) LD r5 n (operandos listos en n; ciclo n: 2/2) MUL r7 n+3 (r5 listo n+2; r3 listo n+3) SUB r8 n+1 (listo en n, pero n está lleno) OR r11 n+2 (r8 listo n+2; r1 listo n+2; ciclo n+2: 2/2)`
2. **Tiempo de emisión:** n ... n+3 = 4 ciclos → T = 5 + 4 − 1 = **8 ciclos** .
3. **Aceleración:** 10/8 = **1.25×** . El costo: hardware de emisión mucho más complejo (ventana grande, lógica que crece cuadráticamente) y retiro en orden.

28 Práctico Carter cap. 7 §7.7

Procesador fuera de orden con 8 unidades, latencia 1, pipeline de 5 etapas. a) Identifique las dependencias de nombre. b) Calcule el tiempo de ejecución sin renombrado (un escritor con WAR puede emitirse en el mismo ciclo que el lector; con WAW debe emitirse al menos un ciclo después del escritor anterior). c) Renombre los registros y recalcule.

```
ADD r1, r2, r3
SUB r4, r1, r5
MUL r1, r6, r7
OR  r8, r1, r9
LD  r4, (r10)
AND r11, r4, r8
```

Solución paso a paso

1. **Dependencias:** RAW: ADD→SUB (r1), MUL→OR (r1), LD→AND (r4), OR→AND (r8). WAW: ADD/MUL (r1), SUB/LD (r4). WAR: SUB lee r1 / MUL lo escribe.
2. **Sin renombrado:** `ADD n SUB n+1 (RAW) MUL n+1 (WAW con ADD → ≥n+1; WAR con SUB → ≥n+1) OR n+2 (RAW con MUL) LD n+2 (WAW con SUB → ≥n+2) AND n+3 (RAW con LD y OR)` Emisión 4 ciclos → 5 + 4 − 1 = **8 ciclos** .
3. **Renombrado** (cada destino a un registro físico nuevo): `ADD hw1, hw2, hw3 SUB hw4, hw1, hw5 MUL hw20, hw6, hw7 OR hw8, hw20, hw9 LD hw21, (hw10) AND hw11, hw21, hw8`
4. **Con renombrado:** ADD, MUL, LD en n; SUB, OR en n+1; AND en n+2 → emisión 3 ciclos → **7 ciclos** . Se eliminan WAR/WAW y solo quedan las cadenas RAW.

29 Teórico Carter cap. 7 §7.6.3, §7.7

a) ¿Qué es la **ventana de instrucciones** y por qué los procesadores fuera de orden la necesitan más grande? ¿Cómo escala su costo? b) Explique el **retiro en orden** ( *in-order retirement* ) y qué problema resuelve. c) ¿Por qué el renombrado de registros es útil aunque sea preferible aumentar los registros arquitectónicos?

Solución paso a paso

1. **Ventana:** conjunto de instrucciones que la lógica de emisión examina cada ciclo. En orden con n unidades basta una ventana de n; fuera de orden se necesita mucho mayor para encontrar instrucciones independientes. La lógica crece **cuadráticamente** con el tamaño, pues cada instrucción se compara con todas las demás.
2. **Retiro en orden:** los resultados solo se escriben en el banco de registros cuando todas las instrucciones anteriores terminaron; si no, esperan en un buffer (usando bypass para los dependientes). Ante una excepción o interrupción se descartan los resultados pendientes y se da la ilusión de ejecución en orden: depuración sencilla y reanudación precisa.
3. **Renombrado:** el compilador no puede usar los registros físicos extra para temporales (por eso da menos ganancia que más registros arquitectónicos), pero mantiene la **compatibilidad binaria** sin cambiar la ISA y sin aumentar los bits de cada instrucción.

30 Teórico Carter cap. 7 §7.5, §7.8

Compare los procesadores **superescalares** y **VLIW** : quién descubre el paralelismo, complejidad del hardware, compatibilidad entre generaciones, uso de memoria por el código y mercados típicos.

Solución paso a paso

1. **Quién extrae ILP:** superescalar → el hardware, en tiempo de ejecución, sobre un programa secuencial. VLIW → el compilador, que empaqueta operaciones independientes en una instrucción larga (una por unidad).
2. **Hardware:** VLIW tiene lógica de emisión muy simple y normalmente sin scoreboard (el compilador garantiza que los operandos estén listos); puede tener ciclo más corto y más unidades por área.
3. **Compatibilidad:** un superescalar corre programas viejos y los acelera; un programa VLIW solo funciona bien en un procesador con el mismo número de unidades y las mismas latencias.
4. **Memoria:** VLIW debe rellenar slots vacíos con NOPs → código más grande.
5. **Mercado:** superescalares en PCs y estaciones de trabajo (compatibilidad); VLIW en DSP y sistemas embebidos (alto rendimiento, bajo costo).

31 Práctico Carter cap. 7 §7.8

Planifique el siguiente código para un VLIW de 3 unidades (cualquier operación en cualquier unidad), con latencia de 2 ciclos para todas las operaciones. Indique el número de instrucciones VLIW y el porcentaje de slots útiles.

```
ADD r1, r2, r3
LD  r4, (r5)
MUL r6, r1, r4
SUB r7, r8, r9
OR  r10, r7, r6
AND r11, r2, r3
```

Solución paso a paso

1. **Dependencias RAW:** MUL ← ADD, LD; OR ← SUB, MUL. ADD, LD, SUB y AND son independientes.
2. **Planificación** (con latencia 2, un consumidor va 2 instrucciones después de su productor): `I1: ADD r1,r2,r3 | LD r4,(r5) | SUB r7,r8,r9 I2: AND r11,r2,r3| NOP | NOP I3: MUL r6,r1,r4 | NOP | NOP I4: NOP | NOP | NOP I5: OR r10,r7,r6 | NOP | NOP`
3. **Resultado:** 5 instrucciones VLIW = 15 slots, 6 útiles → **40 %** de utilización. I4 es completamente NOP: el compilador debe insertarlo explícitamente porque no hay scoreboard. Ilustra el mayor tamaño de código VLIW.

32 Práctico Carter cap. 7 §7.9.1

El siguiente lazo suma r3 a cada elemento de un arreglo de N palabras de 4 bytes (N par; r4 = N):

```
lazo: LD  r1, 0(r2)
      ADD r1, r1, r3
      ST  0(r2), r1
      ADD r2, r2, #4
      SUB r4, r4, #1
      BNE r4, #0, lazo
```

a) Desenrolle el lazo por un factor de 2. b) Compare instrucciones ejecutadas por elemento. c) ¿Por qué el desenrollado aumenta el ILP?

Solución paso a paso

1. **Desenrollado** (usar otro registro, r5, para el segundo elemento y desplazamientos 0 y 4): `lazo: LD r1, 0(r2) LD r5, 4(r2) ADD r1, r1, r3 ADD r5, r5, r3 ST 0(r2), r1 ST 4(r2), r5 ADD r2, r2, #8 SUB r4, r4, #2 BNE r4, #0, lazo`
2. **Conteo:** original 6 instrucciones/elemento; desenrollado 9/2 = **4.5** . Se reduce a la mitad el costo de control (puntero, contador y salto).
3. **ILP:** hay más instrucciones entre saltos y las dos iteraciones son independientes (gracias a usar r5 en lugar de reutilizar r1), así que el hardware o el compilador puede intercalar los dos LD, los dos ADD y los dos ST. Costo: mayor tamaño de código y más registros; necesita código extra si N no es múltiplo del factor.

33 Teórico Carter cap. 7 §7.9.2

Explique la técnica de **software pipelining** y compárela con el desenrollado de lazos. ¿Por qué un buen compilador es incluso más importante en un superescalar que en un procesador secuencial?

Solución paso a paso

1. **Software pipelining:** el compilador reorganiza el lazo de modo que cada iteración del nuevo lazo ejecute partes de *distintas* iteraciones originales (p. ej. el ST de la iteración i, el ADD de la i+1 y el LD de la i+2). Se agrega un prólogo y un epílogo para llenar y vaciar este "pipeline".
2. **Comparación:** el desenrollado replica el cuerpo M veces (más código, menos sobrecarga de salto); el software pipelining solapa iteraciones sin multiplicar tanto el código y oculta latencias largas. Pueden combinarse.
3. **Compilador y superescalar:** el hardware solo examina una ventana pequeña; si el compilador coloca muchas instrucciones independientes dentro de esa ventana, el superescalar rinde bien; si están todas encadenadas, apenas supera a un procesador secuencial.

D

## Sistemas de memoria

Arquitectura · cap. 8 · ejercicios 34-42

34 Teórico Carter cap. 8 §8.3

Defina **latencia** , **throughput** y **ancho de banda** de un sistema de memoria. ¿Por qué mejorar el ancho de banda no necesariamente reduce la latencia? Dé un ejemplo de una técnica que mejora cada una.

Solución paso a paso

1. **Latencia:** tiempo desde que se inicia una operación de memoria hasta que se completa (p. ej. 20 ns por lectura).
2. **Throughput:** número de operaciones de memoria que se completan por unidad de tiempo (operaciones/s).
3. **Ancho de banda:** cantidad de datos transferidos por unidad de tiempo (bytes/s) = throughput × tamaño de cada operación.
4. **Independencia:** se puede aumentar el ancho de banda con paralelismo (bancos, segmentación del acceso, buses más anchos) sin que cada acceso individual sea más rápido; la latencia depende de la tecnología y del camino crítico. Técnicas: latencia → jerarquías con cachés pequeñas y rápidas; ancho de banda → memoria en bancos/entrelazada, buses más anchos, accesos en modo página o en ráfaga.

35 Práctico Carter cap. 8 §8.3

Una memoria tiene latencia de 20 ns y transfiere 8 bytes por operación. a) Si no está segmentada, ¿cuál es su throughput y ancho de banda? b) Si se segmenta para aceptar una nueva solicitud cada 5 ns, ¿cuáles son el throughput, el ancho de banda y la latencia?

Solución paso a paso

1. **No segmentada:** una operación cada 20 ns → throughput = 1/20 ns = **5 × 10⁷ op/s** ; ancho de banda = 5 × 10⁷ × 8 B = **400 MB/s** .
2. **Segmentada:** una operación cada 5 ns → **2 × 10⁸ op/s** ; ancho de banda = 2 × 10⁸ × 8 = **1.6 GB/s** .
3. **Latencia:** sigue siendo **20 ns** (o un poco más por los registros de segmentación): la segmentación mejora el throughput, no la latencia.

36 Práctico Carter cap. 8 §8.4

Un sistema tiene una caché con tiempo de acceso 1 ns y tasa de aciertos 95 %, y memoria principal de 60 ns. a) Calcule el tiempo medio de acceso a memoria. b) ¿Cuántas veces más rápido es que acceder siempre a la memoria principal? c) ¿Qué ocurre si la tasa de aciertos baja a 90 %?

Solución paso a paso

1. **Fórmula (Carter):** T\_medio = T\_hit·P\_hit + T\_miss·P\_miss.
2. **Cálculo:** 1 × 0.95 + 60 × 0.05 = 0.95 + 3 = **3.95 ns** .
3. **Mejora:** 60 / 3.95 ≈ **15.2×** .
4. **Con 90 %:** 0.9 + 60 × 0.1 = **6.9 ns** . Una caída de 5 puntos casi duplica el tiempo medio: el término de fallos domina.

37 Práctico Carter cap. 8 §8.4

Una caché tiene 2 ns de acceso y la memoria principal 50 ns. ¿Qué tasa de aciertos mínima se necesita para lograr un tiempo medio de acceso de 4 ns?

Solución paso a paso

1. **Planteo:** 2p + 50(1 − p) ≤ 4.
2. **Despeje:** 50 − 48p ≤ 4 → 48p ≥ 46 → p ≥ 0.9583.
3. **Respuesta:** tasa de aciertos de al menos **95.8 %** (tasa de fallos ≤ 4.17 %).

38 Teórico Carter cap. 8 §8.4

Explique los principios de **localidad temporal** y **localidad espacial** y por qué permiten que una jerarquía de memoria tenga un costo por bit cercano al nivel más barato y una velocidad cercana al nivel más rápido. Dé un ejemplo de código con cada tipo de localidad.

Solución paso a paso

1. **Temporal:** un dato accedido recientemente probablemente se accederá pronto de nuevo (variables de lazo, acumuladores, instrucciones de un lazo).
2. **Espacial:** es probable acceder a datos cercanos a los accedidos recientemente (recorrido secuencial de arreglos, ejecución secuencial de instrucciones).
3. **Jerarquía:** se guardan en niveles pequeños y rápidos los datos que se usan ahora; por la localidad, la mayoría de accesos aciertan arriba (velocidad del nivel rápido), mientras que la mayor parte de la capacidad está en niveles grandes y baratos (costo del nivel barato).
4. **Ejemplo:** `for(i=0;i<N;i++) suma += a[i];` → `suma` e `i` (temporal), `a[i]` consecutivos (espacial).

39 Teórico Carter cap. 8 §8.5

Compare la **SRAM** y la **DRAM** : estructura de la celda, necesidad de refresco, densidad, velocidad, costo por bit y uso típico en la jerarquía.

Solución paso a paso

1. **Celda:** SRAM: biestable de ~6 transistores. DRAM: 1 transistor + 1 capacitor.
2. **Refresco:** la DRAM pierde carga y debe refrescarse periódicamente (y su lectura es destructiva); la SRAM mantiene el dato mientras tenga alimentación.
3. **Densidad y costo:** DRAM mucho más densa y barata por bit.
4. **Velocidad:** SRAM más rápida (no necesita direcciones multiplexadas RAS/CAS ni precarga).
5. **Uso:** SRAM → cachés y bancos de registros; DRAM → memoria principal.

40 Práctico Carter cap. 8 §8.5

Un chip DRAM de 64 M × 1 bit tiene sus celdas en una matriz cuadrada y usa direcciones multiplexadas (RAS/CAS). a) ¿Cuántos bits de fila y de columna tiene? b) ¿Cuántos pines de dirección necesita? c) Si cada fila debe refrescarse cada 64 ms y se refresca una fila a la vez, ¿cada cuánto tiempo debe hacerse una operación de refresco?

Solución paso a paso

1. **Tamaño:** 64 M = 2²⁶ celdas → matriz de 2¹³ × 2¹³ = 8192 × 8192.
2. **Bits: 13 bits de fila** y **13 de columna** .
3. **Pines:** como la dirección se envía en dos mitades (primero fila con RAS, luego columna con CAS), bastan **13 pines** de dirección en lugar de 26.
4. **Refresco:** 64 ms / 8192 filas ≈ **7.8 µs** entre refrescos de fila.

41 Práctico Carter cap. 8 §8.4-8.5 (memorias en bancos)

Una memoria de 32 MB se organiza en 4 bancos entrelazados por palabras de 8 bytes (el banco se selecciona con los bits de dirección 4-3). a) ¿En qué banco está cada dirección: 0x00, 0x08, 0x10, 0x18, 0x20, 0x48? b) Si cada banco ofrece 1 GB/s, ¿cuál es el ancho de banda pico? c) Compare con un sistema de 4 copias replicadas de la memoria: capacidad total necesaria y comportamiento en escrituras. d) ¿Por qué el ancho de banda real es menor que el pico?

Solución paso a paso

1. **Banco** = (dirección ≫ 3) mod 4: 0x00 → 0; 0x08 → 1; 0x10 → 2; 0x18 → 3; 0x20 → 0; 0x48 (= 72, 72/8 = 9) → **1** . Direcciones secuenciales van a bancos distintos.
2. **Pico:** 4 × 1 GB/s = **4 GB/s** .
3. **Replicado:** requiere 4 × 32 = **128 MB** (frente a 32 MB) y cada escritura debe enviarse a las 4 copias; en bancos, la escritura va solo al banco que contiene el dato.
4. **Real &lt; pico:** conflictos de banco: dos solicitudes simultáneas al mismo banco obligan a una a esperar (caso extremo: todas al mismo banco → 1 GB/s).

42 Práctico Carter cap. 8 §8.5 (modo página)

Una DRAM requiere 50 ns para un ciclo completo RAS-CAS, 20 ns de precarga entre accesos a filas distintas, y 20 ns para un acceso en **modo página** (solo CAS, misma fila ya abierta). Se lee una línea de caché de 64 bytes como 8 palabras de 8 bytes de la misma fila. Suponga que el primer acceso no requiere precarga. Calcule el tiempo de transferencia de la línea a) sin modo página y b) con modo página.

Solución paso a paso

1. **Sin modo página:** cada palabra es un acceso completo; entre accesos hay precarga: 50 + 7 × (20 + 50) = 50 + 490 = **540 ns** .
2. **Con modo página:** la primera palabra abre la fila (50 ns) y las otras 7 solo envían la columna: 50 + 7 × 20 = **190 ns** .
3. **Mejora:** 540 / 190 ≈ **2.8×** . Aprovecha la localidad espacial de las líneas de caché; las SDRAM llevan esta idea más lejos con transferencias en ráfaga sincronizadas con el reloj.

E

## Memorias caché

Arquitectura · cap. 9 · ejercicios 43-54

43 Teórico Carter cap. 9 §9.3

¿Qué diferencia hay entre cachés de **instrucciones** , de **datos** y **unificadas** ? ¿Por qué muchos procesadores usan cachés L1 separadas y una L2 unificada?

Solución paso a paso

1. **Instrucciones:** solo guarda instrucciones (solo lectura en operación normal). **Datos:** solo datos. **Unificada:** ambas.
2. **L1 separadas:** permiten buscar una instrucción y acceder a un dato en el mismo ciclo sin riesgo estructural (dos puertos efectivos), y cada una puede optimizarse; la de instrucciones no necesita lógica de escritura compleja.
3. **L2 unificada:** reparte dinámicamente la capacidad según lo que el programa necesite (más código o más datos), aprovechando mejor el espacio; su latencia ya es mayor, así que el conflicto de puertos importa menos.

44 Práctico Carter cap. 9 §9.4-9.7

Un procesador con direcciones de 32 bits tiene una caché de datos de **32 KB** , **correspondencia directa** , con líneas de **64 bytes** . ¿Cuántas líneas tiene y cuántos bits tienen los campos de etiqueta (tag), índice y desplazamiento (offset)?

Solución paso a paso

1. **Líneas:** 32 KB / 64 B = 2¹⁵ / 2⁶ = **512 líneas** .
2. **Offset:** log₂(64) = **6 bits** (selecciona el byte dentro de la línea).
3. **Índice:** log₂(512) = **9 bits** (selecciona la línea).
4. **Tag:** 32 − 9 − 6 = **17 bits** .

45 Práctico Carter cap. 9 §9.7

Para la misma caché (32 KB, líneas de 64 B, direcciones de 32 bits) calcule los campos si es a) asociativa por conjuntos de **4 vías** y b) **totalmente asociativa** . c) ¿Qué efecto tiene aumentar la asociatividad sobre la tasa de fallos y el tiempo de acierto?

Solución paso a paso

1. **4 vías:** conjuntos = 512 / 4 = 128 → índice 7 bits; offset 6 → tag = 32 − 7 − 6 = **19 bits** .
2. **Totalmente asociativa:** un solo conjunto → índice 0 bits → tag = 32 − 6 = **26 bits** ; hay que comparar las 512 etiquetas en paralelo.
3. **Efecto:** más asociatividad reduce los fallos por conflicto (la tasa de fallos baja), pero aumenta el número de comparadores, el ancho del multiplexor de salida y el tamaño del tag, lo que suele alargar el tiempo de acierto y el consumo.

46 Práctico Carter cap. 9 §9.11

Calcule el tamaño del **arreglo de etiquetas** (tag array) de la caché de 4 vías del ejercicio anterior si es **write-back** (cada entrada lleva tag, bit de validez y bit sucio). ¿Y si además se agregan 2 bits por línea para LRU? Exprese el resultado en bits y bytes y como porcentaje del arreglo de datos.

Solución paso a paso

1. **Entrada:** tag 19 + válido 1 + sucio 1 = 21 bits.
2. **Total:** 21 × 512 líneas = 10 752 bits = **1344 bytes** (≈ 4.1 % de los 32 KB de datos).
3. **Con LRU:** 23 bits × 512 = 11 776 bits = **1472 bytes** (≈ 4.5 %).
4. **Nota:** una caché write-through no necesita bit sucio (20 bits por entrada sin LRU).

47 Práctico Carter cap. 9 §9.4

Para la caché de correspondencia directa de 32 KB con líneas de 64 B (tag 17, índice 9, offset 6), descomponga la dirección `0x1234ABCD` en tag, índice y offset.

Solución paso a paso

1. **Binario:** 0x1234ABCD = 0001 0010 0011 0100 1010 1011 1100 1101.
2. **Offset** (6 bits menos significativos): 001101 = **0x0D (13)** .
3. **Índice** (bits 14-6): (0x1234ABCD ≫ 6) &amp; 0x1FF = **0x0AF (175)** .
4. **Tag** (bits 31-15): 0x1234ABCD ≫ 15 = **0x2469** .
5. **Verificación:** 0x2469 × 2¹⁵ + 175 × 2⁶ + 13 = 0x1234ABCD ✓.

48 Práctico Carter cap. 9 §9.7, §9.14

Una caché diminuta de correspondencia directa tiene 4 líneas de 16 bytes (inicialmente vacía). Para la secuencia de direcciones de byte `0x00, 0x14, 0x40, 0x04, 0x84, 0x48, 0x10, 0x44` : a) indique para cada acceso el bloque, índice, tag y si es acierto o fallo; b) calcule la tasa de aciertos; c) clasifique los fallos (obligatorios, capacidad, conflicto).

Solución paso a paso

1. **Campos:** offset 4 bits, índice 2 bits → bloque = dir ≫ 4; índice = bloque mod 4; tag = dir ≫ 6.
2. **Simulación:** `Dir Bloque Índice Tag Resultado 0x00 0 0 0 Fallo (obligatorio) 0x14 1 1 0 Fallo (obligatorio) 0x40 4 0 1 Fallo (obligatorio), expulsa bloque 0 0x04 0 0 0 Fallo (conflicto), expulsa bloque 4 0x84 8 0 2 Fallo (obligatorio), expulsa bloque 0 0x48 4 0 1 Fallo (conflicto), expulsa bloque 8 0x10 1 1 0 Acierto 0x44 4 0 1 Acierto`
3. **Tasa de aciertos:** 2/8 = **25 %** .
4. **Clasificación:** 4 obligatorios (primera referencia a los bloques 0, 1, 4, 8) y 2 de conflicto. No hay de capacidad: solo se usan 4 bloques distintos y caben en 4 líneas; el problema es que 0, 4 y 8 compiten por la línea 0.

49 Práctico Carter cap. 9 §9.7-9.8

Repita la secuencia del ejercicio anterior para: a) una caché asociativa de **2 vías** (2 conjuntos × 2 líneas de 16 B) con reemplazo LRU; b) una caché **totalmente asociativa** de 4 líneas con LRU. Compare las tasas de aciertos.

Solución paso a paso

1. **Bloques accedidos:** 0, 1, 4, 0, 8, 4, 1, 4. En 2 vías, conjunto = bloque mod 2 (0, 4, 8 → conjunto 0; 1 → conjunto 1).
2. **2 vías, LRU:** `Bloque 0: F conj0 = {0} Bloque 1: F conj1 = {1} Bloque 4: F conj0 = {0,4} (LRU: 0) Bloque 0: A conj0 = {0,4} (LRU: 4) Bloque 8: F expulsa 4 → {0,8} (LRU: 0) Bloque 4: F expulsa 0 → {8,4} (LRU: 8) Bloque 1: A Bloque 4: A` Aciertos 3/8 = **37.5 %** .
3. **Totalmente asociativa (4 líneas):** 0 F, 1 F, 4 F, 0 A, 8 F (cabe: {0,1,4,8}), 4 A, 1 A, 4 A → 4/8 = **50 %** . Solo quedan los 4 fallos obligatorios.
4. **Conclusión:** 25 % → 37.5 % → 50 %: la asociatividad elimina fallos de conflicto.

50 Práctico Carter cap. 9 (problema 9.11)

La caché A tiene tiempo de acierto de 2 ns y tasa de fallos de 6 %. Un rediseño (caché B) reduce la tasa de fallos a 3 % pero sube el tiempo de acierto a 3 ns. ¿Para qué valores del tiempo de fallo T\_miss es mejor la caché B?

Solución paso a paso

1. **Planteo** (T\_medio = T\_hit·P\_hit + T\_miss·P\_miss): B es mejor si 3 × 0.97 + 0.03·T\_miss &lt; 2 × 0.94 + 0.06·T\_miss.
2. **Desarrollo:** 2.91 + 0.03 T &lt; 1.88 + 0.06 T → 1.03 &lt; 0.03 T → **T\_miss &gt; 34.3 ns** .
3. **Interpretación:** cuanto más caro es un fallo, más conviene sacrificar tiempo de acierto para reducir la tasa de fallos.

51 Práctico Carter cap. 9 §9.9

a) Explique las políticas **write-through** y **write-back** , y qué es el bit sucio. b) Un lazo escribe 1000 veces en la misma variable de 8 bytes (siempre acierta en la caché, líneas de 64 B); al final la línea se expulsa. ¿Cuántos bytes se escriben en memoria principal con cada política? c) ¿Qué ventaja tiene write-through?

Solución paso a paso

1. **Write-through:** cada escritura actualiza la caché y la memoria principal. **Write-back:** solo se actualiza la caché; la línea se marca *sucia* y se escribe en memoria cuando se expulsa.
2. **Write-through:** 1000 escrituras × 8 B = **8000 bytes** de tráfico.
3. **Write-back:** una sola escritura de la línea completa al expulsarla = **64 bytes** .
4. **Ventaja de write-through:** la memoria está siempre actualizada (más simple; las expulsiones no requieren escritura, útil para coherencia y E/S); no necesita bit sucio. Suele usarse con un buffer de escritura para ocultar la latencia.

52 Práctico Carter cap. 9 §9.8

Una caché totalmente asociativa de 3 líneas, inicialmente vacía, recibe la secuencia de bloques `A B C A D A B E` . Simule con reemplazo **LRU** y **FIFO** y compare aciertos. ¿Cuántos bits por línea se necesitan para implementar LRU con contadores de edad en una caché de 4 vías?

Solución paso a paso

1. **LRU** (lista de menos a más reciente): `A F [A] B F [A B] C F [A B C] A A [B C A] D F expulsa B → [C A D] A A [C D A] B F expulsa C → [D A B] E F expulsa D → [A B E]` 2 aciertos.
2. **FIFO** (orden de llegada): `A F, B F, C F cola [A B C] A A D F expulsa A → [B C D] A F expulsa B → [C D A] B F expulsa C → [D A B] E F expulsa D → [A B E]` 1 acierto.
3. **Comparación:** LRU aprovecha la localidad temporal (A se reutiliza y se mantiene); FIFO expulsó A justo antes de necesitarlo.
4. **Bits LRU (4 vías):** un contador de edad de log₂4 = **2 bits por línea** (8 por conjunto). El mínimo teórico para codificar los 4! = 24 órdenes es ⌈log₂24⌉ = 5 bits por conjunto.

53 Práctico Carter cap. 9 §9.15

Un sistema tiene L1 (1 ns, tasa de aciertos 95 %), L2 (10 ns, tasa de aciertos *local* 90 %) y memoria principal (100 ns). a) Calcule el tiempo medio de acceso. b) Compare con el sistema sin L2. c) ¿Cuál es la tasa de fallos global?

Solución paso a paso

1. **Tiempo efectivo de un fallo en L1** (lo que ve L1 = tiempo medio de L2): 0.9 × 10 + 0.1 × 100 = 9 + 10 = 19 ns.
2. **Tiempo medio:** 0.95 × 1 + 0.05 × 19 = 0.95 + 0.95 = **1.9 ns** .
3. **Sin L2:** 0.95 × 1 + 0.05 × 100 = **5.95 ns** → la L2 da una mejora de 3.1×.
4. **Fallo global:** 0.05 × 0.10 = **0.5 %** de los accesos llegan a memoria principal.

54 Teórico Carter cap. 9 §9.10-9.14

a) Describa cómo la lógica de acierto/fallo de una caché asociativa por conjuntos determina un acierto (tag array, comparadores, bit de validez, multiplexor). b) ¿Por qué se pueden leer el tag array y el data array en paralelo y qué se gana? c) Defina las tres categorías de fallos (las "3 C") y qué cambio de diseño reduce cada una.

Solución paso a paso

1. **Acierto:** el índice selecciona un conjunto; se leen las etiquetas de todas sus vías y se comparan en paralelo con el tag de la dirección. Hay acierto si alguna coincide *y* su bit de validez está en 1; la señal de la vía que coincide controla el multiplexor que entrega el dato.
2. **Paralelo:** leyendo los datos de todas las vías a la vez que las etiquetas, la comparación y la lectura se solapan; el tiempo de acierto ≈ max(tag+comparación, datos) + mux, en vez de la suma. Costo: más energía (se leen datos que se descartan).
3. **3 C:** *obligatorios* (primera referencia a un bloque; se reducen con líneas más largas / prefetch); *de capacidad* (el conjunto de trabajo no cabe; se reducen con más capacidad); *de conflicto* (demasiados bloques mapeados al mismo conjunto; se reducen con más asociatividad).

F

## Memoria virtual

Arquitectura · cap. 10 · ejercicios 55-64

55 Teórico Carter cap. 10 §10.2-10.4

¿Qué problemas resuelve la **memoria virtual** ? Explique la diferencia entre **paginación por demanda** y **swapping** .

Solución paso a paso

1. **Problemas que resuelve:** (1) permite que los programas usen más memoria que la física, usando el disco como respaldo; (2) da a cada proceso su propio espacio de direcciones (protección y aislamiento); (3) reubicación: el programa puede cargarse en cualquier marco físico; (4) permite compartir páginas entre procesos.
2. **Paginación por demanda:** solo las páginas que se usan se traen a memoria, al momento del primer acceso (fallo de página). Un proceso puede ejecutarse con parte de sus páginas en disco.
3. **Swapping:** se transfiere el espacio de direcciones completo de un proceso entre disco y memoria; un proceso está totalmente dentro o totalmente fuera.

56 Práctico Carter cap. 10 §10.3, §10.5

Un sistema tiene direcciones virtuales de 32 bits, páginas de 4 KB y 1 GB de memoria física. a) ¿Cuántos bits tienen el VPN, el offset y el PPN? b) Una tabla de páginas plana tiene una entrada por página virtual con PPN, bit válido y bit sucio. ¿Cuántas entradas tiene y cuánto ocupa si cada entrada se redondea a 4 bytes?

Solución paso a paso

1. **Offset:** log₂(4096) = **12 bits** .
2. **VPN:** 32 − 12 = **20 bits** → 2²⁰ ≈ 1 M páginas virtuales.
3. **PPN:** memoria física 2³⁰ → dirección física de 30 bits → PPN = 30 − 12 = **18 bits** .
4. **Entrada:** 18 + 1 + 1 = 20 bits → se redondea a 4 bytes.
5. **Tabla:** 2²⁰ × 4 B = **4 MB por proceso** .

57 Práctico Carter cap. 10 §10.3

Con páginas de 4 KB y la tabla de páginas siguiente (VPN en hexadecimal):

| VPN     |   Válido | PPN        |
|---------|----------|------------|
| 0x00000 |        1 | 0x005      |
| 0x00001 |        0 | (en disco) |
| 0x00012 |        1 | 0x3A1      |
| 0x00013 |        1 | 0x0F0      |

Traduzca a dirección física: a) 0x00012ABC; b) 0x00001F00; c) 0x00013004; d) 0x00000FFF.

Solución paso a paso

1. **Método:** VPN = dirección ≫ 12 (5 dígitos hex superiores), offset = 3 dígitos hex inferiores; dirección física = PPN concatenado con offset.
2. a) VPN 0x00012 → PPN 0x3A1, offset 0xABC → **0x3A1ABC** .
3. b) VPN 0x00001 → inválido → **fallo de página** : el SO trae la página del disco, actualiza la tabla y se reintenta la instrucción.
4. c) VPN 0x00013 → PPN 0x0F0, offset 0x004 → **0x0F0004** .
5. d) VPN 0x00000 → PPN 0x005, offset 0xFFF → **0x005FFF** . El offset nunca se traduce.

58 Práctico Carter cap. 10 §10.5

Un sistema de 32 bits con páginas de 4 KB usa una tabla de páginas de **dos niveles** (10 bits para el primer nivel, 10 para el segundo, 12 de offset) con entradas de 4 bytes. Un proceso usa 8 MB de código y datos al inicio de su espacio y 4 MB de pila al final. a) ¿Cuánto ocupa cada tabla? b) ¿Cuánta memoria ocupa su tabla de páginas? c) Compare con la tabla plana.

Solución paso a paso

1. **Tamaño de cada tabla:** 2¹⁰ entradas × 4 B = 4 KB (cabe exactamente en una página). Cada tabla de segundo nivel cubre 1024 × 4 KB = 4 MB.
2. **Código/datos:** 8 MB / 4 MB = 2 tablas de segundo nivel.
3. **Pila:** 4 MB → 1 tabla de segundo nivel (suponiendo alineación).
4. **Total:** 1 tabla de primer nivel + 3 de segundo = 4 × 4 KB = **16 KB** . Las entradas de primer nivel sin uso se marcan inválidas y no tienen tabla.
5. **Plana:** 4 MB → ahorro de 256×. Costo: un acceso adicional a memoria en cada recorrido de la tabla (fallo de TLB).

59 Práctico Carter cap. 10 §10.5

En un sistema con direcciones virtuales de 64 bits, páginas de 4 KB y entradas de 8 bytes: a) ¿cuánto ocuparía una tabla de páginas plana? b) Si cada tabla de una jerarquía multinivel debe ocupar exactamente una página, ¿cuántos niveles se requieren? c) ¿Cuántos niveles si solo se usan 48 bits de dirección virtual?

Solución paso a paso

1. **Plana:** VPN de 64 − 12 = 52 bits → 2⁵² entradas × 8 B = 2⁵⁵ B = **32 PB** (petabytes): imposible.
2. **Entradas por tabla:** 4096 / 8 = 512 = 2⁹ → cada nivel resuelve 9 bits.
3. **Niveles (64 bits):** ⌈52 / 9⌉ = **6 niveles** .
4. **Con 48 bits:** VPN de 36 bits → 36 / 9 = **4 niveles** (lo que hace x86-64). Más niveles implican recorridos de tabla más lentos, de ahí la importancia del TLB.

60 Teórico Carter cap. 10 §10.6

¿Qué es el **TLB** (Translation Lookaside Buffer), por qué es necesario y qué contiene cada una de sus entradas? ¿Qué sucede ante un fallo de TLB?

Solución paso a paso

1. **Función:** caché pequeña y rápida de traducciones VPN → PPN recientes. Sin él, cada acceso a memoria requeriría uno o más accesos adicionales a la tabla de páginas.
2. **Entrada:** VPN (o parte de él como etiqueta), PPN, bit válido, bit sucio y bits de protección (lectura/escritura/ejecución, usuario/supervisor).
3. **Fallo de TLB:** se recorre la tabla de páginas (por hardware o por software, según el sistema) para obtener la traducción y se carga en el TLB, reemplazando una entrada. Si la entrada de la tabla es inválida, se produce un fallo de página.

61 Práctico Carter cap. 10 §10.6

El TLB tiene una tasa de aciertos de 98 % y tiempo de acceso de 1 ns; un acceso a memoria principal tarda 50 ns. Calcule el tiempo efectivo de acceso (sin cachés de datos) si a) la tabla de páginas es de un nivel (un acceso a memoria extra en un fallo de TLB); b) es de dos niveles.

Solución paso a paso

1. **Acierto de TLB:** 1 + 50 = 51 ns. **Fallo (1 nivel):** 1 + 50 (tabla) + 50 (dato) = 101 ns.
2. **a)** 0.98 × 51 + 0.02 × 101 = 49.98 + 2.02 = **52.0 ns** (solo 4 % peor que sin traducción).
3. **b)** Fallo = 1 + 2 × 50 + 50 = 151 ns → 0.98 × 51 + 0.02 × 151 = 49.98 + 3.02 = **53.0 ns** .
4. **Sin TLB** (1 nivel) serían 100 ns: el TLB casi duplica el rendimiento de memoria.

62 Práctico Carter cap. 10 §10.6

Un TLB de 64 entradas, asociativo de 4 vías, traduce direcciones virtuales de 32 bits con páginas de 4 KB. a) ¿Cuántos conjuntos tiene y cuántos bits de índice y de etiqueta usa? b) ¿Cuál es su alcance ( *TLB reach* )? c) ¿Cómo cambia el alcance con páginas de 2 MB?

Solución paso a paso

1. **Conjuntos:** 64 / 4 = 16 → índice de **4 bits** (los bits bajos del VPN).
2. **Etiqueta:** VPN de 20 bits − 4 = **16 bits** .
3. **Alcance:** 64 × 4 KB = **256 KB** de memoria accesible sin fallos de TLB.
4. **Con páginas de 2 MB:** 64 × 2 MB = **128 MB** : las páginas grandes reducen drásticamente los fallos de TLB para conjuntos de trabajo grandes.

63 Teórico Carter cap. 10 §10.7

Explique cómo la memoria virtual proporciona **protección** entre procesos y dentro de un proceso. ¿Cómo se comparten páginas entre procesos (p. ej. una biblioteca dinámica) sin perder la protección?

Solución paso a paso

1. **Entre procesos:** cada proceso tiene su propia tabla de páginas; un proceso solo puede generar direcciones virtuales que su tabla traduce, así que no puede ver los marcos de otro. Cambiar de proceso implica cambiar el registro base de la tabla (y vaciar o etiquetar el TLB).
2. **Dentro de un proceso:** bits de permiso por página (lectura, escritura, ejecución) y de modo (usuario/supervisor) en cada entrada de la tabla y del TLB; una violación genera una excepción que maneja el SO (p. ej. escribir sobre código).
3. **Compartir:** las entradas de las tablas de varios procesos apuntan al mismo marco físico, típicamente con permisos de solo lectura/ejecución (bibliotecas dinámicas), o con *copy-on-write* para datos.

64 Práctico Carter cap. 10 §10.8

Una caché L1 de datos es **virtualmente indexada, físicamente etiquetada** (VIPT), con líneas de 64 B y páginas de 4 KB. a) ¿Qué ventaja tiene VIPT frente a una caché físicamente indexada? b) Si la caché es de 32 KB y 8 vías, ¿puede indexarse sólo con bits del offset de página? c) ¿Y si fuera de 64 KB y 8 vías? ¿Qué problema aparece y cómo se podría resolver?

Solución paso a paso

1. **Ventaja:** el índice se obtiene de la dirección virtual, así que la lectura del conjunto se hace en paralelo con la traducción en el TLB; al final se compara el tag físico. Se oculta la latencia de traducción y se conserva la protección (tags físicos).
2. **32 KB, 8 vías:** tamaño por vía = 32 KB / 8 = 4 KB → índice + offset = 12 bits = offset de página. Esos bits no cambian con la traducción → **sí** , sin problemas.
3. **64 KB, 8 vías:** 8 KB por vía → 13 bits; el bit 12 pertenece al VPN y puede diferir de la dirección física → dos direcciones virtuales que mapean a la misma física podrían quedar en conjuntos distintos ( **sinónimos/aliasing** ).
4. **Soluciones:** aumentar la asociatividad (16 vías mantiene 4 KB por vía), usar páginas más grandes, o que el SO restrinja el mapeo ( *page coloring* ).

G

## Entrada/Salida

Arquitectura · cap. 11 · ejercicios 65-72

65 Teórico Carter cap. 11 §11.3

¿Qué es un **bus de E/S** ? Compare buses **síncronos** y **asíncronos** y explique qué es la **arbitración** del bus y el riesgo de inanición en políticas de prioridad fija.

Solución paso a paso

1. **Bus:** conjunto compartido de líneas (datos, direcciones, control) que conecta procesador, memoria y dispositivos; su ancho de banda se reparte entre todos.
2. **Síncrono:** las transferencias se sincronizan con un reloj común; protocolo simple y rápido, pero la longitud y la cantidad de dispositivos están limitadas por el desfase de reloj. **Asíncrono:** usa protocolo de *handshake* (solicitud/reconocimiento); admite dispositivos de velocidades distintas y buses más largos, con más sobrecarga por transferencia.
3. **Arbitración:** política que decide qué dispositivo usa el bus cuando varios lo solicitan (prioridad fija como SCSI, round-robin, etc.). Con prioridad fija, un dispositivo de baja prioridad puede sufrir **inanición** si los de alta prioridad lo solicitan continuamente.

66 Práctico Carter cap. 11 §11.3

Un bus síncrono de 64 bits funciona a 200 MHz. Una lectura en ráfaga usa 1 ciclo para enviar la dirección, 4 ciclos de datos (32 bytes) y 1 ciclo de recuperación. a) ¿Cuál es el ancho de banda pico del bus? b) ¿Cuál es el ancho de banda sostenido para lecturas en ráfaga? c) ¿Qué pasa si cada transacción transfiere solo 8 bytes?

Solución paso a paso

1. **Ciclo:** 1/200 MHz = 5 ns.
2. **Pico:** 8 B por ciclo × 200 M ciclos/s = **1.6 GB/s** .
3. **Ráfaga:** 32 B cada 6 ciclos = 32 B / 30 ns ≈ **1.07 GB/s** (67 % del pico).
4. **8 B por transacción:** 1 + 1 + 1 = 3 ciclos → 8 B / 15 ns ≈ **533 MB/s** : la sobrecarga de dirección y recuperación penaliza las transferencias pequeñas.

67 Teórico Carter cap. 11 §11.4

Compare la E/S por **sondeo (polling)** con la E/S por **interrupciones** . Describa los pasos que sigue el procesador desde que se activa una interrupción hasta que se reanuda el programa interrumpido. ¿Para qué sirven las prioridades y el enmascaramiento de interrupciones?

Solución paso a paso

1. **Polling:** el procesador consulta periódicamente el registro de estado del dispositivo; simple, pero gasta ciclos aunque el dispositivo no tenga nada que reportar. **Interrupciones:** el dispositivo avisa cuando necesita atención; la CPU trabaja en otra cosa mientras tanto.
2. **Pasos:** (1) el dispositivo activa la línea de interrupción; (2) la CPU termina (o anula) la instrucción en curso; (3) guarda el PC y el estado (registros de estado/modo); (4) pasa a modo supervisor y salta a la rutina de servicio indicada por el vector de interrupción; (5) la rutina guarda los registros que usará, atiende el dispositivo y reconoce la interrupción; (6) restaura registros y ejecuta la instrucción de retorno, que recupera PC y estado.
3. **Prioridades/enmascaramiento:** permiten que interrupciones urgentes (p. ej. temporizador, disco) interrumpan a las menos urgentes y que el SO deshabilite temporalmente interrupciones en secciones críticas.

68 Práctico Carter cap. 11 §11.4

Un procesador de 1 GHz gasta 400 ciclos en cada operación de sondeo. a) Un ratón se sondea 30 veces por segundo: ¿qué fracción de la CPU consume? b) Un disco transfiere en bloques de 16 bytes a 8 MB/s y debe sondearse a la velocidad de transferencia para no perder datos: ¿qué fracción consume? c) Con interrupciones (500 ciclos por interrupción) y el disco activo solo el 10 % del tiempo, ¿qué fracción consume? ¿Y si el disco estuviera activo el 100 % del tiempo?

Solución paso a paso

1. **Ratón:** 30 × 400 = 12 000 ciclos/s → 12 000 / 10⁹ = **0.0012 %** . Polling es razonable.
2. **Disco por polling:** 8 × 10⁶ / 16 = 500 000 sondeos/s × 400 = 2 × 10⁸ ciclos/s → **20 %** de la CPU, aunque el disco esté ocioso.
3. **Disco con interrupciones (10 % activo):** 0.1 × 500 000 × 500 = 2.5 × 10⁷ → **2.5 %** .
4. **100 % activo:** 500 000 × 500 = 2.5 × 10⁸ → **25 %** , peor que el polling. Para dispositivos de alto ancho de banda la solución es **DMA** (una interrupción por bloque grande, no por cada 16 B).

69 Teórico Carter cap. 11 §11.5

Explique la **E/S mapeada en memoria** y compárela con el uso de instrucciones especiales de E/S (espacio de puertos). ¿Por qué las direcciones de los registros de dispositivos deben marcarse como no cacheables?

Solución paso a paso

1. **Mapeada en memoria:** los registros de control, estado y datos de los dispositivos ocupan direcciones del espacio de memoria; se acceden con instrucciones normales de carga/almacenamiento y se protegen con el mismo mecanismo de memoria virtual.
2. **Instrucciones de E/S:** espacio de direcciones separado con instrucciones dedicadas (p. ej. IN/OUT de x86); no consume espacio de memoria pero añade instrucciones a la ISA.
3. **No cacheable:** un registro de estado cambia por acción del dispositivo; si se leyera desde la caché, la CPU vería un valor viejo, y una escritura en caché write-back podría no llegar nunca al dispositivo. Además, leer o escribir algunos registros tiene efectos secundarios, así que cada acceso debe llegar realmente al dispositivo.

70 Práctico Carter cap. 11 §11.6

Un dispositivo transfiere 16 MB/s (1 MB = 2²⁰ B) a un procesador de 1 GHz. a) Con E/S programada, la CPU mueve cada palabra de 4 bytes con un costo de 50 ciclos: ¿qué fracción de la CPU consume? b) Con **DMA** en bloques de 4 KB, configurar cada transferencia cuesta 1000 ciclos y atender la interrupción de fin 500 ciclos: ¿qué fracción consume? c) ¿Qué problema de coherencia puede introducir el DMA con las cachés?

Solución paso a paso

1. **Programada:** 16 × 2²⁰ / 4 = 4 194 304 palabras/s × 50 = 2.1 × 10⁸ ciclos/s → **≈ 21 %** .
2. **DMA:** bloques/s = 16 × 2²⁰ / 4096 = 4096 → 4096 × (1000 + 500) = 6.14 × 10⁶ ciclos/s → **≈ 0.61 %** . El controlador DMA mueve los datos directamente entre dispositivo y memoria.
3. **Coherencia:** el DMA escribe en memoria principal y la caché puede tener una copia vieja de esas líneas; o la caché (write-back) puede tener datos sucios que el DMA no ve al leer. Se resuelve invalidando/vaciando líneas desde el SO, usando buffers no cacheables, o con hardware que espía ( *snoop* ) las transferencias DMA.

71 Práctico Carter cap. 11 §11.8

Un disco gira a 7200 r/min, tiene tiempo medio de búsqueda ( *seek* ) de 8 ms, 500 sectores de 512 B por pista y una sobrecarga del controlador de 0.2 ms. Calcule el tiempo medio para leer un sector. ¿Qué componente domina?

Solución paso a paso

1. **Rotación:** 60 s / 7200 = 8.333 ms por vuelta.
2. **Latencia rotacional media:** media vuelta = **4.167 ms** .
3. **Transferencia:** 8.333 ms / 500 = **0.0167 ms** .
4. **Total:** 8 + 4.167 + 0.0167 + 0.2 ≈ **12.38 ms** .
5. **Dominan** la búsqueda y la latencia rotacional (≈ 98 %); por eso conviene leer muchos sectores contiguos por acceso y planificar las solicitudes para reducir los desplazamientos del cabezal.

72 Práctico Carter cap. 11 §11.8.2

El cabezal de un disco está en la pista 50 y se movía hacia pistas mayores. La cola de solicitudes es: `82, 17, 43, 140, 24, 16, 190` . Calcule el número total de pistas recorridas con: a) **FCFS** ; b) **SSTF** ; c) **LOOK** .

Solución paso a paso

1. **FCFS:** 50→82 (32) →17 (65) →43 (26) →140 (97) →24 (116) →16 (8) →190 (174) = **518 pistas** .
2. **SSTF** (siempre la más cercana): 50→43 (7) →24 (19) →17 (7) →16 (1) →82 (66) →140 (58) →190 (50) = **208 pistas** . Riesgo: inanición de solicitudes lejanas.
3. **LOOK** (sube hasta la última solicitud y luego baja): 50→82 (32) →140 (58) →190 (50) →43 (147) →24 (19) →17 (7) →16 (1) = **314 pistas** . Evita la inanición y da tiempos más predecibles.
4. **Comparación:** SSTF &lt; LOOK &lt; FCFS en recorrido para esta cola; FCFS es el más simple de implementar.

H

## Multiprocesadores

Arquitectura · cap. 12 · ejercicios 73-80

73 Teórico Carter cap. 12 §12.3

¿Qué es la **aceleración (speedup)** en un multiprocesador y cuáles son las tres razones principales por las que suele ser menor que lineal? Explique dos causas de **aceleración superlineal** .

Solución paso a paso

1. **Speedup:** S(n) = T(1 procesador) / T(n procesadores) del mismo tipo; ideal (lineal) S = n.
2. **Sub-lineal:** (1) comunicación entre procesadores para intercambiar valores; (2) sincronización (p. ej. barreras entre fases); (3) desbalance de carga: algunos procesadores terminan antes y quedan ociosos.
3. **Superlineal:** (1) mayor caché total: la porción de datos de cada procesador cabe en su caché, reduciendo la latencia media; (2) mejor estructura: algunos algoritmos de búsqueda hacen menos trabajo total en paralelo porque descartan posibilidades antes.

74 Práctico Carter cap. 1 §1.8 y cap. 12 §12.3

El 90 % del tiempo de un programa es perfectamente paralelizable y el 10 % es secuencial. Usando la ley de Amdahl calcule la aceleración y la eficiencia (S/n) con 8 y con 64 procesadores. ¿Cuál es la aceleración máxima posible?

Solución paso a paso

1. **Fórmula:** S = 1 / [(1 − f) + f/n], con f = 0.9.
2. **n = 8:** 1 / (0.1 + 0.1125) = 1 / 0.2125 ≈ **4.71** ; eficiencia 4.71/8 ≈ **58.8 %** .
3. **n = 64:** 1 / (0.1 + 0.01406) ≈ **8.77** ; eficiencia ≈ **13.7 %** .
4. **Máximo (n → ∞):** 1 / 0.1 = **10** . La parte secuencial limita la escalabilidad.

75 Práctico Carter cap. 12 §12.3.1

Un programa tarda 100 s en un procesador. En 4 procesadores el trabajo se divide en partes de 30, 25, 25 y 20 s, y al final hay una fase de sincronización/comunicación de 5 s. a) ¿Cuál es el tiempo paralelo, la aceleración y la eficiencia? b) ¿Cuánto se ganaría con un balance perfecto (y la misma sincronización)?

Solución paso a paso

1. **Tiempo paralelo:** lo determina el procesador más lento: 30 + 5 = **35 s** .
2. **Aceleración:** 100/35 ≈ **2.86** ; eficiencia 2.86/4 ≈ **71.4 %** .
3. **Balance perfecto:** 25 + 5 = 30 s → S ≈ 3.33 (83 %). Sin la sincronización sería 4 (ideal).
4. **Conclusión:** el desbalance cuesta ~0.5 de aceleración y la comunicación otro ~0.67.

76 Teórico Carter cap. 12 §12.4-12.7

Compare: a) multiprocesadores de memoria **centralizada** vs **distribuida** ; b) los modelos de programación de **paso de mensajes** vs **memoria compartida** . ¿Cuándo conviene cada uno?

Solución paso a paso

1. **Centralizada:** una sola memoria para todos; simple y sin copias múltiples en memoria, pero su ancho de banda no crece con los procesadores y la latencia de red se suma a cada acceso. Conviene con pocos procesadores (con cachés locales).
2. **Distribuida:** cada procesador tiene su memoria local; más ancho de banda total y menor latencia local, pero acceder a datos remotos requiere comunicación. Necesaria con muchos procesadores.
3. **Paso de mensajes:** comunicación explícita con SEND/RECEIVE; cada procesador tiene su propio espacio de direcciones; no hay problema de coherencia; el programador maneja la distribución de datos.
4. **Memoria compartida:** un único espacio de direcciones, comunicación implícita con cargas/almacenamientos; más fácil de programar, pero el hardware debe garantizar coherencia y consistencia.

77 Práctico Carter cap. 12 §12.5

Se suman 1 000 000 de números en 4 procesadores de un sistema de paso de mensajes. Cada suma tarda 1 ns y enviar un mensaje con un resultado parcial tarda 5 µs (un procesador recibe un mensaje a la vez). a) Escriba un pseudocódigo con SEND/RECEIVE. b) Calcule la aceleración con reducción lineal (todos envían a P0). c) Calcule la aceleración con reducción en árbol.

Solución paso a paso

1. **Pseudocódigo:** `// Pi tiene su cuarta parte local (250 000 elementos) suma = Σ local[k] if (i != 0) SEND(suma, P0) else for j = 1..3 { RECEIVE(buf); suma += buf }`
2. **Secuencial:** 10⁶ × 1 ns = 1000 µs. **Local:** 250 000 × 1 ns = 250 µs.
3. **Lineal:** P0 recibe 3 mensajes uno tras otro: 3 × 5 µs = 15 µs (+3 ns) → 265 µs → S = 1000/265 ≈ **3.77** .
4. **Árbol:** paso 1: P1→P0 y P3→P2 en paralelo (5 µs); paso 2: P2→P0 (5 µs) → 260 µs → S ≈ **3.85** . Con P procesadores, la reducción en árbol requiere log₂P pasos en vez de P − 1.

78 Práctico Carter cap. 12 §12.6.1-12.6.2

Dos procesadores comparten memoria; inicialmente A = B = 0.

```
P1:  A = 1;        P2:  B = 1;
     print(B);          print(A);
```

a) Bajo **consistencia fuerte (secuencial)** , ¿qué pares de valores impresos (P1, P2) son posibles? b) ¿Por qué (0, 0) podría aparecer con un modelo relajado y qué debe hacer el programador en ese caso?

Solución paso a paso

1. **Consistencia secuencial:** el resultado debe ser igual a algún intercalado de las operaciones respetando el orden de programa de cada procesador.
2. **Intercalados:** si P1 completa todo antes que P2 → (0, 1); si P2 completa antes → (1, 0); si las dos escrituras ocurren antes de ambas lecturas → (1, 1). **(0, 0) es imposible** : requeriría que cada lectura ocurra antes de la escritura del otro, y a la vez cada escritura antes de su propia lectura, un ciclo contradictorio.
3. **Relajado:** el hardware puede permitir que una lectura se adelante a una escritura anterior (p. ej. con buffers de escritura), y ambos ven 0. El programador debe insertar operaciones de sincronización o barreras de memoria ( *fences* ) que obliguen a que la memoria sea consistente en ese punto.

79 Práctico Carter cap. 12 §12.6.4 (MESI)

Un sistema de 3 procesadores con cachés usa el protocolo **MESI** sobre un bus. La línea X no está en ninguna caché. Complete el estado de X en cada caché tras cada operación e indique la acción en el bus:

1) P1 lee X; 2) P2 lee X; 3) P1 escribe X; 4) P3 lee X; 5) P2 escribe X; 6) P1 lee X.

Solución paso a paso

1. **Recordar:** M = modificado (única copia, sucia); E = exclusivo (única copia, limpia); S = compartido; I = inválido.
2. **Tabla:** `Operación P1 P2 P3 Acción en el bus 1) P1 lee X E I I lectura; memoria responde, nadie más la tiene 2) P2 lee X S S I lectura; P1 pasa de E a S 3) P1 escribe M I I invalidación (P2 → I) 4) P3 lee X S I S lectura; P1 aporta el dato y lo escribe en memoria 5) P2 escribe I M I lectura exclusiva/invalidación (P1, P3 → I) 6) P1 lee X S S I lectura; P2 escribe la línea en memoria y pasa a S`
3. **Por qué E:** en el paso 1, al ser la única copia, P1 podría escribir después sin enviar invalidación (E → M en silencio). Distinguir E de M indica si la memoria está actualizada: una línea E puede descartarse; una M debe escribirse de vuelta.

80 Práctico Carter cap. 12 §12.6.5

En un multiprocesador de memoria compartida basado en bus, el bus ofrece 3.2 GB/s. Cada procesador hace 10⁹ referencias a memoria por segundo, con 0.5 % de fallos de caché y líneas de 64 bytes. a) ¿Cuánto ancho de banda de bus consume cada procesador? b) ¿Cuántos procesadores saturan el bus? c) ¿Qué alternativa permite escalar a más procesadores?

Solución paso a paso

1. **Por procesador:** 10⁹ × 0.005 × 64 B = **320 MB/s** .
2. **Saturación:** 3.2 GB/s / 0.32 GB/s = **10 procesadores** (en la práctica menos, por el tráfico de coherencia, escrituras de vuelta y arbitración).
3. **Alternativa:** el ancho de banda del bus no crece con los procesadores; para escalar se usan redes punto a punto con memoria distribuida y coherencia basada en **directorios** en lugar de espionaje ( *snooping* ) por bus.

I

## Administración de procesos

Sistemas Operativos · cap. 2 · ejercicios 81-90

81 Teórico SO cap. 2 (introducción), §2.6

Defina **programa** , **proceso** e **hilo** . Clasifique los sistemas operativos en monoproceso-monohilo, multiproceso-monohilo y multiproceso-multihilo con un ejemplo de cada uno. ¿Qué información guarda el **PCB** (Process Control Block)?

Solución paso a paso

1. **Programa:** conjunto estático de instrucciones (en un archivo). **Proceso:** el programa en ejecución, entidad dinámica con su código, datos, recursos asignados y uno o más hilos. **Hilo:** flujo de ejecución dentro del proceso con su propio PC, registros y pila; comparte memoria y recursos con los demás hilos del proceso ("proceso ligero").
2. **Clasificación:** monoproceso-monohilo: DOS (un proceso corre hasta terminar). Multiproceso-monohilo: Unix clásico (el proceso es la unidad de asignación de recursos y de planificación). Multiproceso-multihilo: Windows 2000, Solaris (recursos por proceso, CPU por hilos).
3. **PCB:** estado del proceso e información de planificación (prioridad, tiempos), información de administración de memoria, estado del hardware al momento de la interrupción (PC, registros), información de señales y de control de acceso.

82 Teórico SO cap. 2 §2.1

Describa los tres niveles de planificación: **largo plazo** , **mediano plazo** y **corto plazo** . ¿Qué objetivo tiene cada uno? ¿Por qué cambiar entre hilos de un mismo proceso es más barato que cambiar entre procesos?

Solución paso a paso

1. **Largo plazo (job scheduler):** decide qué trabajos entran a competir por recursos; mantiene un número adecuado de procesos activos (muy pocos → CPU ociosa; demasiados → sobrecarga de memoria).
2. **Mediano plazo (swapper):** saca y mete procesos de memoria (swapping) para que compartan el sistema más procesos de los que caben en memoria física.
3. **Corto plazo (dispatcher):** asigna la CPU a un proceso listo en memoria, normalmente por un tiempo máximo (quantum).
4. **Hilos:** los hilos de un mismo proceso comparten espacio de direcciones y recursos, así que el cambio solo guarda/restaura PC, registros y pila; no hay que cambiar el mapa de memoria (tabla de páginas, TLB) ni otros recursos.

83 Práctico SO cap. 2 §2.2, Fig. 2-1

Usando el modelo de 7 estados (Retenido, Listo, Ejecutando, Bloqueado, Intercambiado-Listo, Intercambiado-Bloqueado, Terminado), indique el estado de un proceso tras cada evento:

1) se crea; 2) el planificador de largo plazo lo activa y hay memoria disponible; 3) el despachador lo elige; 4) solicita una lectura de disco; 5) el swapper lo saca de memoria; 6) termina la E/S; 7) hay memoria y se trae de vuelta; 8) se despacha; 9) se agota su quantum (TRO); 10) se despacha; 11) termina normalmente.

Solución paso a paso

1. 1) **Retenido** (todo proceso nuevo entra aquí).
2. 2) **Listo** (Retenido → Listo; sin memoria iría a Intercambiado-Listo).
3. 3) **Ejecutando** .
4. 4) **Bloqueado** (Ejecutando → Bloqueado, espera la E/S).
5. 5) **Intercambiado-Bloqueado** .
6. 6) **Intercambiado-Listo** (el evento ocurre, pero sigue fuera de memoria; no puede recibir CPU).
7. 7) **Listo** .
8. 8) **Ejecutando** .
9. 9) **Listo** (interrupción del temporizador → planificador de corto plazo).
10. 10) **Ejecutando** . 11) **Terminado** (se mantiene el registro, p. ej. "zombie" en Unix, hasta que el padre recoja su información).

84 Teórico SO cap. 2 §2.3-2.4.6

a) Defina utilización de CPU, throughput, tiempo de retorno (turnaround), tiempo de espera y tiempo de respuesta. Dé un ejemplo de dos criterios contradictorios. b) Diferencie planificación **apropiativa** y **no apropiativa** . c) Explique cómo funcionan las **colas multinivel con retroalimentación** (MFQ) y por qué favorecen a los procesos limitados por E/S.

Solución paso a paso

1. **Criterios:** utilización = % del tiempo que la CPU ejecuta procesos; throughput = procesos completados por unidad de tiempo; retorno = fin − llegada; espera = tiempo en cola de listos (retorno − ejecución − E/S); respuesta = tiempo hasta que el sistema empieza a responder. **Contradicción:** un quantum pequeño mejora la respuesta pero aumenta los cambios de contexto y baja el throughput/utilización; favorecer trabajos cortos baja el retorno medio pero perjudica la equidad (inanición).
2. **No apropiativa:** el proceso conserva la CPU hasta bloquearse o terminar (FCFS, SJF). **Apropiativa:** el SO puede quitarle la CPU (RR, SRT, prioridad apropiativa); necesaria en sistemas interactivos.
3. **MFQ:** varias colas; los nuevos entran a la más alta (quantum pequeño). Si agotan el quantum bajan de nivel (quanta mayores); si se bloquean antes, suben o vuelven arriba. Se elige siempre de la cola no vacía más alta. Los procesos con E/S frecuente se bloquean antes de agotar el quantum, permanecen arriba y obtienen prioridad; los limitados por CPU bajan, reciben quanta largos y pueden sufrir inanición (se remedia subiéndolos tras cierto tiempo de espera, *aging* ).

85 Práctico SO cap. 2 §2.4.1, §2.5

Para los procesos de la tabla, aplique **FCFS** . Dibuje el diagrama de Gantt y calcule el tiempo de retorno y de espera de cada proceso, sus promedios y el throughput.

| Proceso   |   Llegada |   Ráfaga de CPU |
|-----------|-----------|-----------------|
| A         |         0 |               8 |
| B         |         1 |               4 |
| C         |         2 |               9 |
| D         |         3 |               5 |

Solución paso a paso

1. **Orden de llegada:** A, B, C, D (no apropiativo). A *0* B *8* C *12* D *21 26*
2. **Retorno** (fin − llegada): A 8 − 0 = 8; B 12 − 1 = 11; C 21 − 2 = 19; D 26 − 3 = 23 → promedio 61/4 = **15.25** .
3. **Espera** (retorno − ráfaga): A 0; B 7; C 10; D 18 → promedio 35/4 = **8.75** .
4. **Throughput:** 4 procesos / 26 unidades ≈ 0.154 procesos por unidad (6.5 unidades por proceso).

86 Práctico SO cap. 2 §2.4.2, §2.5

Repita el ejercicio anterior con **SJF** (Shortest Job First, no apropiativo; empates por FCFS).

| Proceso   |   Llegada |   Ráfaga de CPU |
|-----------|-----------|-----------------|
| A         |         0 |               8 |
| B         |         1 |               4 |
| C         |         2 |               9 |
| D         |         3 |               5 |

Solución paso a paso

1. **t = 0:** solo está A → ejecuta A hasta t = 8 (no apropiativo).
2. **t = 8:** listos B (4), C (9), D (5) → B (8-12); luego D (12-17); luego C (17-26). A *0* B *8* D *12* C *17 26*
3. **Retorno:** A 8; B 11; C 26 − 2 = 24; D 17 − 3 = 14 → promedio 57/4 = **14.25** .
4. **Espera:** A 0; B 7; C 15; D 9 → promedio 31/4 = **7.75** .

87 Práctico SO cap. 2 §2.4.3, §2.5

Repita con **SRT** (Shortest Remaining Time, apropiativo).

| Proceso   |   Llegada |   Ráfaga de CPU |
|-----------|-----------|-----------------|
| A         |         0 |               8 |
| B         |         1 |               4 |
| C         |         2 |               9 |
| D         |         3 |               5 |

Solución paso a paso

1. **t = 0:** A comienza (restan 8).
2. **t = 1:** llega B (4) &lt; resto de A (7) → B se apropia de la CPU.
3. **t = 2:** llega C (9); B tiene 3 → sigue B. **t = 3:** llega D (5); B tiene 2 → sigue B hasta t = 5.
4. **t = 5:** A (7), C (9), D (5) → D (5-10); luego A (10-17); luego C (17-26). A *0* B *1* D *5* A *10* C *17 26*
5. **Retorno:** A 17; B 5 − 1 = 4; C 24; D 10 − 3 = 7 → promedio 52/4 = **13** .
6. **Espera:** A 9; B 0; C 15; D 2 → promedio 26/4 = **6.5** (el menor de los algoritmos vistos, a costa de posible inanición de trabajos largos).

88 Práctico SO cap. 2 §2.4.4

Repita con **Round Robin** con quantum q = 3. Convención: un proceso que llega en el mismo instante en que otro es expulsado entra a la cola antes que el expulsado. Calcule además el tiempo de respuesta (primera ejecución − llegada).

| Proceso   |   Llegada |   Ráfaga de CPU |
|-----------|-----------|-----------------|
| A         |         0 |               8 |
| B         |         1 |               4 |
| C         |         2 |               9 |
| D         |         3 |               5 |

Solución paso a paso

1. **Evolución de la cola:** `t=0 A ejecuta 0-3 (resta 5); llegan B(1), C(2), D(3); cola: B C D A t=3 B 3-6 (resta 1) cola: C D A B t=6 C 6-9 (resta 6) cola: D A B C t=9 D 9-12 (resta 2) cola: A B C D t=12 A 12-15 (resta 2) cola: B C D A t=15 B 15-16 termina cola: C D A t=16 C 16-19 (resta 3) cola: D A C t=19 D 19-21 termina cola: A C t=21 A 21-23 termina cola: C t=23 C 23-26 termina` A *0* B *3* C *6* D *9* A *12* B *15* C *16* D *19* A *21* C *23 26*
2. **Retorno:** A 23; B 15; C 24; D 18 → promedio 80/4 = **20** .
3. **Espera:** A 15; B 11; C 15; D 13 → promedio 54/4 = **13.5** .
4. **Respuesta:** A 0; B 2; C 4; D 6 → promedio **3** . RR tiene peor retorno medio pero mucha mejor respuesta: por eso se usa en sistemas de tiempo compartido (ignorando aquí el costo del cambio de contexto).

89 Práctico SO cap. 2 §2.4.5

Con los mismos tiempos de llegada y ráfagas, aplique **prioridad apropiativa** (número menor = mayor prioridad): A = 2, B = 3, C = 1, D = 4. Calcule retorno y espera promedio. ¿Qué problema puede sufrir D y cómo se mitiga?

| Proceso   |   Llegada |   Ráfaga |   Prioridad |
|-----------|-----------|----------|-------------|
| A         |         0 |        8 |           2 |
| B         |         1 |        4 |           3 |
| C         |         2 |        9 |           1 |
| D         |         3 |        5 |           4 |

Solución paso a paso

1. **t = 0:** A. **t = 1:** B (3) no supera a A (2). **t = 2:** C (1) se apropia; A queda con 6.
2. **C** ejecuta 2-11; luego el más prioritario es A (11-17), después B (17-21) y D (21-26). A *0* C *2* A *11* B *17* D *21 26*
3. **Retorno:** A 17; B 20; C 9; D 23 → promedio 69/4 = **17.25** .
4. **Espera:** A 9; B 16; C 0; D 18 → promedio 43/4 = **10.75** .
5. **Problema:** D (prioridad más baja) puede sufrir **inanición** si siguen llegando procesos de mayor prioridad. Se mitiga con **envejecimiento** ( *aging* ): aumentar gradualmente la prioridad de los procesos que llevan mucho tiempo esperando.

90 Práctico SO cap. 2 §2.4.2

SJF en sistemas interactivos estima la siguiente ráfaga con el promedio exponencial e n+1 = α·t n + (1 − α)·e n . Con α = 0.5, estimación inicial e 0 = 10 y ráfagas reales t = 6, 4, 6, 4, 13, calcule e 1 ... e 5 . ¿Qué significan α = 0 y α = 1?

Solución paso a paso

1. e₁ = 0.5·6 + 0.5·10 = **8**
2. e₂ = 0.5·4 + 0.5·8 = **6**
3. e₃ = 0.5·6 + 0.5·6 = **6**
4. e₄ = 0.5·4 + 0.5·6 = **5**
5. e₅ = 0.5·13 + 0.5·5 = **9** : la estimación reacciona al cambio de comportamiento, pero suavizado.
6. **α = 0:** se ignora la ráfaga más reciente (la estimación nunca cambia). **α = 1:** solo cuenta la última ráfaga. Valores intermedios ponderan exponencialmente menos las ráfagas antiguas.
