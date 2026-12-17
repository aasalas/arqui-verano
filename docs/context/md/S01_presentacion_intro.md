<!-- Fuente: docs/context/presentaciones/Semana_1/presentacion_intro.pdf | Docling, ocr=True -->
# presentacion_intro

## Página 1

## EL4314 Arquitectura de Computadoras

## Profesor:

·

·

·

·

Dr. Ronny García Ramírez

Correo electrónico: rgarcia@tec.ac.cr

Horario de consulta: Martes y Jueves 5:00pm-6:00pm.

Oficina: Edificio K1. Oficina 320.

---

## Página 2

<!-- figura -->

| Actividad      |   Porcentaje | Fecha   |
|----------------|--------------|---------|
| Proyecto 1     |           10 |         |
| Proyecto 2     |           10 |         |
| Quices         |           25 |         |
| Examen parcial |           25 | (J) S9  |
| Examen final   |           30 | (J) S18 |

---

## Página 3

·

·

·

Nombre

Pasatiempo

Expectativa del Curso.

## ¡MUCHO GUSTO!

<!-- figura -->

---

## Página 4

## Arquitectura de Computadoras

<!-- figura -->

- l La ciencia de la computación no trata sobre las computadoras más de lo que la astronomía trata sobre los telescopios. Edsger Wybe Dijkstra

---

## Página 5

## Introducción a las Computadoras Modernas

<!-- figura -->

Historia de las computadoras mecánicas:

- -La 'máquina diferencial' de Charles Babbage (alrededor de 1820), una calculadora mecánica para tabular funciones polinomiales.
- -El ingeniero Herman Hollerith desarrolló un mecanismo en 1889 que usaba conexiones eléctricas y tarjetas perforadas para registrar información.
- -La máquina 'Enigma', modificada por Alan Turing y Gordon Welchman, se usó durante la Segunda Guerra Mundial para desencriptar códigos nazis.

---

## Página 6

## La Máquina de Turing

Es un modelo matemático de computación que define una máquina abstracta para manipular símbolos en una cinta de acuerdo con una tabla de reglas.

- Propuesta en 1936 por Alan Turing para probar las propiedades del cálculo en general y sus limitaciones.
- -Componentes básicos:

Q = {A, B, C, H} Conjunto de estados.

```
= {0, 1, K} Alfabeto b = K Simbolo de entrada en blanco ∑ = {1,0} Simbolos de entrada Qo = A Estado inicial S = H Estado de Parada = Funci6n de transicion
```

Table 1: Ejemplo de una la tabla de transicion para una maquina de Turing la cual que toma un numero, lo multiplica por ocho y le suma uno

| Estado Actual   | Simbolo Leido   |   Escribe | Se Mueve   | Estado Siguiente   |
|-----------------|-----------------|-----------|------------|--------------------|
| A               | 0               |         0 | Derecha    | A                  |
| A               | 1               |         1 | Derecha    | A                  |
| A               | K               |         0 | Derecha    | B                  |
| B               | 0               |         0 | Derecha    | C                  |
| B               | 1               |         0 | Derecha    | C                  |
| B               | K               |         0 | Derecha    | C                  |
| C               | 0               |         1 | Derecha    | H                  |
| C               | 1               |         1 | Derecha    | H                  |
| C               | K               |         1 | Derecha    | H                  |

- La **completitud de Turing** es la capacidad de un sistema de instrucciones para simular una máquina de Turing.

---

## Página 7

## ¿Qué pasa cuando se enciende una computadora?

Al encender una computadora, el procesador salta a una dirección por defecto para ejecutar la primera instrucción.

- Esta instrucción ejecuta el **BIOS** (Basic Input Output System) o el **UEFI** (Interfaz de firmware extensible unificada).
- El BIOS/UEFI inicializa y prueba los componentes de hardware básicos, y luego carga un gestor de arranque o el sistema operativo.

<!-- figura -->

---

## Página 8

## El sistema Operativo

- El **Sistema Operativo (OS)** es una capa de software que administra recursos como periféricos, memoria y ejecución de tareas. DIGITS LETTERS CHARACTERS SPICIAL PEINTEO
- Tareas del OS:
- -Administración de recursos
- -Creación y ejecución de programa
- -Acceso a componentes de entrada/salida
- -Acceso controlado a archivos
- -Detección y manejo de errores
- -Medición de rendimiento

<!-- figura -->

<!-- figura -->

---

## Página 9

## Interfaces del Sistema Operativo

Dos interfaces clave son la **ABI** (Interfaz Binaria de Aplicación) y la

