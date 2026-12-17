<!-- Fuente: docs/context/presentaciones/Semana_2/X86/EL4314-ManualApoyoEnsambladorX86.pdf | Docling, ocr=True -->
# EL4314-ManualApoyoEnsambladorX86

## Página 1

<!-- figura -->

<!-- figura -->

Escuela de Ingeniería Electrónica

## Guía de inicio: Lenguaje ensamblador x86\_64 para Linux Parte 1: Ensamblado del primer programa

---

## Página 2

| Tabla de Contenidos:                                                                                                                                                                                                                                                        | Tabla de Contenidos:                                                                                                                                                                                                                                                        |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.  Hardware de un sistema computacional de uso general:                                                                                                                                                                                                                    | .................................................................... 3                                                                                                                                                                                                      |
| 1.1 ¿Cómo determino si mi computadora tiene un microprocesador de 64 bits?: 3                                                                                                                                                                                               | 1.1 ¿Cómo determino si mi computadora tiene un microprocesador de 64 bits?: 3                                                                                                                                                                                               |
| 2.  Sistema operativo – Software del sistema computacional:                                                                                                                                                                                                                 | ................................................................. 4                                                                                                                                                                                                         |
| 2.1 ¿Cómo determino si mi computadora usa un sistema operativo de 64 o de 32 bits?:                                                                                                                                                                                         | 2.1 ¿Cómo determino si mi computadora usa un sistema operativo de 64 o de 32 bits?:                                                                                                                                                                                         |
| 3.  Herramientas para construir un primer programa con ensamblador ..................................................                                                                                                                                                       | 5                                                                                                                                                                                                                                                                           |
| 3.1 ¿Cómo se verifica si un paquete de software está instalado en Linux? ............................................. 5                                                                                                                                                    | 3.1 ¿Cómo se verifica si un paquete de software está instalado en Linux? ............................................. 5                                                                                                                                                    |
| 3.2 ¿Cómo se instala un paquete de software en Linux (Debian/Ubuntu)? .............................................                                                                                                                                                         | 6                                                                                                                                                                                                                                                                           |
| 3.3 ¿Qué paquetes de software necesito instalar para escribir un primer programa usando  ensamblador x86_64? ............................................................................................................................. 7                                | 3.3 ¿Qué paquetes de software necesito instalar para escribir un primer programa usando  ensamblador x86_64? ............................................................................................................................. 7                                |
| NASM – Netwide Assembler: ............................................................................................................... 7                                                                                                                                 | NASM – Netwide Assembler: ............................................................................................................... 7                                                                                                                                 |
| Editor de texto – NANO (o algún otro de preferencia) ........................................................................ 8                                                                                                                                             | Editor de texto – NANO (o algún otro de preferencia) ........................................................................ 8                                                                                                                                             |
| GDB: The GNU Project Debugger 4.  Escribir, ensamblar, enlazar y ejecutar: el primer programa. .............................................................. 9                                                                                                             | ......................................................................................................... 8                                                                                                                                                                 |
| 4.1 Edición del código del programa: .................................................................................................... 10                                                                                                                                | 4.1 Edición del código del programa: .................................................................................................... 10                                                                                                                                |
| ......................................................................................................... 12                                                                                                                                                                | ......................................................................................................... 12                                                                                                                                                                |
| 4.3 Ligar o “Linkear” el programa:                                                                                                                                                                                                                                          | 4.3 Ligar o “Linkear” el programa:                                                                                                                                                                                                                                          |
| Analisis: ¿Qué es un “Segmentation fault”? ...................................................................................... 12                                                                                                                                        | Analisis: ¿Qué es un “Segmentation fault”? ...................................................................................... 12                                                                                                                                        |
| 4.5 Depurar el programa usando GDB:                                                                                                                                                                                                                                         | 4.5 Depurar el programa usando GDB:                                                                                                                                                                                                                                         |
| Manejo del teclado como periférico de entrada: .............................................................................. 20                                                                                                                                            | Manejo del teclado como periférico de entrada: .............................................................................. 20                                                                                                                                            |
| Control de flujo de ejecución del programa: ..................................................................................... 20 ¿Qué es el flujo de ejecución de un programa? ..................................................................................... 20 | Control de flujo de ejecución del programa: ..................................................................................... 20 ¿Qué es el flujo de ejecución de un programa? ..................................................................................... 20 |
| Control de flujo: ..................................................................................................................................... 21                                                                                                                  | Control de flujo: ..................................................................................................................................... 21                                                                                                                  |
| Etiquetas: ........................................................................................................................................... 22                                                                                                                   | Etiquetas: ........................................................................................................................................... 22                                                                                                                   |
| Comparaciones: ................................................................................................................................. 23                                                                                                                         | Comparaciones: ................................................................................................................................. 23                                                                                                                         |
| Saltos: ................................................................................................................................................ 23                                                                                                                 | Saltos: ................................................................................................................................................ 23                                                                                                                 |

---

## Página 3

## 1. Hardware de un sistema computacional de uso general:

El microprocesador es la unidad principal de ejecución en un sistema computacional. Es decir, se encarga de leer instrucciones descritas en el software y ejecutarlas. En las arquitecturas modernas de microprocesadores de propósito general para computadoras de escritorio (típicamente Intel y AMD) se trabaja con microprocesadores de 32 y de 64 bits, es decir, que cada una de las instrucciones o los datos que se intercambian con la memoria tiene un ancho de palabra de 64 bits. La mayoría de paquetes de software operan en un modo de compatibilidad entre 64 y 32 bits, sin embargo hacia futuro se espera que la operación en 32 bits gradualmente sea desplazada por la de 64 bits de forma exclusiva. En este proyecto se parte del hecho que se va a trabajar con arquitectura de hardware de 64 bits exclusivamente.

- 1.1 ¿Cómo determino si mi computadora tiene un microprocesador de 64 bits?:

| Windows                                                                                                                                                                                                                                                                                                                         | Linux                                                                                                                                                                                                                                        |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|   Abrir una consola de comandos (cmd)   Usar el comando “set” y buscar las  entradas:   PROCESSOR_ARCHITECTURE   PROCESSOR_IDENTIFIER   Las entradas deben indicar una  arquitectura de 64 bits, como la  siguiente: PROCESSOR_ARCHITECTURE=AMD64 PROCESSOR_IDENTIFIER=Intel64 Family 6 Model 58 Stepping  9, GenuineIntel |   Abrir una terminal o consola   Usar el comando “lscpu ”   Buscar la entrada CPU op-mode(s) .  Esta debe indicar si el procesador es  capaz de operar en modo de 32 bits, 64  bits o ambos. Por ejemplo: CPU op-mode(s): 32-bit, 64- bit |

---

## Página 4

## 2. Sistema operativo – Software del sistema computacional:

El sistema operativo, es el componente principal de software, que se encarga de administrar los recursos de hardware del sistema computacional y ofrecer a las diferentes aplicaciones de software los mecanismos para utilizarlos. El sistema operativo provee soporte a todas las funcionalidades del sistema de cómputo. Existe mucha variedad de sistemas operativos que se pueden agrupar en 3 grandes familias: Apple, Microsoft y Linux. En este proyecto se va a trabajar con Linux. Cualquier distribución de Linux debe ofrecer las funcionalidades necesarias para realizar el proyecto, sin embargo, las guías de instalación y los ejemplos descritos en este documento se fundamentan en el uso de la distribución Lubuntu (http://lubuntu.net ), y por lo tanto, se recomienda usar una distribución semejante si no se está familiarizado con Linux. Para este curso, se busca desarrollar capacidades de trabajar con el modo de operación de 64 bits. Para lograr esto, es necesario que tanto el microprocesador como el sistema operativo trabajen en 64 bits. Ya se describió la forma en la que se puede determinar si el procesador soporta el modo de operación

de 64bits, ahora se debe averiguar si el sistema operativo funciona en 64 bits.

## 2.1 ¿Cómo determino si mi computadora usa un sistema operativo de 64 o de 32 bits?:

| Windows                                                                                                                                                             | Linux                                                                                                                                                                                                                                                                                                                                                     |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|   Abrir una consola de comandos (cmd)   Usar el comando: wmic os get osarchitecture   La salida del comando debe indicar la  arquitectura: OSArchitecture 64-bit |   Abrir una terminal o consola   Usar el comando “uname -a ”   La información va a indicar la  arquitectura del sistema operativo. Por ejemplo: Linux user-pc 4.4.0-22- generic  #40-Ubuntu SMP Thu May 12  22:03:46 UTC 2016  x86_64 GNU/Linux Nota: Si la arquitectura mostrada es i686 o i686  significa que se tiene instalado un Linux de 32 bits |

---

## Página 5

## 3. Herramientas para construir un primer programa con ensamblador

Se parte del hecho que ya se ha instalado una versión de Linux de 64 bits como base para trabajar. Si no se cuenta con una instalación de Linux nativa en la computadora de trabajo, se puede optar por realizar una instalación nueva sobre una máquina virtual, de manera que desde Windows se tiene acceso a un Linux para realizar las prácticas.

Si se desea utilizar la máquina virtual, puede descargar e instalar en su sistema Windows las siguientes herramientas (todas de uso libre):

| Virtual Box: Sistema para construir y correr máquinas virtuales                    | https://www.virtualbox.org   |
|------------------------------------------------------------------------------------|------------------------------|
| Lubuntu Distribución de Ubuntu Linux de tipo “ligero”                              | http://lubuntu.net/          |
| Ubuntu: Si prefiere una versión más completa de Linux, puede optar por usar Ubuntu | http://www.ubuntu.com/       |

## Los pasos generales son:

1. Instalar Virtual Box
2. Construir una nueva máquina virtual. Se recomienda como mínimo con 1GB de espacio de Disco Duro y 2GB de Memoria RAM.
3. Configurar al menos 1 de los adaptadores de red de la máquina virtual para que funcione en modo NAT, ya que el sistema Linux va a necesitar conexión a Internet para algunas herramientas.
4. Descargar la versión de Linux preferida, como un archivo de imagen (iso)
5. Configurar la máquina virtual para instalar Linux a partir del archivo iso descargado.
6. Instalar Linux en la máquina virtual. Como en cualquier otra versión de Linux, va a ser necesario definir su usuario.
7. Una vez instalado, pruebe su acceso a Linux, y verifique que la máquina virtual tiene acceso a Internet (desde la terminal, ping www.google.com)

## 3.1 ¿Cómo se verifica si un paquete de software está instalado en Linux?

En los sistemas Linux, se incluyen 2 comandos que son de utilidad para determinar si un determinado paquete de software está instalado:

| whereis                                                                                                                                                                                                                                                                                                                                                      | help y/o manpages                                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| “whereis” es un comando que desde la terminal, busca un determinado paquete de software. Cuando lo encuentra, indica el folder o directorio dentro del sistema de archivos donde se encuentra instalado:  user@pc$ whereis nano  user@pc$ nano: /bin/nano Cuando no lo encuentra se indica una ruta en blanco: user@pc$ whereis warcraft  user@pc$ warcraft: | La mayoría de paquetes de software en Linux incluyen una opción de ayuda, que muestra información sobre ¿cómo se usa? Dependiendo de la aplicación, se pueden usar diferentes opciones: -h: Desde la terminal se llama a la aplicación pero con el parámetro “-h” luego de la aplicación. Si la aplicación tiene una opción de ayuda o help, despliega la información. user@pc$ nasm –h  usage: nasm –o[output file] –f [format] … |

---

## Página 6

<!-- figura -->

## 3.2 ¿Cómo se instala un paquete de software en Linux (Debian/Ubuntu)?

En los sistemas Linux basados en distribuciones de Debian y Ubuntu, la instalación de paquetes y herramientas de software se trabaja utilizando el Advanced Packaging Tool o "apt" que es un administrador de paquetes que utiliza la conexión de la computadora a Internet para conectarse a un repositorio, desde el cual descarga todos los componentes de software necesarios para instalar el paquete y sus dependencias.

Entonces, los pasos para instalar un determinado paquete de software son los siguientes:

1. Debe contarse con acceso a Internet.
- a. Se puede verificar con el navegador de internet o bien desde la terminal usando el comando ping a un sitio de internet (ej: ping www.tec.ac.cr)
2. Luego de confirmar el acceso a Internet, se deben actualizar las fuentes desde las que se descargan los paquetes o repositorios.
4. Para esto, se usa el comando apt-get update, precedido por un sudo .
5. El sudo, significa que la siguiente acción se hace como super-usuario, es decir: el usuario comprende que se va a modificar el sistema, y como tal, es probable que se deba ingresar el password del usuario.

```
user@linux$ sudo apt-get update password for user: ****** Hit:1 http://cr.archive.ubuntu.com/ubuntu xenial InRelease Get:2 http://cr.archive.ubuntu.com/ubuntu xenial-updates InRelease [94,5 kB] Get:3 http://security.ubuntu.com/ubuntu xenial-security InRelease [94,5 kB]
```

---

## Página 7

```
Hit:4 http://cr.archive.ubuntu.com/ubuntu xenial-backports InRelease Fetched 189 kB in 0s (238 kB/s) Reading package lists... Done
```

3. Una vez actualizadas las fuentes, se solicita la instalación del paquete de interés usando el comando apt-get install &lt;nombre\_del\_paquete&gt;, igualmente precedido por sudo .

Por ejemplo, para instalar el paquete de software llamado NASM, se utiliza este comando:

```
user@linux$ sudo apt-get install nasm password for user: ****** Reading package lists... Done Building dependency tree
```

Reading state information... Done

…a partir de este momento, se presentan instrucciones para la instalación en la pantalla. Las instrucciones pueden cambiar dependiendo del paquete a instalar

## 3.3 ¿Qué paquetes de software necesito instalar para escribir un primer programa usando ensamblador x86\_64?

Luego de completar la instalación del sistema operativo y familiarizarse un poco con Linux, además de confirmar que la computadora tiene el Hardware y el Software adecuados (64 bits), es necesario instalar 3 herramientas fundamentales:

| Editor Es una herramienta que permite editar archivos para escribir código. Cualquier editor de texto funciona, sin embargo hay algunos que ofrecen más  ventajas que otros. En este tutorial, se utiliza NANO por facilidad de uso y de acceso desde una consola.   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ensamblado r Es la herramienta que toma el código escrito en un archivo y lo convierte a un  archivo objeto o archivo en código máquina, es decir: instrucciones que el  procesador maneja directamente.                                                             |
| Debugger decir: paso por paso, permitiendo visualizar el estado de las diferentes variables,                                                                                                                                                                         |

Para esta guía, se van a utilizar los siguientes paquetes de software:

## NASM – Netwide Assembler:

NASM es una herramienta para ensamblar/desensamblar programas de software en las diferentes arquitecturas de 32 y 64 bits. Opera en sistemas operativos Linux, y es de uso libre, aunque también existe una versión disponible para Windows, pero este curso se enfoca en utilizar Linux como sistema operativo base.

Puede leer más sobre NASM en: http://www.nasm.us/index.php

---

## Página 8

## Editor de texto – NANO (o algún otro de preferencia)

En esta guía, como los ejercicios se manejan desde la línea de comandos (texto solamente, sin ambiente gráfico) se va a utilizar el editor llamado NANO, sin embargo se pueden usar alternativas como VIM, leafpad, gedit, etc.

Para más información sobre NANO, se puede visitar: https://www.nano-editor.org/

<!-- figura -->

## GDB: The GNU Project Debugger

GDB es una herramienta que permite ejecutar paso-a-paso un programa sobre el Linux, con la particularidad de ser ligero, fácil de portar y permite visualizar el estado de diferentes registros, variables y estructuras dentro del microprocesador en cualquier momento.

GDB se puede instalar con las indicaciones en la sección 3.2.

Para más información se puede visitar: https://www.gnu.org/software/gdb/

---

## Página 9

4. Escribir, ensamblar, enlazar y ejecutar: el primer programa.

Para el primer ejemplo, se va a construir un programa simple usando lenguaje ensamblador para arquitectura de 64 bits, que imprime un mensaje predefinido (Hola Mundo!) en la pantalla de la computadora. El primer punto a comprender, es que el microprocesador cuenta con una estructura interna de registros: Cada registro tiene una función específica y almacena un código de operación o un parámetro para ejecutar la operación. En función a los valores almacenados en los registros, cuando el programa haga un llamado al sistema operativo (Linux), este va a asignar recursos del microprocesador para realizar la operación indicada con los parámetros indicados. La siguiente figura muestra los registros existentes en un microprocesador de 64 bits con capacidad de soporte de modo "legacy". Para efectos iniciales, se va a trabajar con los 16 registros de propósito general y en modo de 64 bits, que se detallan en la tabla siguiente.

<!-- figura -->

| Register or Stack                | Legacy and Compatibility Modes         | Legacy and Compatibility Modes   | Legacy and Compatibility Modes   | 64-Bit Mode                                   | 64-Bit Mode   | 64-Bit Mode   |
|----------------------------------|----------------------------------------|----------------------------------|----------------------------------|-----------------------------------------------|---------------|---------------|
|                                  | Name                                   | Number                           | Size (bits)                      | Name                                          | Number        | Size (bits)   |
| General-Purpose Registers (GPRs) | EAX, EBX, ECX, EDX, EBP, ESI, EDL, ESP | 8                                | 32                               | RAX, RBX, RCX, RDX, RBP, RSL, RDI, RSP,R8-R15 | 16            | 9             |
| 128-Bit XMM Registers            | XMM0XMM7                               | CD                               | 128                              | XMMOXMM15                                     | 16            | 128           |
| 64-Bit MMX Registers             | MMXOMMX7                               | CD                               | 64                               | MMXOMMX7                                      |               | 64            |
| x87 Registers                    | FPR0-FPR7                              | CD                               | 80                               | FPR0-FPR7                                     |               | 80            |
| Instruction Pointer              | EIP                                    |                                  | 32                               | RIP                                           |               | t9            |
| Flags                            | EFLAGS                                 |                                  | 32                               | RFLAGS                                        |               | t9            |
| Stack                            |                                        |                                  | 16 or 32                         |                                               |               | 9             |

| Registro   | Registro   | Propósito                                                                          |
|------------|------------|------------------------------------------------------------------------------------|
| #          | Nombre     |                                                                                    |
| 0          | rax        | Registro acumulador: Acarrea el resultado o el código de llamada de sistema a usar |
| 1          | rbx        | Registro base                                                                      |
| 2          | rcx        | 4to Argumento de llamada de sistema / registro contador                            |
| 3          | rdx        | 3er Argumento de llamada de sistema / paso de datos                                |
| 4          | rsi        | 2do Argumento de llamada de sistema                                                |
| 5          | rdi        | 1er Argumento de llamada de sistema                                                |
| 6          | rbp        | Base Pointer – Indica el inicio del segmento de código en el stack                 |
| 7          | rsp        | Stack Pointer – Indica la posición actual de la ejecución en el segmento de código |
| 8          | r8         | Propósito variado                                                                  |
| 9          | r9         | Paso de argumentos adicionales                                                     |
| 10         | r10        | Recolección de resultados                                                          |
| 11         | r11        | Recolección de resultados                                                          |
| 12         | r12        | Recolección de resultados                                                          |
| 13         | r13        | Recolección de resultados                                                          |
| 14         | r14        | Recolección de resultados                                                          |

---

## Página 10

r15

## 4.1 Edición del código del programa:

Un programa en ensamblador de 64 bits debe tener 2 secciones:

- 
- Datos: Donde se definen las constantes que se van a utilizar

Para nuestro ejemplo, vamos a necesitar una constante para almacenar la cadena de texto que deseamos imprimir, y otra constante que almacena el tamaño de esta cadena de texto. Entonces:

```
section .data cons_hola: db 'Hola Mundo!' cons_tamano: equ $-cons_hola
```

-  Código: Donde se definen variables y se escribe de forma ordenada, los valores a cada registro y las invocaciones o llamadas al sistema para realizar las operaciones.
- En este caso, lo que se desea es imprimir, para que Linux interprete adecuadamente la operación imprimir, se debe cargar los registros con esta configuración:
- o rax=1: En rax se almacena el código de la operación que el sistema debe ejecutar. La operación imprimir (sys\_write) es la número 1. La tabla al final del documento muestra los diferentes valores para llamadas de sistema que se pueden usar.
- o rdi=1: En rdi se almacena el primer parámetro, que en este caso es indicar ¿Dónde va a imprimir el sistema? El valor 1, indica la salida por defecto, es decir: la pantalla o consola del sistema.
- o rsi=cons\_hola: En rsi se almacena el segundo argumento, que es la constante donde se definió la cadena de texto a imprimir
- o rdx=cons\_tamano: En rdx se almacena el 3er parámetro, que en este caso indica la cantidad de caracteres que se van a imprimir.

Luego de configurar los registros, se invoca al sistema operativo para que ejecute la operación.

Esto se hace mediante "syscall "

En resumen, el programa quedaría de la siguiente manera:

```
section .data cons_hola: db 'Hola mundo!',0xa cons_tamano: equ $-cons_hola section .text global _start _start: mov rax,1 mov rdi,1 mov rsi,cons_hola mov rdx,cons_tamano syscall
```

Se puede agregar comentarios para hacer que el código sea más fácil de leer. Los comentarios se agregan después de un punto y coma (;). Por ejemplo:

---

## Página 11

```
;--------------------Segmento de datos-------------------;Aqui se declaran las constantes que se van a usar en el programa section .data cons_hola: db 'Hola mundo!',0xa cons_tamano: equ $-cons_hola ;--------------------Segmento de codigo-------------------;Contiene la secuencia de ejecucion del programa ;La ejecucion inicia en "_start", que es una etiqueta o referencia section .text global _start _start: mov rax,1 mov rdi,1 mov rsi,cons_hola mov rdx,cons_tamano syscall
```

El siguiente paso, es ensamblar y ligar el programa para convertirlo en un archivo ejecutable desde el sistema operativo.

## 4.2 Ensamblar:

Luego de editar el archivo donde se escribe el código (ej: hola-mundo.asm) se utiliza NASM para ensamblarlo.

## Debe indicarse:

-  El tipo de sistema de archivos para el que se está compilando.
- o Esto se hace con la opción –f y el valor "elf64 "
-  El archivo ensamblado de salida. Debe ser un archivo de tipo objeto (.o).
- o Por ejemplo: hola-mundo.o
-  El archivo donde está el código en ensamblador que se va a ensamblar
- o Por ejemplo: hola-mundo.asm

Entonces, el proceso de ensamblaje sería:

<!-- figura -->

Si el ensamblaje se hace correctamente, la terminal no debería mostrar errores y se debería crear en el mismo directorio el archivo .o deseado. Recuerde que puede utilizar el comando "ls" para mostrar los archivos existentes en el directorio. Por ejemplo:

```
user@linux:~/Documents/$ ls hola-mundo.asm user@linux:~/Documents/$ nasm -f elf64 -o hola-mundo.o holamundo.asm user@linux:~/Documents/$ ls hola-mundo.asm hola-mundo.o
```

---

## Página 12

## 4.3 Ligar o "Linkear" el programa:

El proceso de ligado o "link" es necesario para obtener un archivo ejecutable a partir del archivo ensamblado (hola-mundo.o)

En Linux esto se logra con el comando "ld", indicando el nombre del ejecutable deseado y el archivo ensamblado que funciona como referencia.

Osea:

```
user@linux$ ld -o hola-ejecutable hola-mundo.o
```

Si el proceso de ligado es correcto, entonces no se presentan mensajes de error en la consola y se genera el archivo ejecutable en el directorio actual. Por ejemplo:

```
user@linux:~/Documents/$ ls hola-mundo.asm hola-mundo.o user@linux:~/Documents/$ ld -o hola-ejecutable hola-mundo.o user@linux:~/Documents/$ ls hola-mundo.asm hola-mundo.o hola-ejecutable
```

## 4.4 Ejecutar el programa:

Finalmente, se tiene un programa ejecutable que se puede lanzar desde la terminal de Linux. Para esto, simplemente se utiliza:

```
./<archivo_ejecutable>
```

Siempre se debe anteponer el ./ para ejecutar un programa desde la terminal. En este caso particular:

```
user@linux:~/Documents/$ ls hola-mundo.asm hola-mundo.o hola-ejecutable user@linux:~/Documents/$ ./hola-ejecutable Hola mundo! Segmentation fault (core dumped) user@linux:~/Documents/$
```

## Analisis: ¿Qué es un "Segmentation fault"?

Significa que se dio un error a nivel de sistema operativo que es percibido por el microprocesador como un intento de acceso a recursos (registros por ejemplo) de forma no permitida.

En este caso particular, nótese del código escrito que se cargaron los registros rax, rdi, rsi rax, rdi, rsi y rdx con diferentes valores, luego se llama al sistema y se termina el programa.

No es permitido que un programa deje los recursos del microprocesador previamente cargados y luego simplemente se salga de la ejecución, porque posteriormente, estos recursos van a ser utilizados por otros programas.

---

## Página 13

La forma correcta de indicar que nuestro programa terminó su ejecución adecuadamente y liberar los recursos asignados por el sistema operativo, es utilizando la llamada al sistema número 60 (sys\_exit) que requiere como parámetro adicional un 0 en rdi, y nuevamente llamar al sistema.

De esta manera, el código completo para nuestro programa de "hola mundo" (incluyendo comentarios) sería el siguiente:

```
;############################################## ;Ejemplo#1 - HolaMundo con Ensamblador de 64-bits (usando Linux) ;2S2024-Ronny Garcia ;############################################## ;--------------------Segmento de datos-------------------;Aqui se declaran las constantes que se van a usar en el programa section .data cons_hola: db 'Hola mundo!',0xa cons_tamano: equ $-cons_hola ;--------------------Segmento de codigo-------------------;Contiene la secuencia de ejecucion del programa ;La ejecucion inicia en "_start", que es una etiqueta o referencia section .text global _start _start: mov rax,1 mov rdi,1 mov rsi,cons_hola mov rdx,cons_tamano syscall ;Luego de completar la primera operacion, se deben recargar registros con las ;condiciones para la siguiente operación, en este caso: sys_exit (60) ;se carga la llamada 60d (sys_exit) en rax mov rdi,0 ;en rdi se carga un 0 syscall ;se llama al sistema.
```

```
mov rax,60 ;fin del programa
```

Si se repiten las operaciones de ensamblado, ligado y ejecución, ahora los resultados son:

```
user@linux:~/Documents/$ ls hola-mundo.asm user@linux:~/Documents/$ nasm -f elf64 -o hola-mundo.o hola-mundo.asm user@linux:~/Documents/$ ls hola-mundo.asm hola-mundo.o user@linux:~/Documents/$ ld -o hola-ejecutable hola-mundo.o user@linux:~/Documents/$ ls hola-mundo.asm hola-mundo.o hola-ejecutable user@linux:~/Documents/$ ./hola-ejecutable Hola mundo! user@linux:~/Documents/$
```

---

## Página 14

## 4.5 Depurar el programa usando GDB:

Un debugger, es una herramienta de software que permite ejecutar de forma controlada un determinado programa. En la mayoría de sistemas Linux se incluye el GDB como debugger, o bien, se pueden utilizar los pasos de la sección 3.2 para instalarlo. En la sección 3.3 se indicó la información general acerca de GDB como herramienta, y en esta sección se demuestra brevemente ¿Cómo se usa GDB para depurar el programa de "HolaMundo" que se trabajó en las secciones 4.1 hasta 4.4.

El código ASM de la sección 4.4 se va a modificar para imprimir 2 líneas de texto, esto con el fin de hacer más didáctico el ejercicio de depuración. También note que se definen 2 etiquetas o variables globales (\_segunda y \_tercera) que se van a utilizar en el ejemplo.

El código que debe utilizar es entonces el siguiente:

```
;############################################## ;Ejemplo#2 - HolaMundo para usar GBD (debugger) ;############################################## ;--------------------Segmento de datos-------------------section .data linea_uno: db 'Hola mundo! Primera linea',0xa l1_tamano: equ $-linea_uno linea_dos: db 'Hola mundo! Segunda linea',0xa l2_tamano: equ $-linea_dos ;--------------------Segmento de codigo-------------------section .text global _start ;Definicion de la etiqueta inicial global _segunda ;Etiqueta para depurar el programa global _tercera ; Etiqueta para depurar el programa _start: ;Imprimir la primera linea mov rax,1 ;rax = sys_write (1) mov rdi,1 ;rdi = 1 mov rsi,linea_uno ;rsi = linea_uno mov rdx,l1_tamano ;rdx = tamano de linea_uno syscall ;Llamar al sistema ;Imprimir la segunda línea mov rax,1 ;rax = sys_write (1) mov rdi,1 ;rdi = 1 mov rsi,linea_dos ;rsi = linea_dos mov rdx,l2_tamano ;rdx = tamano de linea_uno _segunda: syscall ;Llamar al sistema ;liberar los recursos mov rax,60 ;rax=sys_exit (60) mov rdi,0 ;rdi=0 _tercera: syscall ;Llamar al sistema ;fin del programa
```

Luego de repetir los pasos 4.2 y 4.3 para ensamblar y ligar el programa (incluso se puede ejecutar nuevamente el paso 4.4 para asegurarse que el programa se ejecuta adecuadamente)

---

## Página 15

```
user@linux:~ASM$ ls hola2.asm hola-ejecutable hola-mundo.asm hola-mundo.o user@linux:~ASM$ nasm -f elf64 -o hola2.o hola2.asm user@linux:~ASM$ ld -o hola2-exe hola2.o user@linux:~ASM$ ls hola2.asm hola2-exe hola2.o hola-ejecutable hola-mundo.asm hola-mundo.o user@linux:~ASM$ ./hola2-exe Hola mundo! Primera linea Hola mundo! Segunda linea user@linux:~ASM$
```

Para depurar utilizando GDB, se deben seguir estos pasos:

1. Levantar GDB con el ejecutable de interés. En este ejemplo, se trata de hola2-exe . Si se ejecuta correctamente, la línea de comandos debe cambiar y pasa a mostrar la consola de

comandos de GDB, que se muestra como (gdb):

```
user@linux:~ASM$ gdb hola2-exe GNU gdb (Ubuntu 7.11-0ubuntu1) 7.11 Copyright (C) 2016 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. Type "show copying" and "show warranty" for details. This GDB was configured as "x86_64-linux-gnu". Type "show configuration" for configuration details. For bug reporting instructions, please see: <http://www.gnu.org/software/gdb/bugs/>. Find the GDB manual and other documentation resources online at: <http://www.gnu.org/software/gdb/documentation/>. For help, type "help". Type "apropos word" to search for commands related to "word"... Reading symbols from hola2-exe...(no debugging symbols found)...done. (gdb)
```

Introducción a la computación y los ensambladores

2. Ejecutar el programa sin paradas: Para saber que el programa se ha cargado correctamente al ambiente de GDB, se puede usar el comando "run" desde la consola de GDB, con lo que se puede ver la ejecución del mismo.
2. Una vez concluida la ejecución, GDB muestra alguna información de interés:
- a. ¿Cuál es el identificador o número de proceso que el sistema operativo asignó para la ejecución?
- b. Si el programa se terminó en condiciones normales
3. Agregar breakpoints o "puntos de chequeo" en el código.
6. Los breakpoints se deben especificar explícitamente. En el caso de usar GDB con ensamblador,
7. los breakpoints se asignan a las etiquetas que se definieron en el código (ya que no se está trabajando con funciones o clases como se utiliza en programación de alto nivel) Para agregar breakpoints desde el contexto de GDB se utiliza el comando break &lt;etiqueta&gt;

```
(gdb) run Starting program: /home/rgarcia/Documents/NASM-Projects/01-HelloWorld/hola2-exe Hola mundo! Primera linea Hola mundo! Segunda linea [Inferior 1 (process 1302) exited normally] (gdb)
```

---

## Página 16

En este caso, y según las etiquetas que se mostraron en el código, tenemos los siguientes posibles breakpoitns:

```
(gdb) break _start Breakpoint 1 at 0x4000b0 (gdb) break _segunda Breakpoint 2 at 0x4000e4 (gdb) break _tercera Breakpoint 3 at 0x4000f0 (gdb)
```

Nótese que en cada nuevo breakpoint agregado, se indica la dirección en el stack o pila de código donde se está agregando el punto de parada.

4. Una vez indicados los breakpoints, se puede ejecutar nuevamente (run) el programa. En este caso, cuando se llegue al primer breakpoint se detiene la ejecución, y GDB muestra el programa detenido (inicialmente, en \_start)

```
(gdb) run Starting program: /home/rgarcia/Documents/NASM-Projects/01-HelloWorld/hola2-exe Breakpoint 1, 0x00000000004000b0 in _start () (gdb)
```

Para permitir que el programa se siga ejecutando luego de un breakpoint, se usa el comando continue

5. Una vez que el programa está detenido por motivo de un breakpoint, es posible visualizar los valores que se están cargando en los registros, de manera que se pueda asegurar que son correctos de acuerdo al código del programa (ASM).

Una forma de visualizar todos los registros (en hexadecimal y en decimal) es usando el comando info registers:

```
(gdb) run Starting program: /home/rgarcia/Documents/NASM-Projects/01-HelloWorld/hola2-exe Breakpoint 1, 0x00000000004000b0 in _start () (gdb) info registers rax 0x0 0 rbx 0x0 0 rcx 0x0 0 rdx 0x0 0 rsi 0x0 0 rdi 0x0 0 rbp 0x0 0x0 rsp 0x7fffffffe2c0 0x7fffffffe2c0 r8 0x0 0 r9 0x0 0 r10 0x0 0 r11 0x0 0 r12 0x0 0 r13 0x0 0 r14 0x0 0
```

---

## Página 17

```
r15 0x0 0 rip 0x4000b0 0x4000b0 <_start> eflags 0x202 [ IF ] cs 0x33 51 ss 0x2b 43 ds 0x0 0 es 0x0 0 fs 0x0 0 gs 0x0 0 (gdb)
```

Si se desea visualizar solamente un registro en específico, se usa el comando print $&lt;nombre del registro&gt;

El comando print, por defecto, muestra el valor del registro en formato decimal. Pero se puede cambiar la especificación para mostrar en formato:

-  print/x $&lt;registro&gt; para visualizar en formato hexadecimal
-  print/d $&lt;registro&gt; para visualizar en formato decimal
-  print/t $&lt;registro&gt; para visualizar en formato binario
-  print/c $&lt;registro&gt; para visualizar en formato de caracter

```
Por ejemplo: (gdb) run Starting program: /home/rgarcia/Documents/NASM-Projects/01-HelloWorld/hola2-exe Breakpoint 1, 0x00000000004000b0 in _start () (gdb) print $rax $2 = 0 (gdb) print/x $rax $3 = 0x0 (gdb) print/t $rax $4 = 0 (gdb) print/c $rax $5 = 0 '\000' (gdb)
```

Observe (del resultado de info registers) que en este caso, todos los registros tienen valores de cero, lo cual tiene sentido porque al detener la ejecución en la etiqueta \_start no se ha cargado ningún valor a registros y aún no se ejecuta ninguna instrucción.

Si se repite el ejercicio para visualizar todos los registros en el siguiente breakpoint (\_segunda), el resultado es el siguiente:

```
(gdb) run Starting program: /home/rgarcia/Documents/NASM-Projects/01-HelloWorld/hola2-exe Breakpoint 1, 0x00000000004000b0 in _start () (gdb) continue Continuing. Hola mundo! Primera linea Breakpoint 2, 0x00000000004000e4 in _segunda () (gdb) info registers
```

---

## Página 18

<!-- figura -->

Observe que los valores de los registros rax, rdx, rsi y rdi cambiaron, y ahora muestran los valores que se cargaron según el código de ensamblador.

-  rax tiene un 1, que es para llamar un sys\_write
-  rdi tiene un 1, que es el segundo parámetro para hacer el sys\_write
-  rsi tiene el valor que corresponde a la dirección de memoria en la que se almacena la cadena de texto que se desea imprimir
-  rdx muestra como la longitud de la cadena (26 caracteres) según esta tabla:
6. Finalmente, se pueden imprimir contenidos en una determinada dirección de memoria, utilizando el comando x/ &lt;dirección&gt; .
- Esto es particularmente útil para asegurarse que los parámetros que se pasan a los registros son correctos.
- El comando x/ conserva las condiciones de formato que usa el comando print. Es decir, se puede complementar con un /c para imprimir el contenido de cada celda de memoria en formato de carácter ASCII.

<!-- figura -->

| Base (rsi)   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9  10   | 11   | 1 2   | 13   | 14   | 15   | 16   | 17   | 1 8   | 19   | 20   | 21   | 2 2   | 23   | 2 4   | 25   | 26   |
|--------------|-----|-----|-----|-----|-----|-----|-----|-----|---------|------|-------|------|------|------|------|------|-------|------|------|------|-------|------|-------|------|------|
| 0x60010 e    | H   | o   | l   | a   | M   | u   | n   |     | d  o    | ¡    |       | P    | r    | i    | m    | e    | r     | a    | L    | i    | n     | e    | a     |      | 0xa  |

Por ejemplo, en este caso particular vamos a retomar la tabla que indica los caracteres esperados en cada una de las direcciones de memoria para poder imprimirlos.

Recuerde que en este caso, el registro rsi debe tener la dirección base (donde empieza la cadena de texto) y luego podemos ir incrementándola uno a uno para asegurarse que la cadena es correcta y está completa.

Por ejemplo:

```
(gdb) run Starting program: /home/rgarcia/Documents/NASM-Projects/01-HelloWorld/hola2-exe
```

---

## Página 19

```
Hola mundo! Primera linea Breakpoint 1, 0x00000000004000e4 in _segunda () (gdb) print/x $rsi $1 = 0x60010e (gdb) print/d $rdx $3 = 26
```

A partir del valor de $rsi se obtiene la dirección de inicio (0x60010e) y a partir del valor de $rdx se conoce la cantidad (decimal) de caracteres que se debe imprimir (26).

Entonces, se usa el comando x/c 0x60010e para imprimir el carácter ASCII almacenado en esa dirección de memoria, que en este caso, resulta ser una 'H', como era de esperarse en la cadena ' Hola mundo! Segunda linea':

```
(gdb) x/c 0x60010e 0x60010e: 72 'H '
```

Una ventaja que tiene el uso del comando x/ en GDB, es que con solamente presionar enter, se repite el comando anterior, pero aumentando secuencialmente (uno a uno) los bytes en la dirección. De esta forma es más simple verificar cada una de las direcciones de memoria paso por paso:

```
(gdb) x/c 0x60010e 0x60010e: 72 'H ' (gdb) 0x60010f: 111 'o ' (gdb) 0x600110: 108 'l ' (gdb) 0x600111: 97 'a ' (gdb) 0x600112: 32 ' ' (gdb) 0x600113: 109 'm ' (gdb) 0x600114: 117 'u ' (gdb) 0x600115: 110 'n ' (gdb) 0x600116: 100 'd ' (gdb) 0x600117: 111 'o ' (gdb) 0x600118: 33 '! ' (gdb) 0x600119: 32 ' ' (gdb) 0x60011a: 83 'S ' (gdb)
```

<!-- figura -->

---

## Página 20

## 5. Manejo del teclado como periférico de entrada:

El teclado, es uno de los dispositivos periféricos básicos en un sistema computacional estándar, cumple la función de ser un periférico de entrada (que recibe información de parte del usuario) y que complementa a la pantalla o dispositivo periférico de salida (que muestra información al usuario).

De la misma forma que se trabajó con la llamada a sistema "sys\_write" para mostrar contenidos en la pantalla, la captura de información desde el usuario se hace con una llamada al sistema, que según se puede consultar de la tabla de llamadas se trata de "sys\_read" que tiene un valor de 0 para sistemas operativos Linux de 64 bits.

El uso de la llamada de sistema entonces, sería el siguiente:

```
section .data db variable ;direccion de memoria donde se almacena la tecla capturada section .text global _start _start: mov rax,0 ;rax = "sys_read" mov rdi,0 ;rdi = 0 (standard input = teclado) mov rsi,variable ;rsi = direccion de memoria donde almacenar la tecla capturada mov rdx,N ;rdx= "N" cuantos bytes (tecleados) se deben capturar syscall ;Llamar al sistema
```

Con el conocimiento anterior, escriba un programa que lea un solo evento del teclado (una tecla) que luego se imprima en la misma con resultados como los siguientes:

```
user@linux:~/ejecutables$ ./03_manejo_teclado Presione una tecla, y luego Enter: x Usted presiono la tecla: x Fin del programa. user@linux:~/ejecutables$
```

## 6. Control de flujo de ejecución del programa:

## ¿Qué es el flujo de ejecución de un programa?

Los programas (ya sean escritos en ensamblador o en otro lenguaje), cuando son ejecutados por el sistema operativo, son cargados en una sección de la memoria RAM del sistema computacional.

Cada programa en ejecución se puede entonces visualizar como una secuencia de instrucciones que debe ejecutarse de forma ordenada: una por una. Cada una de las entradas en memoria corresponde a una instrucción, y existe un registro especial dentro del microprocesador que se encarga de llevar el ritmo de la ejecución. Este registro se llama el contador de programa o program counter y permite apuntar a la instrucción actual y determinar ¿cuál es la siguiente?

Por ejemplo, recuerde el primer programa escrito en ensamblador (01\_hola\_mundo.asm), una vez ensamblado y linkado esta listo para ser cargado en memoria. Una manera de visualizar la pila de memoria del programa desde Linux es usando el comando objdump, con el cual se "des-ensambla" el programa y se muestra la ubicación relativa en memoria. Se dice relativa, porque la ubicación absoluta del programa en memoria va a ser definida por el sistema operativo en el momento que se ejecute el programa. La salida de objdump muestra un punto de partida o un offset con respecto a esa dirección inicial o de inserción.

---

## Página 21

## Para utilizar objdump se debe indicar:

-  El tipo de des-ensamble a realizar. Se recomienda usar "-d" para desensamblar el segmento de código, que es donde se almacenan las instrucciones. Sin embargo, se puede usar la opción "-D " para desensamblar todo el programa.
-  El tipo de arquitectura del microprocesador. Se recomienda usar "-m i386:x86-64 "

<!-- figura -->

Observe que las instrucciones y sus operandos cargados (relativamente) en memoria se pueden visualizar en hexadecimal o también en formato de texto, usando caracteres ASCII (en la medida de lo posible, existen limitaciones y se observa que el dump muestra algunos de los nombres de los registros usando la convención de 32 bits como %eax en lugar de rax)

---

## Página 22

## Control de flujo:

Los programas no siempre son una sola secuencia estricta de instrucciones, en realidad, son subsecuencias de instrucciones que se ejecutan en un orden variable, dependiendo del comportamiento del programa en el tiempo (que esta influenciado por el comportamiento del usuario, periféricos de entrada, temporizaciones, etc).

En lenguajes de programación de alto nivel, estas variaciones del flujo de ejecución se regulan con mecanismos de control como las estructuras "if" o "si condicionados" que típicamente permiten variar la ejecución entre uno u otro bloque de código según una condición particular.

<!-- figura -->

En el caso del lenguaje ensamblador, existen diferentes mecanismos para controlar el flujo, todos basados en 3 elementos fundamentales: etiquetas, comparación (entre registros) y saltos.

## Etiquetas:

A nivel de código, las etiquetas son referencias que apuntan a la ubicación en memoria de una instrucción en particular. El contador de programa (PC) puede apuntarse a una etiqueta en cualquier momento durante la ejecución del programa.

Las etiquetas en lenguaje ensamblador se escriben en el segmento de código (section .text) y se escriben con las siguientes reglas:

-  Inician con un punto .
-  Terminan con dos puntos :
-  Por ejemplo, la etiqueta ".primer\_bloque:" en el siguiente fragmento de código:

```
_start: ;Primer bloque de codigo .primer_bloque: mov rax,1 ;rax = "sys_write" mov rdi,1 ;rdi = 1 (standard output = pantalla) mov rsi,msj_1 ;rsi = mensaje a imprimir mov rdx,tamano_msj_1 ;rdx=tamano del mensaje syscall
```

---

## Página 23

## Comparaciones:

El lenguaje ensamblador ofrece la instrucción cmp para realizar la comparación entre registros, direcciones de memoria o constantes (además de las combinaciones entre estos).

La instrucción cmp sin embargo no produce un resultado directo, sino que modifica el registro del microprocesador que contiene las banderas o indicadores. En función a esas banderas es que luego el programa puede modificar el flujo de ejecución chequeando las banderas y saltando a una determinada etiqueta.

## Saltos:

Las operaciones de salto o "jump" son las que complementan la operación de la comparación cmp, de manera que al chequear el resultado de las banderas (registro de estado del procesador) se puede determinar el resultado de la comparación y saltar a una etiqueta definida en el código.

Las posibles instrucciones de salto disponibles en el lenguaje ensamblador x86\_64 se resumen en la siguiente tabla.

| Instrucción   | Tipo de salto                                                                                                                                                                                     |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| JE            | Jump Equal Salta a la etiqueta dada cuando los 2 operadores en cmp son iguales                                                                                                                    |
| JZ            | Jump Zero Salta a la etiqueta dada cuando la bandera de zero es acertada.  Se puede usar como el JE o para detectar cuando un registro en particular alcanza valor de cero.                       |
| JNE           | Jump Not Equal Salta a la etiqueta dada cuando los 2 operadores en cmp son diferentes                                                                                                             |
| JNZ           | Jump Not Zero Salta a la etiqueta dada cuando la bandera de zero  no es acertada.  Se puede usar como el JNE o para detectar cuando un registro en particular mantiene un valor diferente a cero. |
| JG            | Jump Greater Salta a la etiqueta dada cuando el primer operando del cmp es estrictamente mayor que el segundo operando                                                                            |
| JGE           | Jump Greater or Equal Salta a la etiqueta dada cuando el primer operando del cmp es mayor o igual que el segundo operando                                                                         |
| JA            | Jump Above Al igual que JG, salta a la etiqueta dada cuando el primer operando es estrictamente mayor que el segundo, pero realiza la comparación ignorando el signo del operando                 |
| JAE           | Jump Above or Equal Al igual que JGE, salta a la etiqueta dada cuando el primer operando es mayor o igual que el segundo, pero realiza la comparación ignorando el signo del operando             |

En el siguiente ejemplo se muestra la ejecución "por bloques" del segmento de código de un programa a partir de comparaciones. El código completo se encuentra en el archivo 04\_control\_flujo.asm . Observe las etiquetas indicadas en el código y compare con el orden de ejecución de bloques en el diagrama adjunto.

---

## Página 24

```
section .data num1: equ 100 num2: equ 50 section .text global _start _start: .primer_bloque: mov rax,1 mov rdi,1 mov rsi,msj_1 mov rdx,tamano_msj_1 syscall mov rax,num1 mov rbx,num2 cmp rax,rbx je .segundo_bloque jne .tercer_bloque .segundo_bloque : mov rax,1 mov rdi,1 mov rsi,msj_2 mov rdx,tamano_msj_2 syscall mov rax,num1 mov rbx,num2 cmp rax,rbx jg .final .tercer_bloque: mov rdi,1 mov rsi,msj_3 mov rdx,tamano_msj_3 syscall mov rax,num1 mov rbx,num1 cmp rax,rbx je .segundo_bloque jne .tercer_bloque .final: mov rax,60 mov rdi,0 syscall
```

<!-- figura -->

## Programa en ejecución

user@linux:~/$ ./04\_control\_flujo Este es el primer bloque de codigo. Este es el tercer bloque de codigo. Este es el segundo bloque de codigo.

---

## Página 25

## Anexo: Tabla de llamadas de sistema para Linux x86\_64

|   %rax | System call         | %rdi                    | %rsi                         | %rdx                    | %r10                 | %r8                     | %r9               |
|--------|---------------------|-------------------------|------------------------------|-------------------------|----------------------|-------------------------|-------------------|
|      0 | sys_read            | unsigned int fd         | char *buf                    | size_t count            |                      |                         |                   |
|      1 | sys_write           | unsigned int fd         | const char *buf              | size_t count            |                      |                         |                   |
|      2 | sys_open            | const char  *filename   | int flags                    | int mode                |                      |                         |                   |
|      3 | sys_close           | unsigned int fd         |                              |                         |                      |                         |                   |
|      4 | sys_stat            | const char  *filename   | struct stat  *statbuf        |                         |                      |                         |                   |
|      5 | sys_fstat           | unsigned int fd         | struct stat  *statbuf        |                         |                      |                         |                   |
|      6 | sys_lstat           | fconst char  *filename  | struct stat  *statbuf        |                         |                      |                         |                   |
|      7 | sys_poll            | struct poll_fd  *ufds   | unsigned int nfds            | long  timeout_msecs     |                      |                         |                   |
|      8 | sys_lseek           | unsigned int fd         | off_t offset                 | unsigned int origin     |                      |                         |                   |
|      9 | sys_mmap            | unsigned long  addr     | unsigned long  len           | unsigned long prot      | unsigned long  flags | unsigned long fd        | unsigned long off |
|     10 | sys_mprot ect       | unsigned long  start    | size_t len                   | unsigned long prot      |                      |                         |                   |
|     11 | sys_mun map         | unsigned long  addr     | size_t len                   |                         |                      |                         |                   |
|     12 | sys_brk             | unsigned long  brk      |                              |                         |                      |                         |                   |
|     13 | sys_rt_sig action   | int sig                 | const struct  sigaction *act | struct sigaction  *oact | size_t sigsetsize    |                         |                   |
|     14 | sys_rt_sig procmask | int how                 | sigset_t *nset               | sigset_t *oset          | size_t sigsetsize    |                         |                   |
|     15 | sys_rt_sigr eturn   | unsigned long  __unused |                              |                         |                      |                         |                   |
|     16 | sys_ioctl           | unsigned int fd         | unsigned int cmd             | unsigned long arg       |                      |                         |                   |
|     17 | sys_pread 64        | unsigned long fd        | char *buf                    | size_t count            | loff_t pos           |                         |                   |
|     18 | sys_pwrit e64       | unsigned int fd         | const char *buf              | size_t count            | loff_t pos           |                         |                   |
|     19 | sys_readv           | unsigned long fd        | const struct iovec *vec      | unsigned long vlen      |                      |                         |                   |
|     20 | sys_writev          | unsigned long fd        | const struct iovec *vec      | unsigned long vlen      |                      |                         |                   |
|     21 | sys_access          | const char  *filename   | int mode                     |                         |                      |                         |                   |
|     22 | sys_pipe            | int *filedes            |                              |                         |                      |                         |                   |
|     23 | sys_select          | int n                   | fd_set *inp                  | fd_set *outp            | fd_set*exp           | struct timeval  *tvp    |                   |
|     24 | sys_sched _yield    |                         |                              |                         |                      |                         |                   |
|     25 | sys_mrem ap         | unsigned long  addr     | unsigned long  old_len       | unsigned long  new_len  | unsigned long  flags | unsigned long  new_addr |                   |
|     26 | sys_msync           | unsigned long  start    | size_t len                   | int flags               |                      |                         |                   |
|     27 | sys_minco re        | unsigned long  start    | size_t len                   | unsigned char *vec      |                      |                         |                   |
|     28 | sys_madvi se        | unsigned long  start    | size_t len_in                | int behavior            |                      |                         |                   |
|     29 | sys_shmg et         | key_t key               | size_t size                  | int shmflg              |                      |                         |                   |
|     30 | sys_shmat           | int shmid               | char *shmaddr                | int shmflg              |                      |                         |                   |
|     31 | sys_shmct l         | int shmid               | int cmd                      | struct shmid_ds  *buf   |                      |                         |                   |
|     32 | sys_dup             | unsigned int  fildes    |                              |                         |                      |                         |                   |
|     33 | sys_dup2            | unsigned int  oldfd     | unsigned int  newfd          |                         |                      |                         |                   |

---

## Página 26

|   34 | sys_pause        |                            |                                  |                           |                   |                        |                 |
|------|------------------|----------------------------|----------------------------------|---------------------------|-------------------|------------------------|-----------------|
|   35 | sys_nanos leep   | struct timespec  *rqtp     | struct timespec  *rmtp           |                           |                   |                        |                 |
|   36 | sys_getiti mer   | int which                  | struct itimerval  *value         |                           |                   |                        |                 |
|   37 | sys_alarm        | unsigned int  seconds      |                                  |                           |                   |                        |                 |
|   38 | sys_setiti mer   | int which                  | struct itimerval  *value         | struct itimerval  *ovalue |                   |                        |                 |
|   39 | sys_getpid       |                            |                                  |                           |                   |                        |                 |
|   40 | sys_sendfi le    | int out_fd                 | int in_fd                        | off_t *offset             | size_t count      |                        |                 |
|   41 | sys_socket       | int family                 | int type                         | int protocol              |                   |                        |                 |
|   42 | sys_conne ct     | int fd                     | struct sockaddr  *uservaddr      | int addrlen               |                   |                        |                 |
|   43 | sys_accep t      | int fd                     | struct sockaddr  *upeer_sockaddr | int *upeer_addrlen        |                   |                        |                 |
|   44 | sys_sendt o      | int fd                     | void *buff                       | size_t len                | unsigned flags    | struct sockaddr  *addr | int  addr_len   |
|   45 | sys_recvfr om    | int fd                     | void *ubuf                       | size_t size               | unsigned flags    | struct sockaddr  *addr | int  *addr_le n |
|   46 | sys_send msg     | int fd                     | struct msghdr  *msg              | unsigned flags            |                   |                        |                 |
|   47 | sys_recvm sg     | int fd                     | struct msghdr  *msg              | unsigned int flags        |                   |                        |                 |
|   48 | sys_shutd own    | int fd                     | int how                          |                           |                   |                        |                 |
|   49 | sys_bind         | int fd                     | struct sokaddr  *umyaddr         | int addrlen               |                   |                        |                 |
|   50 | sys_listen       | int fd                     | int backlog                      |                           |                   |                        |                 |
|   51 | sys_getso ckname | int fd                     | struct sockaddr  *usockaddr      | int *usockaddr_len        |                   |                        |                 |
|   52 | sys_getpe ername | int fd                     | struct sockaddr  *usockaddr      | int *usockaddr_len        |                   |                        |                 |
|   53 | sys_socket pair  | int family                 | int type                         | int protocol              | int *usockvec     |                        |                 |
|   54 | sys_setsoc kopt  | int fd                     | int level                        | int optname               | char *optval      | int optlen             |                 |
|   55 | sys_getso ckopt  | int fd                     | int level                        | int optname               | char *optval      | int *optlen            |                 |
|   56 | sys_clone        | unsigned long  clone_flags | unsigned long  newsp             | void *parent_tid          | void *child_tid   |                        |                 |
|   57 | sys_fork         |                            |                                  |                           |                   |                        |                 |
|   58 | sys_vfork        |                            |                                  |                           |                   |                        |                 |
|   59 | sys_execv e      | const char  *filename      | const char *const argv[]         | const char *const  envp[] |                   |                        |                 |
|   60 | sys_exit         | int error_code             |                                  |                           |                   |                        |                 |
|   61 | sys_wait4        | pid_t upid                 | int *stat_addr                   | int options               | struct rusage *ru |                        |                 |
|   62 | sys_kill         | pid_t pid                  | int sig                          |                           |                   |                        |                 |
|   63 | sys_unam e       | struct  old_utsname  *name |                                  |                           |                   |                        |                 |
|   64 | sys_semg et      | key_t key                  | int nsems                        | int semflg                |                   |                        |                 |
|   65 | sys_semo p       | int semid                  | struct sembuf  *tsops            | unsigned nsops            |                   |                        |                 |
|   66 | sys_semct l      | int semid                  | int semnum                       | int cmd                   | union semun arg   |                        |                 |
|   67 | sys_shmdt        | char *shmaddr              |                                  |                           |                   |                        |                 |
|   68 | sys_msgge t      | key_t key                  | int msgflg                       |                           |                   |                        |                 |
|   69 | sys_msgsn d      | int msqid                  | struct msgbuf  *msgp             | size_t msgsz              | int msgflg        |                        |                 |
|   70 | sys_msgrc v      | int msqid                  | struct msgbuf  *msgp             | size_t msgsz              | long msgtyp       | int msgflg             |                 |

---

## Página 27

|   71 | sys_msgct  l      | int msqid              | int cmd                       | struct msqid_ds  *buf   |                     |
|------|-------------------|------------------------|-------------------------------|-------------------------|---------------------|
|   72 | sys_fcntl         | unsigned int fd        | unsigned int cmd              | unsigned long arg       |                     |
|   73 | sys_flock         | unsigned int fd        | unsigned int cmd              |                         |                     |
|   74 | sys_fsync         | unsigned int fd        |                               |                         |                     |
|   75 | sys_fdatas ync    | unsigned int fd        |                               |                         |                     |
|   76 | sys_trunca te     | const char *path       | long length                   |                         |                     |
|   77 | sys_ftrunc ate    | unsigned int fd        | unsigned long  length         |                         |                     |
|   78 | sys_getde nts     | unsigned int fd        | struct  linux_dirent  *dirent | unsigned int count      |                     |
|   79 | sys_getcw  d      | char *buf              | unsigned long  size           |                         |                     |
|   80 | sys_chdir         | const char             |                               |                         |                     |
|      |                   | *filename              |                               |                         |                     |
|   81 | sys_fchdir        | unsigned int fd        |                               |                         |                     |
|   82 | sys_rena          | const char  *oldname   | const char  *newname          |                         |                     |
|   83 | sys_mkdir         | const char  *pathname  | int mode                      |                         |                     |
|   84 | sys_rmdir         | const char  *pathname  |                               |                         |                     |
|   85 | sys_creat         | const char  *pathname  | int mode                      |                         |                     |
|   86 | sys_link          | const char  *oldname   | const char  *newname          |                         |                     |
|   87 | sys_unlink        | const char  *pathname  |                               |                         |                     |
|   88 | sys_symlin  k     | const char  *oldname   | const char  *newname          |                         |                     |
|   89 | sys_readli nk     | const char *path       | char *buf                     | int bufsiz              |                     |
|   90 | sys_chmo  d       | const char  *filename  | mode_t mode                   |                         |                     |
|   91 | sys_fchmo  d      | unsigned int fd        | mode_t mode                   |                         |                     |
|   92 | sys_chow  n       | const char  *filename  | uid_t user                    | git_t group             |                     |
|   93 | sys_fchow  n      | unsigned int fd        | uid_t user                    | git_t group             |                     |
|   94 | sys_lchow  n      | const char  *filename  | uid_t user                    | git_t group             |                     |
|   95 | sys_umas  k       | int mask               |                               |                         |                     |
|   96 | sys_gettim eofday | struct timeval  *tv    | struct timezone  *tz          |                         |                     |
|   97 | sys_getrli mit    | unsigned int  resource | struct rlimit *rlim           |                         |                     |
|   98 | sys_getrus age    | int who                | struct rusage *ru             |                         |                     |
|   99 | sys_sysinf  o     | struct sysinfo  *info  |                               |                         |                     |
|  100 | sys_times         | struct sysinfo  *info  |                               |                         |                     |
|  101 | sys_ptrace        | long request           | long pid                      | unsigned long addr      | unsigned long  data |
|  102 | sys_getuid        |                        |                               |                         |                     |
|  103 | sys_syslog        | int type               | char *buf                     | int len                 |                     |
|  104 | sys_getgid        |                        |                               |                         |                     |
|  105 | sys_setuid        | uid_t uid              |                               |                         |                     |
|  106 | sys_setgid        | git_t gid              |                               |                         |                     |
|  107 | sys_geteui  d     |                        |                               |                         |                     |

---

## Página 28

|   108 | sys_getegi  d        |                           |                              |                             |                   |
|-------|----------------------|---------------------------|------------------------------|-----------------------------|-------------------|
|   109 | sys_setpgi  d        | pid_t pid                 | pid_t pgid                   |                             |                   |
|   110 | sys_getppi  d        |                           |                              |                             |                   |
|   111 | sys_getpg rp         |                           |                              |                             |                   |
|   112 | sys_setsid           |                           |                              |                             |                   |
|   113 | sys_setreu id        | uid_t ruid                | uid_t euid                   |                             |                   |
|   114 | sys_setreg id        | git_t rgid                | gid_t egid                   |                             |                   |
|   115 | sys_getgr oups       | int gidsetsize            | gid_t *grouplist             |                             |                   |
|   116 | sys_setgro ups       | int gidsetsize            | gid_t *grouplist             |                             |                   |
|   117 | sys_setres uid       | uid_t *ruid               | uid_t *euid                  | uid_t *suid                 |                   |
|   118 | sys_getres uid       | uid_t *ruid               | uid_t *euid                  | uid_t *suid                 |                   |
|   119 | sys_setres gid       | gid_t rgid                | gid_t egid                   | gid_t sgid                  |                   |
|   120 | sys_getres gid       | git_t *rgid               | git_t *egid                  | git_t *sgid                 |                   |
|   121 | sys_getpgi  d        | pid_t pid                 |                              |                             |                   |
|   122 | sys_setfsu id        | uid_t uid                 |                              |                             |                   |
|   123 | sys_setfsgi  d       | gid_t gid                 |                              |                             |                   |
|   124 | sys_getsid           | pid_t pid                 |                              |                             |                   |
|   125 | sys_capge  t         | cap_user_heade r_t header | cap_user_data_t  dataptr     |                             |                   |
|   126 | sys_capse  t         | cap_user_heade r_t header | const  cap_user_data_t  data |                             |                   |
|   127 | sys_rt_sig pending   | sigset_t *set             | size_t sigsetsize            |                             |                   |
|   128 | sys_rt_sig timedwait | const sigset_t  *uthese   | siginfo_t *uinfo             | const struct  timespec *uts | size_t sigsetsize |
|   129 | sys_rt_sig queueinfo | pid_t pid                 | int sig                      | siginfo_t *uinfo            |                   |
|   130 | sys_rt_sig suspend   | sigset_t  *unewset        | size_t sigsetsize            |                             |                   |
|   131 | sys_sigalts tack     | const stack_t  *uss       | stack_t *uoss                |                             |                   |
|   132 | sys_utime            | char *filename            | struct utimbuf  *times       |                             |                   |
|   133 | sys_mkno  d          | const char  *filename     | int mode                     | unsigned dev                |                   |
|   134 | sys_uselib           | NOT  IMPLEMENTED          |                              |                             |                   |
|   135 | sys_perso nality     | unsigned int  personality |                              |                             |                   |
|   136 | sys_ustat            | unsigned dev              | struct ustat  *ubuf          |                             |                   |
|   137 | sys_statfs           | const char  *pathname     | struct statfs *buf           |                             |                   |
|   138 | sys_fstatfs          | unsigned int fd           | struct statfs *buf           |                             |                   |
|   139 | sys_sysfs            | int option                | unsigned long  arg1          | unsigned long arg2          |                   |
|   140 | sys_getpri ority     | int which                 | int who                      |                             |                   |
|   141 | sys_setpri ority     | int which                 | int who                      | int niceval                 |                   |

---

## Página 29

|   142 | sys_sched _setparam          | pid_t pid                    | struct  sched_param  *param   |                           |                      |            |                     |
|-------|------------------------------|------------------------------|-------------------------------|---------------------------|----------------------|------------|---------------------|
|   143 | sys_sched _getpara m         | pid_t pid                    | struct  sched_param  *param   |                           |                      |            |                     |
|   144 | sys_sched _setsched uler     | pid_t pid                    | int policy                    | struct sched_param *param |                      |            |                     |
|   145 | sys_sched _getsched uler     | pid_t pid                    |                               |                           |                      |            |                     |
|   146 | sys_sched _get_prior ity_max | int policy                   |                               |                           |                      |            |                     |
|   147 | sys_sched _get_prior ity_min | int policy                   |                               |                           |                      |            |                     |
|   148 | sys_sched _rr_get_in terval  | pid_t pid                    | struct timespec  *interval    |                           |                      |            |                     |
|   149 | sys_mlock                    | unsigned long  start         | size_t len                    |                           |                      |            |                     |
|   150 | sys_munlo ck                 | unsigned long  start         | size_t len                    |                           |                      |            |                     |
|   151 | sys_mlock all                | int flags                    |                               |                           |                      |            |                     |
|   152 | sys_munlo ckall              |                              |                               |                           |                      |            |                     |
|   153 | sys_vhang up                 |                              |                               |                           |                      |            |                     |
|   154 | sys_modif y_ldt              | int func                     | void *ptr                     | unsigned long  bytecount  |                      |            |                     |
|   155 | sys_pivot_ root              | const char  *new_root        | const char  *put_old          |                           |                      |            |                     |
|   156 | sys__sysct l                 | struct  __sysctl_args  *args |                               |                           |                      |            |                     |
|   157 | sys_prctl                    | int option                   | unsigned long  arg2           | unsigned long arg3        | unsigned long  arg4  |            | unsigned long  arg5 |
|   158 | sys_arch_ prctl              | struct  task_struct *task    | int code                      | unsigned long  *addr      |                      |            |                     |
|   159 | sys_adjtim ex                | struct timex  *txc_p         |                               |                           |                      |            |                     |
|   160 | sys_setrli mit               | unsigned int  resource       | struct rlimit *rlim           |                           |                      |            |                     |
|   161 | sys_chroo t                  | const char  *filename        |                               |                           |                      |            |                     |
|   162 | sys_sync                     |                              |                               |                           |                      |            |                     |
|   163 | sys_acct                     | const char  *name            |                               |                           |                      |            |                     |
|   164 | sys_settim eofday            | struct timeval  *tv          | struct timezone  *tz          |                           |                      |            |                     |
|   165 | sys_moun t                   | char *dev_name               | char *dir_name                | char *type                | unsigned long  flags | void *data |                     |
|   166 | sys_umou nt2                 | const char  *target          | int flags                     |                           |                      |            |                     |
|   167 | sys_swapo n                  | const char  *specialfile     | int swap_flags                |                           |                      |            |                     |
|   168 | sys_swapo ff                 | const char  *specialfile     |                               |                           |                      |            |                     |
|   169 | sys_reboo t                  | int magic1                   | int magic2                    | unsigned int cmd          | void *arg            |            |                     |
|   170 | sys_setho stname             | char *name                   | int len                       |                           |                      |            |                     |

---

## Página 30

| 171      | sys_setdo mainname        | char *name              | int len               |                               |                         |             |          |
|----------|---------------------------|-------------------------|-----------------------|-------------------------------|-------------------------|-------------|----------|
| 172      | sys_iopl                  | unsigned int  level     | struct pt_regs  *regs |                               |                         |             |          |
| 173      | sys_ioper  m              | unsigned long  from     | unsigned long  num    | int turn_on                   |                         |             |          |
| 174      | sys_create _module        | REMOVED IN  Linux 2.6   |                       |                               |                         |             |          |
| 175      | sys_init_m odule          | void *umod              | unsigned long  len    | const char *uargs             |                         |             |          |
| 176      | sys_delete _module        | const chat  *name_user  | unsigned int flags    |                               |                         |             |          |
| 177      | sys_get_k ernel_sym  s    | REMOVED IN  Linux 2.6   |                       |                               |                         |             |          |
| 178      | sys_query _module         | REMOVED IN  Linux 2.6   |                       |                               |                         |             |          |
| 179      | sys_quota ctl             | unsigned int cmd        | const char  *special  | qid_t id                      | void *addr              |             |          |
| 180      | sys_nfsser vctl           | NOT  IMPLEMENTED        |                       |                               |                         |             |          |
| 181      | sys_getpm sg              | NOT  IMPLEMENTED        |                       |                               |                         |             |          |
| 182      | sys_putp msg              | NOT  IMPLEMENTED        |                       |                               |                         |             |          |
| 183      | sys_afs_sy scall          | NOT  IMPLEMENTED        |                       |                               |                         |             |          |
| 184      | sys_tuxcal  l             | NOT  IMPLEMENTED        |                       |                               |                         |             |          |
| 185      | sys_securi ty             | NOT  IMPLEMENTED        |                       |                               |                         |             |          |
| 186  187 | sys_gettid sys_reada head | int fd                  | loff_t offset         | size_t count                  |                         |             |          |
| 188      | sys_setxa ttr             | const char  *pathname   | const char  *name     | const void *value             | size_t size             | int flags   |          |
| 189      | sys_lsetxa ttr            | const char  *pathname   | const char  *name     | const void *value             | size_t size             | int flags   |          |
| 190      | sys_fsetxa ttr            | int fd                  | const char  *name     | const void *value             | size_t size             | int flags   |          |
| 191      | sys_getxa ttr             | const char  *pathname   | const char  *name     | void *value                   | size_t size             |             |          |
| 192      | sys_lgetxa ttr            | const char  *pathname   | const char  *name     | void *value                   | size_t size             |             |          |
| 193      | sys_fgetxa ttr            | int fd                  | const har *name       | void *value                   | size_t size             |             |          |
| 194      | sys_listxa ttr            | const char  *pathname   | char *list            | size_t size                   |                         |             |          |
| 195      | sys_llistxa ttr           | const char  *pathname   | char *list            | size_t size                   |                         |             |          |
| 196      | sys_flistxa ttr           | int fd                  | char *list            | size_t size                   |                         |             |          |
| 197      | sys_remov exattr          | const char  *pathname   | const char  *name     |                               |                         |             |          |
| 198      | sys_lremo vexattr         | const char  *pathname   | const char  *name     |                               |                         |             |          |
| 199      | sys_fremo vexattr         | int fd                  | const char  *name     |                               |                         |             |          |
| 200      | sys_tkill                 | pid_t pid               | ing sig               |                               |                         |             |          |
| 201  202 | sys_time  sys_futex       | time_t *tloc u32 *uaddr | int op                | u32 val                       | struct timespec  *utime | u32 *uaddr2 | u32 val3 |
| 203      | sys_sched _setaffinit     | pid_t pid               | unsigned int len      | unsigned long  *user_mask_ptr |                         |             |          |
| 204      | y sys_sched               | pid_t pid               | unsigned int len      | unsigned long                 |                         |             |          |

---

## Página 31

|     | _getaffinit            |                                   |                                     | *user_mask_ptr                         |                                  |                      |
|-----|------------------------|-----------------------------------|-------------------------------------|----------------------------------------|----------------------------------|----------------------|
| 205 | y sys_set_th read_area | NOT  IMPLEMENTED.  Use arch_prctl |                                     |                                        |                                  |                      |
| 206 | sys_io_set up          | unsigned  nr_events               | aio_context_t  *ctxp                |                                        |                                  |                      |
| 207 | sys_io_de stroy        | aio_context_t  ctx                |                                     |                                        |                                  |                      |
| 208 | sys_io_get events      | aio_context_t  ctx_id             | long min_nr                         | long nr                                | struct io_event  *events         |                      |
| 209 | sys_io_su bmit         | aio_context_t  ctx_id             | long nr                             | struct iocb  **iocbpp                  |                                  |                      |
| 210 | sys_io_ca ncel         | aio_context_t  ctx_id             | struct iocb *iocb                   | struct io_event  *result               |                                  |                      |
| 211 | sys_get_t hread_are  a | NOT  IMPLEMENTED.  Use arch_prctl |                                     |                                        |                                  |                      |
| 212 | sys_looku p_dcookie    | u64 cookie64                      | long buf                            | long len                               |                                  |                      |
| 213 | sys_epoll_ create      | int size                          |                                     |                                        |                                  |                      |
| 214 | sys_epoll_ ctl_old     | NOT  IMPLEMENTED                  |                                     |                                        |                                  |                      |
| 215 | sys_epoll_ wait_old    | NOT  IMPLEMENTED                  |                                     |                                        |                                  |                      |
| 216 | sys_rema p_file_pag es | unsigned long  start              | unsigned long  size                 | unsigned long prot                     | unsigned long  pgoff             | unsigned long  flags |
| 217 | sys_getde nts64        | unsigned int fd                   | struct  linux_dirent64  *dirent     | unsigned int count                     |                                  |                      |
| 218 | sys_set_ti d_address   | int *tidptr                       |                                     |                                        |                                  |                      |
| 219 | sys_restar t_syscall   |                                   |                                     |                                        |                                  |                      |
| 220 | sys_semti medop        | int semid                         | struct sembuf  *tsops               | unsigned nsops                         | const struct  timespec  *timeout |                      |
| 221 | sys_fadvis e64         | int fd                            | loff_t offset                       | size_t len                             | int advice                       |                      |
| 222 | sys_timer _create      | const clockid_t  which_clock      | struct sigevent  *timer_event_sp ec | timer_t  *created_timer_id             |                                  |                      |
| 223 | sys_timer _settime     | timer_t timer_id                  | int flags                           | const struct  itimerspec  *new_setting | struct itimerspec  *old_setting  |                      |
| 224 | sys_timer _gettime     | timer_t timer_id                  | struct itimerspec  *setting         |                                        |                                  |                      |
| 225 | sys_timer _getoverr un | timer_t timer_id                  |                                     |                                        |                                  |                      |
| 226 | sys_timer _delete      | timer_t timer_id                  |                                     |                                        |                                  |                      |
| 227 | sys_clock_ settime     | const clockid_t  which_clock      | const struct  timespec *tp          |                                        |                                  |                      |
| 228 | sys_clock_ gettime     | const clockid_t  which_clock      | struct timespec  *tp                |                                        |                                  |                      |
| 229 | sys_clock_ getres      | const clockid_t  which_clock      | struct timespec  *tp                |                                        |                                  |                      |
| 230 | sys_clock_ nanosleep   | const clockid_t  which_clock      | int flags                           | const struct  timespec *rqtp           | struct timespec  *rmtp           |                      |
| 231 | sys_exit_g roup        | int error_code                    |                                     |                                        |                                  |                      |
| 232 | sys_epoll_ wait        | int epfd                          | struct  epoll_event  *events        | int maxevents                          | int timeout                      |                      |

---

## Página 32

|   233 | sys_epoll_ ctl          | int epfd             | int op                                  | int fd                            | struct epoll_event  *event      |                                        |                |
|-------|-------------------------|----------------------|-----------------------------------------|-----------------------------------|---------------------------------|----------------------------------------|----------------|
|   234 | sys_tgkill              | pid_t tgid           | pid_t pid                               | int sig                           |                                 |                                        |                |
|   235 | sys_utime s             | char *filename       | struct timeval  *utimes                 |                                   |                                 |                                        |                |
|   236 | sys_vserv er            | NOT  IMPLEMENTED     |                                         |                                   |                                 |                                        |                |
|   237 | sys_mbind               | unsigned long  start | unsigned long  len                      | unsigned long  mode               | unsigned long  *nmask           | unsigned long  maxnode                 | unsigned flags |
|   238 | sys_set_m empolicy      | int mode             | unsigned long  *nmask                   | unsigned long  maxnode            |                                 |                                        |                |
|   239 | sys_get_m empolicy      | int *policy          | unsigned long  *nmask                   | unsigned long  maxnode            | unsigned long  addr             | unsigned long  flags                   |                |
|   240 | sys_mq_o pen            | const char  *u_name  | int oflag                               | mode_t mode                       | struct mq_attr  *u_attr         |                                        |                |
|   241 | sys_mq_u nlink          | const char  *u_name  |                                         |                                   |                                 |                                        |                |
|   242 | sys_mq_ti medsend       | mqd_t mqdes          | const char  *u_msg_ptr                  | size_t msg_len                    | unsigned int  msg_prio          | const stuct  timespec  *u_abs_timeout  |                |
|   243 | sys_mq_ti medreceiv e   | mqd_t mqdes          | char *u_msg_ptr                         | size_t msg_len                    | unsigned int  *u_msg_prio       | const struct  timespec  *u_abs_timeout |                |
|   244 | sys_mq_n otify          | mqd_t mqdes          | const struct  sigevent  *u_notification |                                   |                                 |                                        |                |
|   245 | sys_mq_g etsetattr      | mqd_t mqdes          | const struct  mq_attr  *u_mqstat        | struct mq_attr  *u_omqstat        |                                 |                                        |                |
|   246 | sys_kexec _load         | unsigned long  entry | unsigned long  nr_segments              | struct  kexec_segment  *segments  | unsigned long  flags            |                                        |                |
|   247 | sys_waitid              | int which            | pid_t upid                              | struct siginfo *infop             | int options                     | struct rusage *ru                      |                |
|   248 | sys_add_k ey            | const char  *_type   | const char  *_description               | const void  *_payload             | size_t plen                     |                                        |                |
|   249 | sys_reque               | const char           | const char                              | const char                        | key_serial_t                    |                                        |                |
|   250 | st_key sys_keyctl       | *_type int option    | *_description unsigned long  arg2       | *_callout_info unsigned long arg3 | destringid unsigned long  arg4  | unsigned long  arg5                    |                |
|   251 | sys_ioprio _set         | int which            | int who                                 | int ioprio                        |                                 |                                        |                |
|   252 | sys_ioprio _get         | int which            | int who                                 |                                   |                                 |                                        |                |
|   253 | sys_inotify _init       |                      |                                         |                                   |                                 |                                        |                |
|   254 | sys_inotify _add_wat ch | int fd               | const char  *pathname                   | u32 mask                          |                                 |                                        |                |
|   255 | sys_inotify _rm_watc h  | int fd               | __s32 wd                                |                                   |                                 |                                        |                |
|   256 | sys_migra te_pages      | pid_t pid            | unsigned long  maxnode                  | const unsigned long *old_nodes    | const unsigned  long *new_nodes |                                        |                |
|   257 | sys_opena t             | int dfd              | const char  *filename                   | int flags                         | int mode                        |                                        |                |
|   258 | sys_mkdir at            | int dfd              | const char  *pathname                   | int mode                          |                                 |                                        |                |
|   259 | sys_mkno dat            | int dfd              | const char                              | int mode                          | unsigned dev                    |                                        |                |
|   260 | sys_fchow nat           | int dfd              | *filename const char  *filename         | uid_t user                        | gid_t group                     | int flag                               |                |
|   261 | sys_futim esat          | int dfd              | const char  *filename                   | struct timeval  *utimes           |                                 |                                        |                |
|   262 | sys_newfs tatat         | int dfd              | const char  *filename                   | struct stat *statbuf              | int flag                        |                                        |                |
|   263 | sys_unlink              |                      | const char                              |                                   |                                 |                                        |                |
|       |                         | int dfd              |                                         | int flag                          |                                 |                                        |                |

---

## Página 33

|          | at                         |                                 | *pathname                            |                                |                                 |                          |                     |
|----------|----------------------------|---------------------------------|--------------------------------------|--------------------------------|---------------------------------|--------------------------|---------------------|
| 264      | sys_rena meat              | int oldfd                       | const char  *oldname                 | int newfd  int newfd           | const char  *newname const char | int flags                |                     |
| 265  266 | sys_linkat  sys_symlin kat | int oldfd  const char  *oldname | const char  *oldname int newfd       | const char  *newname           | *newname                        |                          |                     |
| 267      | sys_readli nkat            | int dfd                         | const char  *pathname                | char *buf                      | int bufsiz                      |                          |                     |
| 268      | sys_fchmo dat              | int dfd                         | const char  *filename                | mode_t mode                    |                                 |                          |                     |
| 269      | sys_facces sat             | int dfd                         | const char  *filename                | int mode                       |                                 |                          |                     |
| 270      | sys_pselec t6              | int n                           | fd_set *inp                          | fd_set *outp                   | fd_set *exp                     | struct timespec  *tsp    | void *sig           |
| 271      | sys_ppoll                  | struct pollfd  *ufds            | unsigned int nfds                    | struct timespec  *tsp          | const sigset_t  *sigmask        | size_t sigsetsize        |                     |
| 272      | sys_unsha re               | unsigned long  unshare_flags    |                                      |                                |                                 |                          |                     |
| 273      | sys_set_ro bust_list       | struct  robust_list_head *head  | size_t len                           |                                |                                 |                          |                     |
| 274      | sys_get_r obust_list       | int pid                         | struct  robust_list_head  **head_ptr | size_t *len_ptr                |                                 |                          |                     |
| 275      | sys_splice                 | int fd_in                       | loff_t *off_in                       | int fd_out                     | loff_t *off_out                 | size_t len               | unsigned int flags  |
| 276      | sys_tee                    | int fdin                        | int fdout                            | size_t len                     | unsigned int flags              |                          |                     |
| 277      | sys_sync_ file_range       | long fd                         | loff_t offset                        | loff_t bytes                   | long flags                      |                          |                     |
| 278      | sys_vmspli ce              | int fd                          | const struct iovec *iov              | unsigned long  nr_segs         | unsigned int flags              |                          |                     |
| 279      | sys_move _pages            | pid_t pid                       | unsigned long  nr_pages              | const void **pages             | const int *nodes                | int *status              | int flags           |
| 280      | sys_utime nsat             | int dfd                         | const char  *filename                | struct timespec  *utimes       | int flags                       |                          |                     |
| 281      | sys_epoll_ pwait           | int epfd                        | struct  epoll_event  *events         | int maxevents                  | int timeout                     | const sigset_t  *sigmask | size_t  sigsetsiz e |
| 282      | sys_signalf d              | int ufd                         | sigset_t  *user_mask                 | size_t sizemask                |                                 |                          |                     |
| 283      | sys_timerf d_create        | int clockid                     | int flags                            |                                |                                 |                          |                     |
| 284      | sys_eventf d               | unsigned int  count             |                                      |                                |                                 |                          |                     |
| 285      | sys_falloc ate             | long fd                         | long mode                            | loff_t offset                  | loff_t len                      |                          |                     |
| 286      | sys_timerf d_settime       | int ufd                         | int flags                            | const struct  itimerspec *utmr | struct itimerspec  *otmr        |                          |                     |
| 287      | sys_timerf d_gettime       | int ufd                         | struct itimerspec  *otmr             |                                |                                 |                          |                     |
| 288      | sys_accep t4               | int fd                          | struct sockaddr  *upeer_sockaddr     | int *upeer_addrlen             | int flags                       |                          |                     |
| 289      | sys_signalf d4             | int ufd                         | sigset_t  *user_mask                 | size_t sizemask                | int flags                       |                          |                     |
| 290      | sys_eventf d2              | unsigned int  count             | int flags                            |                                |                                 |                          |                     |
| 291      | sys_epoll_ create1         | int flags                       |                                      |                                |                                 |                          |                     |
| 292      | sys_dup3                   | unsigned int  oldfd             | unsigned int  newfd                  | int flags                      |                                 |                          |                     |
| 293      | sys_pipe2                  | int *filedes                    | int flags                            |                                |                                 |                          |                     |
| 294      | sys_inotify _init1         | int flags                       |                                      |                                |                                 |                          |                     |
| 295      | sys_pread v                | unsigned long fd                | const struct iovec *vec              | unsigned long vlen             | unsigned long  pos_l            | unsigned long  pos_h     |                     |

---

## Página 34

|   296 | sys_pwrit ev            | unsigned long fd                    | const struct iovec *vec         | unsigned long vlen                       | unsigned long  pos_l                    | unsigned long  pos_h      |                      |
|-------|-------------------------|-------------------------------------|---------------------------------|------------------------------------------|-----------------------------------------|---------------------------|----------------------|
|   297 | sys_rt_tgsi gqueueinf o | pid_t tgid                          | pid_t pid                       | int sig                                  | siginfo_t *uinfo                        |                           |                      |
|   298 | sys_perf_ event_ope n   | struct  perf_event_attr  *attr_uptr | pid_t pid                       | int cpu                                  | int group_fd                            | unsigned long  flags      |                      |
|   299 | sys_recvm msg           | int fd                              | struct msghdr  *mmsg            | unsigned int vlen                        | unsigned int flags                      | struct timespec  *timeout |                      |
|   300 | sys_fanoti fy_init      | unsigned int  flags                 | unsigned int  event_f_flags     |                                          |                                         |                           |                      |
|   301 | sys_fanoti fy_mark      | long fanotify_fd                    | long flags                      | __u64 mask                               | long dfd                                | long pathname             |                      |
|   302 | sys_prlimi t64          | pid_t pid                           | unsigned int  resource          | const struct  rlimit64 *new_rlim         | struct rlimit64  *old_rlim              |                           |                      |
|   303 | sys_name _to_handl e_at | int dfd                             | const char  *name               | struct file_handle  *handle              | int *mnt_id                             | int flag                  |                      |
|   304 | sys_open_ by_handle _at | int dfd                             | const char  *name               | struct file_handle  *handle              | int *mnt_id                             | int flags                 |                      |
|   305 | sys_clock_ adjtime      | clockid_t  which_clock              | struct timex *tx                |                                          |                                         |                           |                      |
|   306 | sys_syncfs              | int fd                              |                                 |                                          |                                         |                           |                      |
|   307 | sys_send mmsg           | int fd                              | struct mmsghdr  *mmsg           | unsigned int vlen                        | unsigned int flags                      |                           |                      |
|   308 | sys_setns               | int fd                              | int nstype                      |                                          |                                         |                           |                      |
|   309 | sys_getcp u             | unsigned *cpup                      | unsigned *nodep                 | struct  getcpu_cache  *unused            |                                         |                           |                      |
|   310 | sys_proce ss_vm_rea dv  | pid_t pid                           | const struct iovec *lvec        | unsigned long  liovcnt                   | const struct iovec  *rvec               | unsigned long  riovcnt    | unsigned long  flags |
|   311 | sys_proce ss_vm_wri tev | pid_t pid                           | const struct iovec *lvec        | unsigned long  liovcnt                   | const struct iovcc  *rvec               | unsigned long  riovcnt    | unsigned long  flags |
|   312 | sys_kcmp                | pid_t pid1                          | pid_t pid2                      | int type                                 | unsigned long idx1                      | unsigned long  idx2       |                      |
|   313 | sys_finit_ module       | int fd                              | const char  __user *uargs       | int flags                                |                                         |                           |                      |
|   314 | sys_sched _setattr      | pid_t pid                           | struct sched_attr  __user *attr | unsigned int flags                       |                                         |                           |                      |
|   315 | sys_sched _getattr      | pid_t pid                           | struct sched_attr  __user *attr | unsigned int size                        | unsigned int flags                      |                           |                      |
|   316 | sys_rena meat2          | int olddfd                          | const char  __user *oldname     | int newdfd, const  char __user  *newname | unsigned int flags                      |                           |                      |
|   317 | sys_secco mp            | unsigned int op                     | unsigned int flags              | const char __user  *uargs                |                                         |                           |                      |
|   318 | sys_getra ndom          | char __user *buf                    | size_t count                    | unsigned int flags                       |                                         |                           |                      |
|   319 | sys_memf d_create       | const char  __user  *uname_ptr      | unsigned int flags              |                                          |                                         |                           |                      |
|   320 | sys_kexec _file_load    | int kernel_fd                       | int initrd_fd                   | unsigned long  cmdline_len               | const char __user  *cmdline_ptr         | unsigned long  flags      |                      |
|   321 | sys_bpf                 | int cmd                             | union bpf_attr  *attr           | unsigned int size                        |                                         |                           |                      |
|   322 | stub_exec veat          | int dfd                             | const char  __user *filename    | const char __user  *const __user  *argv  | const char __user  *const __user  *envp | int flags                 |                      |

---

## Página 35

## Tutorial Rápido:

```
Para ver si el procesador soporta modo de 64bits: lscpu|grep "CPU op-mode" Para instalar nasm: sudo apt-get install nasm Para compilar el código: nasm -f elf64 -o hello.o hello.asm Para linkear el código: ld hello.o -o hello Para correrlo: ./hello
```

## Hola Mundo:

```
;En esta sección se definen variables section .data ;se crea un vector de variables de 8 bits que inician en la ;etiqueta "text", y finealiza con un enter "10" text db "Hello, World!", 10 ;En esta sección se declaran las etiquetas en el programa, la etiqueta ;_start es obligatoria porque marca el inicio del mismo section .text global _start _start: mov rax, 1 mov rdi, 1 mov rsi, text mov rdx, 14 syscall mov rax, 60 mov rdi, 0 syscall
```

## Sub-Rutina:

```
section .data text db "Hello, World!", 10 section .text global _start _start: call _printHello mov rax, 60 mov rdi, 0 syscall _printHello: mov rax, 1 mov rdi, 1 mov rsi, text mov rdx, 14 syscall ret
```

## Get input:

---

## Página 36

```
section .data Text1 db "what is your name?" Text2 db "Hello," section .bss name resb 16 section .text global _start _start: call _printText1 call _getName call _printText2 call _printName mov rax, 60 mov rdi, 0 syscall _getName: mov rax, 0 mov rdi, 0 mov rsi, name mov rdx, 16 syscall ret _printText1: mov rax,1 mov rdi, 1 mov rsi, Text1 mov rdx, 18 syscall ret _printText2: mov rax,1 mov rdi, 1 mov rsi, Text2 mov rdx, 7 syscall ret _printName: mov rax,1 mov rdi, 1 mov rsi, name mov rdx, 16 syscall
```

```
ret Math_Stack:
```

```
section .data digit db 0, 10 section .text global _start _start: call _printDigit
```

---

## Página 37

```
mov rax, 60 mov rdi, 0 syscall _printDigit: add rax, 48 mov [digit], al mov rax, 1 mov rdi, 1 mov rsi, digit mov rdx, 2 syscall ret
```

## Read\_File:

```
%include "linux64.inc" section .data filename db "myfile.txt",0 section .bss text resb 18 section .text global _start _start: ; Open the file mov rax, SYS_OPEN mov rdi, filename mov rsi, O_RDONLY mov rdx, 0 syscall ;read from the file push rax mov rdi, rax mov rax, SYS_READ mov rsi, text mov rdx, 18 syscall ;close the file mov rax, SYS_CLOSE pop rdi syscall print text exit
```

## Write File:

```
%include "linux64.inc" section .data filename db "myfile.txt",0 text db "Here is some text.",10 section .text global _start
```

---

## Página 38

```
_start: ; Open the file mov rax, SYS_OPEN mov rdi, filename mov rsi, O_CREAT+O_WRONLY mov rdx, 0644o syscall ;write to the file push rax mov rdi, rax mov rax, SYS_WRITE mov rsi, text mov rdx, 18 syscall ;close the file mov rax, SYS_CLOSE pop rdi syscall exit
```

## Linux64.inc:

```
section .bss digitSpace resb 100 digitSpacePos resb 8 printSpace resb 8 %macro print 1 mov rax, %1 mov [printSpace], rax mov rbx, 0 %%printLoop: mov cl, [rax] cmp cl, 0 je %%endPrintLoop inc rbx inc rax jmp %%printLoop %%endPrintLoop: mov rax, SYS_WRITE mov rdi, STDIN mov rsi, [printSpace] mov rdx, rbx syscall %endmacro %macro printVal 1 mov rax, %1 %%printRAX: mov rcx, digitSpace ; mov rbx, 10 ; mov [rcx], rbx ; inc rcx mov [digitSpacePos], rcx %%printRAXLoop: mov rdx, 0 mov rbx, 10 div rbx push rax add rdx, 48 mov rcx, [digitSpacePos] mov [rcx], dl inc rcx mov [digitSpacePos], rcx
```

---

## Página 39

```
pop rax
```

```
cmp rax, 0 jne %%printRAXLoop %%printRAXLoop2: mov rcx, [digitSpacePos] mov rax, 1 mov rdi, 1 mov rsi, rcx mov rdx, 1 syscall mov rcx, [digitSpacePos] dec rcx mov [digitSpacePos], rcx cmp rcx, digitSpace jge %%printRAXLoop2 %endmacro %macro exit 0 mov rax, SYS_EXIT mov rdi, 0 syscall %endmacro STDIN_FILENO equ 0 STDOUT_FILENO equ 1 STDERR_FILENO equ 2 STDIN equ 0 STDOUT equ 1 STDERR equ 2 O_RDONLY equ 0 O_WRONLY equ 1 O_RDWR equ 2 O_CREAT equ 64 O_EXCL equ 128 O_NOCTTY equ 256 O_TRUNC equ 512 O_APPEND equ 1024 O_NONBLOCK equ 2048 O_NDELAY equ 2048 O_DSYNC equ 4096 O_ASYNC equ 8192 O_DIRECT equ 16384 O_DIRECTORY equ 65536 O_NOFOLLOW equ 131072 O_NOATIME equ 262144 O_CLOEXEC equ 524288 O_SYNC equ 1052672 O_PATH equ 2097152 O_TMPFILE equ 4259840 O_LARGEFILE equ 0 SYS_READ equ 0 SYS_WRITE equ 1 SYS_OPEN equ 2 SYS_CLOSE equ 3 SYS_STAT equ 4 SYS_FSTAT equ 5 SYS_LSTAT equ 6 SYS_POLL equ 7
```

---

## Página 40

```
SYS_LSEEK equ 8 SYS_MMAP equ 9 SYS_MPROTECT equ 10 SYS_MUNMAP equ 11 SYS_BRK equ 12 SYS_RT_SIGACTION equ 13 SYS_RT_SIGPROCMASK equ 14 SYS_RT_SIGRETURN equ 15 SYS_IOCTL equ 16 SYS_PREAD64 equ 17 SYS_PWRITE64 equ 18 SYS_READV equ 19 SYS_WRITEV equ 20 SYS_ACCESS equ 21 SYS_PIPE equ 22 SYS_SELECT equ 23 SYS_SCHED_YIELD equ 24 SYS_MREMAP equ 25 SYS_MSYNC equ 26 SYS_MINCORE equ 27 SYS_MADVISE equ 28 SYS_SHMGET equ 29 SYS_SHMAT equ 30 SYS_SHMCTL equ 31 SYS_DUP equ 32 SYS_DUP2 equ 33 SYS_PAUSE equ 34 SYS_NANOSLEEP equ 35 SYS_GETITIMER equ 36 SYS_ALARM equ 37 SYS_SETITIMER equ 38 SYS_GETPID equ 39 SYS_SENDFILE equ 40 SYS_SOCKET equ 41 SYS_CONNECT equ 42 SYS_ACCEPT equ 43 SYS_SENDTO equ 44 SYS_RECVFROM equ 45 SYS_SENDMSG equ 46 SYS_RECVMSG equ 47 SYS_SHUTDOWN equ 48 SYS_BIND equ 49 SYS_LISTEN equ 50 SYS_GETSOCKNAME equ 51 SYS_GETPEERNAME equ 52 SYS_SOCKETPAIR equ 53 SYS_SETSOCKOPT equ 54 SYS_GETSOCKOPT equ 55 SYS_CLONE equ 56 SYS_FORK equ 57 SYS_VFORK equ 58 SYS_EXECVE equ 59 SYS_EXIT equ 60 SYS_WAIT4 equ 61 SYS_KILL equ 62 SYS_UNAME equ 63 SYS_SEMGET equ 64 SYS_SEMOP equ 65 SYS_SEMCTL equ 66 SYS_SHMDT equ 67 SYS_MSGGET equ 68 SYS_MSGSND equ 69 SYS_MSGRCV equ 70 SYS_MSGCTL equ 71 SYS_FCNTL equ 72 SYS_FLOCK equ 73 SYS_FSYNC equ 74 SYS_FDATASYNC equ 75 SYS_TRUNCATE equ 76 SYS_FTRUNCATE equ 77 SYS_GETDENTS equ 78 SYS_GETCWD equ 79 SYS_CHDIR equ 80
```

---

## Página 41

```
SYS_FCHDIR equ 81 SYS_RENAME equ 82 SYS_MKDIR equ 83 SYS_RMDIR equ 84 SYS_CREAT equ 85 SYS_LINK equ 86 SYS_UNLINK equ 87 SYS_SYMLINK equ 88 SYS_READLINK equ 89 SYS_CHMOD equ 90 SYS_FCHMOD equ 91 SYS_CHOWN equ 92 SYS_FCHOWN equ 93 SYS_LCHOWN equ 94 SYS_UMASK equ 95 SYS_GETTIMEOFDAY equ 96 SYS_GETRLIMIT equ 97 SYS_GETRUSAGE equ 98 SYS_SYSINFO equ 99 SYS_TIMES equ 100 SYS_PTRACE equ 101 SYS_GETUID equ 102 SYS_SYSLOG equ 103 SYS_GETGID equ 104 SYS_SETUID equ 105 SYS_SETGID equ 106 SYS_GETEUID equ 107 SYS_GETEGID equ 108 SYS_SETPGID equ 109 SYS_GETPPID equ 110 SYS_GETPGRP equ 111 SYS_SETSID equ 112 SYS_SETREUID equ 113 SYS_SETREGID equ 114 SYS_GETGROUPS equ 115 SYS_SETGROUPS equ 116 SYS_SETRESUID equ 117 SYS_GETRESUID equ 118 SYS_SETRESGID equ 119 SYS_GETRESGID equ 120 SYS_GETPGID equ 121 SYS_SETFSUID equ 122 SYS_SETFSGID equ 123 SYS_GETSID equ 124 SYS_CAPGET equ 125 SYS_CAPSET equ 126 SYS_RT_SIGPENDING equ 127 SYS_RT_SIGTIMEDWAIT equ 128 SYS_RT_SIGQUEUEINFO equ 129 SYS_RT_SIGSUSPEND equ 130 SYS_SIGALTSTACK equ 131 SYS_UTIME equ 132 SYS_MKNOD equ 133 SYS_USELIB equ 134 SYS_PERSONALITY equ 135 SYS_USTAT equ 136 SYS_STATFS equ 137 SYS_FSTATFS equ 138 SYS_SYSFS equ 139 SYS_GETPRIORITY equ 140 SYS_SETPRIORITY equ 141 SYS_SCHED_SETPARAM equ 142 SYS_SCHED_GETPARAM equ 143 SYS_SCHED_SETSCHEDULER equ 144 SYS_SCHED_GETSCHEDULER equ 145 SYS_SCHED_GET_PRIORITY_MAX equ 146 SYS_SCHED_GET_PRIORITY_MIN equ 147 SYS_SCHED_RR_GET_INTERVAL equ 148 SYS_MLOCK equ 149 SYS_MUNLOCK equ 150 SYS_MLOCKALL equ 151 SYS_MUNLOCKALL equ 152 SYS_VHANGUP equ 153
```

---

## Página 42

```
SYS_MODIFY_LDT equ 154 SYS_PIVOT_ROOT equ 155 SYS__SYSCTL equ 156 SYS_PRCTL equ 157 SYS_ARCH_PRCTL equ 158 SYS_ADJTIMEX equ 159 SYS_SETRLIMIT equ 160 SYS_CHROOT equ 161 SYS_SYNC equ 162 SYS_ACCT equ 163 SYS_SETTIMEOFDAY equ 164 SYS_MOUNT equ 165 SYS_UMOUNT2 equ 166 SYS_SWAPON equ 167 SYS_SWAPOFF equ 168 SYS_REBOOT equ 169 SYS_SETHOSTNAME equ 170 SYS_SETDOMAINNAME equ 171 SYS_IOPL equ 172 SYS_IOPERM equ 173 SYS_CREATE_MODULE equ 174 SYS_INIT_MODULE equ 175 SYS_DELETE_MODULE equ 176 SYS_GET_KERNEL_SYMS equ 177 SYS_QUERY_MODULE equ 178 SYS_QUOTACTL equ 179 SYS_NFSSERVCTL equ 180 SYS_GETPMSG equ 181 SYS_PUTPMSG equ 182 SYS_AFS_SYSCALL equ 183 SYS_TUXCALL equ 184 SYS_SECURITY equ 185 SYS_GETTID equ 186 SYS_READAHEAD equ 187 SYS_SETXATTR equ 188 SYS_LSETXATTR equ 189 SYS_FSETXATTR equ 190 SYS_GETXATTR equ 191 SYS_LGETXATTR equ 192 SYS_FGETXATTR equ 193 SYS_LISTXATTR equ 194 SYS_LLISTXATTR equ 195 SYS_FLISTXATTR equ 196 SYS_REMOVEXATTR equ 197 SYS_LREMOVEXATTR equ 198 SYS_FREMOVEXATTR equ 199 SYS_TKILL equ 200 SYS_TIME equ 201 SYS_FUTEX equ 202 SYS_SCHED_SETAFFINITY equ 203 SYS_SCHED_GETAFFINITY equ 204 SYS_SET_THREAD_AREA equ 205 SYS_IO_SETUP equ 206 SYS_IO_DESTROY equ 207 SYS_IO_GETEVENTS equ 208 SYS_IO_SUBMIT equ 209 SYS_IO_CANCEL equ 210 SYS_GET_THREAD_AREA equ 211 SYS_LOOKUP_DCOOKIE equ 212 SYS_EPOLL_CREATE equ 213 SYS_EPOLL_CTL_OLD equ 214 SYS_EPOLL_WAIT_OLD equ 215 SYS_REMAP_FILE_PAGES equ 216 SYS_GETDENTS64 equ 217 SYS_SET_TID_ADDRESS equ 218 SYS_RESTART_SYSCALL equ 219 SYS_SEMTIMEDOP equ 220 SYS_FADVISE64 equ 221 SYS_TIMER_CREATE equ 222 SYS_TIMER_SETTIME equ 223 SYS_TIMER_GETTIME equ 224 SYS_TIMER_GETOVERRUN equ 225 SYS_TIMER_DELETE equ 226
```

---

## Página 43

```
SYS_CLOCK_SETTIME equ 227 SYS_CLOCK_GETTIME equ 228 SYS_CLOCK_GETRES equ 229 SYS_CLOCK_NANOSLEEP equ 230 SYS_EXIT_GROUP equ 231 SYS_EPOLL_WAIT equ 232 SYS_EPOLL_CTL equ 233 SYS_TGKILL equ 234 SYS_UTIMES equ 235 SYS_VSERVER equ 236 SYS_MBIND equ 237 SYS_SET_MEMPOLICY equ 238 SYS_GET_MEMPOLICY equ 239 SYS_MQ_OPEN equ 240 SYS_MQ_UNLINK equ 241 SYS_MQ_TIMEDSEND equ 242 SYS_MQ_TIMEDRECEIVE equ 243 SYS_MQ_NOTIFY equ 244 SYS_MQ_GETSETATTR equ 245 SYS_KEXEC_LOAD equ 246 SYS_WAITID equ 247 SYS_ADD_KEY equ 248 SYS_REQUEST_KEY equ 249 SYS_KEYCTL equ 250 SYS_IOPRIO_SET equ 251 SYS_IOPRIO_GET equ 252 SYS_INOTIFY_INIT equ 253 SYS_INOTIFY_ADD_WATCH equ 254 SYS_INOTIFY_RM_WATCH equ 255 SYS_MIGRATE_PAGES equ 256 SYS_OPENAT equ 257 SYS_MKDIRAT equ 258 SYS_MKNODAT equ 259 SYS_FCHOWNAT equ 260 SYS_FUTIMESAT equ 261 SYS_NEWFSTATAT equ 262 SYS_UNLINKAT equ 263 SYS_RENAMEAT equ 264 SYS_LINKAT equ 265 SYS_SYMLINKAT equ 266 SYS_READLINKAT equ 267 SYS_FCHMODAT equ 268 SYS_FACCESSAT equ 269 SYS_PSELECT6 equ 270 SYS_PPOLL equ 271 SYS_UNSHARE equ 272 SYS_SET_ROBUST_LIST equ 273 SYS_GET_ROBUST_LIST equ 274 SYS_SPLICE equ 275 SYS_TEE equ 276 SYS_SYNC_FILE_RANGE equ 277 SYS_VMSPLICE equ 278 SYS_MOVE_PAGES equ 279 SYS_UTIMENSAT equ 280 SYS_EPOLL_PWAIT equ 281 SYS_SIGNALFD equ 282 SYS_TIMERFD_CREATE equ 283 SYS_EVENTFD equ 284 SYS_FALLOCATE equ 285 SYS_TIMERFD_SETTIME equ 286 SYS_TIMERFD_GETTIME equ 287 SYS_ACCEPT4 equ 288 SYS_SIGNALFD4 equ 289 SYS_EVENTFD2 equ 290 SYS_EPOLL_CREATE1 equ 291 SYS_DUP3 equ 292 SYS_PIPE2 equ 293 SYS_INOTIFY_INIT1 equ 294 SYS_PREADV equ 295 SYS_PWRITEV equ 296 SYS_RT_TGSIGQUEUEINFO equ 297 SYS_PERF_EVENT_OPEN equ 298 SYS_RECVMMSG equ 299
```

---

## Página 44

SYS\_FANOTIFY\_INIT equ 300 SYS\_FANOTIFY\_MARK equ 301 SYS\_PRLIMIT64 equ 302 SYS\_NAME\_TO\_HANDLE\_AT equ 303 SYS\_OPEN\_BY\_HANDLE\_AT equ 304 SYS\_CLOCK\_ADJTIME equ 305 SYS\_SYNCFS equ 306 SYS\_SENDMMSG equ 307 SYS\_SETNS equ 308 SYS\_GETCPU equ 309 SYS\_PROCESS\_VM\_READV equ 310 SYS\_PROCESS\_VM\_WRITEV equ 311 SYS\_KCMP equ 312 SYS\_FINIT\_MODULE equ 313 SYS\_SCHED\_SETATTR equ 314 SYS\_SCHED\_GETATTR equ 315 SYS\_RENAMEAT2 equ 316 SYS\_SECCOMP equ 317 SYS\_GETRANDOM equ 318 SYS\_MEMFD\_CREATE equ 319 SYS\_KEXEC\_FILE\_LOAD equ 320 SYS\_BPF equ 321 STUB\_EXECVEAT equ 322 USERFAULTFD equ 323 MEMBARRIER equ 324 MLOCK2 equ 325 COPY\_FILE\_RANGE equ 326 PREADV2 equ 327 PWRITEV2 equ 328