- **API** (Interfaz de Programación de Aplicaciones).
- -La **ABI** define cómo se accede a las rutinas en código de máquina.
- -La **API** define este acceso en el código fuente, que es de alto nivel y legible para humanos.

<!-- figura -->

---

## Página 10

·

<!-- figura -->

- El enlace ('linking') une el código objeto con piezas externas, como bibliotecas estáticas o dinámicas.

## Ejecución de un programa de computadora

## Lenguajes compilados:

- -Requieren un proceso de traducción del código fuente a lenguaje de máquina.
- -El proceso de compilación tiene cuatro etapas:
- -pre -procesamiento,
- -compilación,
- -Ensamblaje
- -Enlace.

---

## Página 11

## Ejecución de un programa de computadora

## Lenguajes interpretados:

- -Requieren de un interprete, el cual es en sí mismo un programa compilado.

<!-- figura -->

---

## Página 12

## Arquitectura vs. Micro-arquitectura

- La arquitectura se refiere a las características visibles para el programador, con impacto directo en la ejecución de programas.
- -Se define por la Arquitectura del Conjunto de Instrucciones (ISA), que establece formatos de instrucción, registros y sus efectos.
- La micro -arquitectura o organización son las características del hardware no visibles para el programador, pero que afectan el rendimiento.
- Ejemplo: Diferentes generaciones de procesadores Intel y AMD pueden mantener la misma arquitectura x86, pero tener micro -arquitecturas distintas para mejorar el rendimiento.

---

## Página 13

## ISA: RISC vs. CISC

## · CISC (Complex Instruction Set Computer):

- -Conjuntos de instrucciones complejos para reducir el número de instrucciones y el tamaño del programa.
- -El hardware es más complejo, lo que puede resultar en un tiempo de ciclo más largo.
- RISC (Reduced Instruction Set Computer):
- -Conjuntos de instrucciones más simples que permiten velocidades de reloj más altas y más instrucciones en el mismo tiempo.
- -Se basan en arquitecturas de carga-almacenamiento ('load-store'), donde solo las instrucciones de carga y almacenamiento pueden acceder a la memoria.
- La mayoría de las nuevas ISA son RISC, pero la arquitectura CISC x86 de Intel sigue siendo dominante (por ahora...).

---

## Página 14

## Micro -código

La lógica de control en los microprocesadores se diseña usando una máquina de estados micro-programada.

- El micro -código se ejecuta según la instrucción a ejecutar.
- Permite corregir errores en la ejecución de instrucciones sin cambiar el hardware.
- La diferencia entre RISC y CISC puede resumirse en tener secciones de micro -código más largas en CISC para ejecutar instrucciones más complejas.

---

## Página 15

## Tipos de Arquitecturas del Set de Instrucciones (ISA)

Se pueden clasificar según el almacenamiento interno de datos:

pilas, acumuladores o registros.

- Ejemplo de la operación $C=A+B$:
- -Pila: argumentos implícitos en la cima de la pila.
- -Acumulador: un operando implícito (el acumulador), el otro explícito.
- -Registro: todos los argumentos son explícitos, ya sean registros o posiciones de memoria.
- La arquitectura de registro se subdivide en registro-memoria (accede a memoria en cualquier instrucción) y cargaalmacenamiento (accede a memoria solo con instrucciones de carga y almacenamiento).

---

## Página 16

## Tipos de Arquitecturas del Set de Instrucciones (ISA)

<!-- figura -->

---

## Página 17

## Introducción a los Ensambladores

Un lenguaje ensamblador utiliza nemónicos que facilitan la traducción del código a lenguaje de máquina.

- La codificación de las instrucciones depende de las características del ISA, como la longitud fija (RISCV) o variable (X86).
- Tipos de instrucciones según su funcionalidad:
- -Procesamiento de datos: cálculos aritméticos, lógicos o de conversión.
- -Almacenamiento de datos: almacenamiento en memoria.
- -Movimiento de datos: comunicación con periféricos.
- -Control: alteran el flujo del programa (Branches y Jumps).

---

## Página 18

## Ejemplo: RISCV

Tipo R (Instrucciones ALU Registro-Registro): Estas instrucciones realizan operaciones aritméticas y lógicas con los valores de los registros. Típicamente, involucran dos registros de origen (rs1, rs2), un registro de destino (rd), y códigos de función (funct3, funct7) para especificar la operación. Ejemplos incluyen ADD, SUB, AND, y OR.

Tipo J (Instrucciones de Salto): Se utilizan para saltos incondicionales a una dirección de memoria específica. La instrucción JAL (Jump and Link) es una instrucción de tipo J que también guarda la dirección de la siguiente instrucción en un registro (generalmente x1 o ra). La dirección de destino se calcula típicamente sumando un valor inmediato al contador de programa (PC).

Tipo B (Instrucciones de Salto Condicional): Se utilizan para saltos condicionales, lo que significa que el programa saltará a una ubicación diferente si se cumple una condición. También involucran dos registros de origen (rs1, rs2) para la comparación y un valor inmediato de 12 bits para calcular la dirección de destino. Ejemplos incluyen BEQ (salto si es igual) y BNE (salto si no es igual).

---

## Página 19

## Ejemplo: RISCV

Tipo I (Instrucciones con Inmediato): Estas instrucciones realizan operaciones con un registro de origen (rs1) y un valor inmediato de 12 bits. El resultado se almacena en el registro de destino (rd). Las instrucciones de carga (como LW, LH) también son de este tipo, calculando la dirección de memoria al sumar el valor inmediato a la dirección base del registro rs1.

Tipo S (Instrucciones de Almacenamiento): Utilizadas para almacenar un valor desde un registro de origen (rs2) en una dirección de memoria específica. La dirección se calcula sumando el valor de un registro base (rs1) con un valor inmediato de 12 bits. Un ejemplo común es SW (Store Word).

Tipo U (Instrucciones de Inmediato Superior): Estas instrucciones usan un valor inmediato de 20 bits y son útiles para cargar constantes de 32 bits. La instrucción LUI (Load Upper Immediate) carga este valor inmediato en la parte superior de un registro de destino (rd), rellenando los 12 bits inferiores con ceros. La instrucción AUIPC (Add Upper Immediate to PC) también usa un inmediato de 20 bits, pero lo suma al contador de programa (PC) y guarda el resultado en un registro de destino.

---

## Página 20

## Ejemplo: RISCV

| 31                       | 30                       | 2524                     | 21                       | 20                       | 19             | 15 14          | 1211           | 8              | 7                    | 9                    |         |
|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|----------------|----------------|----------------|----------------|----------------------|----------------------|---------|
| funct7 rs2               | funct7 rs2               | funct7 rs2               | funct7 rs2               | funct7 rs2               | rs1            | rs1            | funct3         | funct3         | P.1 opcode           | P.1 opcode           | R-type  |
| imm[11:0]                | imm[11:0]                | imm[11:0]                | imm[11:0]                | imm[11:0]                | rs1            | rs1            | funct3         | funct3         | p.1 opcode           | p.1 opcode           | I-type  |
| imm[11:5] rs2            | imm[11:5] rs2            | imm[11:5] rs2            | imm[11:5] rs2            | imm[11:5] rs2            | rs1            | rs1            | funct3 imm     | funct3 imm     | 4:0 opcode           | 4:0 opcode           | S-type  |
| imm[12] imm[10:5] rs2    | imm[12] imm[10:5] rs2    | imm[12] imm[10:5] rs2    | imm[12] imm[10:5] rs2    | imm[12] imm[10:5] rs2    | rs1            | rs1            | funct3 imm     | funct3 imm     | [4:1] imm[11] opcode | [4:1] imm[11] opcode | SB-type |
| imm[31:12] p.1           | imm[31:12] p.1           | imm[31:12] p.1           | imm[31:12] p.1           | imm[31:12] p.1           | imm[31:12] p.1 | imm[31:12] p.1 | imm[31:12] p.1 | imm[31:12] p.1 | opcode               | opcode               | U-type  |
| imm[20] imm[10:1] imm 11 | imm[20] imm[10:1] imm 11 | imm[20] imm[10:1] imm 11 | imm[20] imm[10:1] imm 11 | imm[20] imm[10:1] imm 11 | imm[19:12      | imm[19:12      |                |                | p.1 opcode           | p.1 opcode           | UJ-type |

---

## Página 21

## Modos de Direccionamiento

Se refieren a las formas de acceder a los operandos en las instrucciones.

## Modos comunes:

- Inmediato: el operando está dentro de la instrucción.
- Directo: la dirección de memoria está incluida en la instrucción.
- Indirecto: la instrucción apunta a una posición de memoria que contiene la dirección real.
- Por registro: se usa una referencia a un registro interno.
- Por registro indirecto: un registro contiene un puntero a la dirección de memoria.
- Por desplazamiento: una referencia a un registro y un operando inmediato se suman para obtener la dirección.
- Por Pila: utiliza la pila para almacenar la dirección del operando.
