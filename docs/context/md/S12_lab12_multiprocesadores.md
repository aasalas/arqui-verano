<!-- Fuente: docs/context/presentaciones/Semana_12/lab12_multiprocesadores.html | Docling, ocr=True -->
# lab12_multiprocesadores

# Multiprocesadores

Speedup, memoria centralizada y distribuida, paso de mensajes, memoria compartida, consistencia, coherencia de caché (MESI) y sincronización, estudiados con teoría y comprobados con programas en ensamblador x86-64 (NASM) sobre Linux, depurados con GDB.

**Base teórica:** Schaum's Outline of Computer Architecture, cap. 12 **Herramientas:** nasm, gcc (enlazador), gdb, Linux x86-64 con ≥ 2 núcleos

Objetivos de aprendizaje

Al terminar este laboratorio el estudiante será capaz de:

1. Describir las arquitecturas multiprocesador básicas: sistemas de **memoria centralizada** y de **memoria distribuida** .
2. Calcular y explicar el **speedup** de un multiprocesador, incluidas las causas comunes de speedup **sublineal** y **superlineal** .
3. Distinguir los modelos de programación de **memoria compartida** y de **paso de mensajes** , y compararlos.
4. Explicar el protocolo de coherencia **MESI** y los requisitos de la **consistencia fuerte** de memoria.
5. Observar todo lo anterior en hardware real mediante programas NASM, mediciones de tiempo y sesiones de GDB.

## 0 Preparación del entorno

Todos los programas son de 64 bits, siguen la convención de llamadas **System V AMD64** (argumentos en `rdi, rsi, rdx, rcx, r8, r9` ; flotantes en `xmm0...` ; pila alineada a 16 bytes antes de cada `call` ) y usan la biblioteca `libpthread` para crear hilos. Se ensamblan con NASM y se enlazan con `gcc` , que añade el código de arranque de la biblioteca de C. Así el ensamblador se dedica a lo que interesa (la memoria, los hilos y las instrucciones atómicas) y no a reimplementar `printf` .

Instalación (Debian / Ubuntu) Copiar

```
$ sudo apt install nasm gcc gdb make
$ nproc                     # número de procesadores lógicos disponibles
$ lscpu | grep -i -E "core|socket|numa|cache"
```

Cree una carpeta `lab12/` con los archivos de este laboratorio (cada listado tiene botones Copiar y Descargar ). La compilación de un ejercicio individual es siempre la misma:

Compilar un ejercicio Copiar

```
$ nasm -f elf64 -g -F dwarf ex02_speedup.asm      # -g -F dwarf: información para GDB
$ gcc -no-pie ex02_speedup.o -o ex02_speedup -lpthread
# o bien, todo de una vez:
$ make
```

Makefile

Makefile Copiar Descargar

```
# Laboratorio 12 - Multiprocesadores (NASM x86-64 / Linux) ASM    = nasm
AFLAGS = -f elf64 -g -F dwarf
LD     = gcc
LFLAGS = -no-pie
LIBS   = -lpthread

PROGS = ex01_cpuid ex02_speedup ex03_cache ex04_msgpass ex05_shm \
        ex06_consistencia ex07_coherencia ex08_candados ex09_barreras

all: $(PROGS)

%.o: %.asm sync.inc
	$(ASM) $(AFLAGS) $< -o $@

%: %.o
	$(LD) $(LFLAGS) $< -o $@ $(LIBS)

clean:
	rm -f *.o $(PROGS)

.PHONY: all clean
.SECONDARY:
```

#### Rutinas comunes: sync.inc

Varios ejercicios incluyen ( `%include "sync.inc"` ) tres utilidades que se estudian a lo largo del laboratorio: un reloj en nanosegundos ( `now_ns` ), un **candado** de espera activa ( `spin_lock` y `spin_unlock` ) y una **barrera** centralizada ( `barrier_wait` ). Léalas ahora por encima y vuelva a ellas en la sección 5.6.

Ver `sync.inc`

sync.inc Copiar Descargar

```
; =====================================================================
; sync.inc  -  Rutinas comunes del Laboratorio 12 (x86-64, System V ABI)
;   now_ns        : tiempo monotónico en nanosegundos  -> rax
;   spin_lock     : adquiere un candado (test-and-test-and-set con XCHG)
;   spin_unlock   : libera el candado
;   barrier_wait  : barrera centralizada con contador + generación
; =====================================================================
extern clock_gettime section .text ; ---------------------------------------------------------------------
; uint64_t now_ns(void)
; ---------------------------------------------------------------------
now_ns : sub rsp , 24 ; 8 (ret) + 24 = 32 -> pila alineada a 16 mov edi , 1 ; CLOCK_MONOTONIC mov rsi , rsp ; struct timespec en la pila call clock_gettime mov rax , [ rsp ] ; tv_sec imul rax , rax , 1000000000 add rax , [ rsp + 8 ] ; + tv_nsec add rsp , 24 ret
; ---------------------------------------------------------------------
; void spin_lock(uint64_t *lock)        rdi = &lock   (0 = libre, 1 = ocupado)
;   XCHG con operando en memoria lleva LOCK implícito: es atómico y
;   además actúa como barrera completa de memoria (full fence).
; ---------------------------------------------------------------------
spin_lock : .try : mov eax , 1 xchg rax , [ rdi ] ; test-and-set atómico test rax , rax jz .got ; estaba libre -> lo tenemos mov edx , 4096 ; giros antes de ceder la CPU
.wait : pause ; pista al CPU: estamos en un spin-loop cmp qword [ rdi ], 0 ; "test" solo lectura: la línea queda en S je .try ; parece libre -> reintentar el XCHG dec edx jnz .wait mov eax , 24 ; sched_yield() por si hay más hilos que CPUs syscall jmp .try .got : ret
; ---------------------------------------------------------------------
; void spin_unlock(uint64_t *lock)
;   En x86 (TSO) un store simple tiene semántica "release": todas las
;   escrituras previas son visibles antes que esta.
; ---------------------------------------------------------------------
spin_unlock : mov qword [ rdi ], 0 ret
; ---------------------------------------------------------------------
; void barrier_wait(barrier_t *b)       rdi = &b
;   barrier_t: [0] contador de llegadas
;              [8] generación (cambia cuando todos llegaron)
;             [16] número de hilos participantes
; ---------------------------------------------------------------------
barrier_wait : mov r8 , [ rdi + 8 ] ; generación actual (leer ANTES de llegar) mov eax , 1 lock xadd [ rdi ], rax ; llegada atómica: rax = valor anterior inc rax cmp rax , [ rdi + 16 ] jne .spin_init mov qword [ rdi ], 0 ; último en llegar: reinicia contador inc r8 mov [ rdi + 8 ], r8 ; ... y libera a todos (nueva generación) ret
.spin_init : mov edx , 4096
.spin : pause cmp [ rdi + 8 ], r8 jne .done ; la generación cambió: todos llegaron dec edx jnz .spin push rdi push r8 mov eax , 24 ; sched_yield() syscall pop r8 pop rdi jmp .spin_init .done : ret
```

Nota sobre las mediciones

Las salidas de referencia de esta guía se obtuvieron en una máquina virtual Linux con **2 núcleos** Intel Xeon (L1d 48 KB, L2 2 MB privados por núcleo, L3 compartida). Sus números serán distintos. Lo que interesa son las **tendencias** y las **razones** . Ejecute cada medición al menos 3 veces y reporte la mediana. Cierre otros programas pesados mientras mide.

## 1 Introducción

Teoría · §12.2

Un **multiprocesador** usa más de un procesador para aumentar el rendimiento. Los primeros sistemas lo hacían para mejorar el **throughput** (productividad): ejecutaban trabajos *independientes* en procesadores distintos. Más tarde la investigación se centró en **reducir el tiempo de ejecución de una sola aplicación** , repartiendo el trabajo de un mismo programa entre varios procesadores.

La motivación es tecnológica. Las técnicas para acelerar un solo procesador, como el paralelismo a nivel de instrucción (ILP), las cachés y la segmentación (pipelining), dan **rendimientos decrecientes** a medida que se les dedica más área del chip. Eso pone un techo al rendimiento de un único procesador en una tecnología de fabricación dada. Si se reparte el trabajo de un programa entre varios procesadores, se puede superar ese techo.

Hoy esa idea está en cualquier computadora: un procesador *multinúcleo* es un multiprocesador en un solo chip. Antes de programarlo, conviene averiguar qué hardware tenemos.

### EJERCICIO 1 Identificar el multiprocesador con CPUID

La instrucción `CPUID` devuelve en `EAX, EBX, ECX, EDX` información del procesador según la *hoja* pedida en `EAX` :

- **Hoja 0** : cadena del fabricante en `EBX:EDX:ECX` .
- **Hoja 1** : `EBX[23:16]` = procesadores lógicos por paquete y `EBX[15:8]×8` = tamaño de la línea de caché, que es la **unidad de coherencia** de la sección 5.
- **Hoja 4** (Intel): una sub-hoja por cada caché, con su nivel, tamaño, asociatividad y **cuántos procesadores lógicos la comparten** . En AMD la información equivalente está en la hoja `0x8000001D` .

Fragmento: decodificación de la hoja 4 Copiar

```
mov eax , 4 mov ecx , r12d ; sub-índice = número de caché cpuid and eax , 0x1f ; tipo: 0 = ya no hay más cachés ; vías = EBX[31:22]+1, particiones = EBX[21:12]+1, ; línea = EBX[11:0]+1, conjuntos = ECX+1 ; tamaño = vías * particiones * línea * conjuntos
```

Código completo: `ex01_cpuid.asm`

ex01\_cpuid.asm Copiar Descargar

```
; =====================================================================
; ex01_cpuid.asm - ¿Cuántos procesadores y qué cachés tiene mi máquina?
;   Usa la instrucción CPUID (hojas 0, 1 y 4) y sysconf().
;   Compilar:  nasm -f elf64 -g -F dwarf ex01_cpuid.asm
;              gcc -no-pie ex01_cpuid.o -o ex01_cpuid
; =====================================================================
default rel
extern printf, sysconf global main section .data fmt_v db "Fabricante (CPUID.0)                         : %s" , 10 , 0
fmt_l db "Procesadores lógicos/paquete (CPUID.1 EBX[23:16]): %d" , 10 , 0
fmt_c db "Tamaño de línea de caché (CPUID.1 EBX[15:8]*8)   : %d bytes" , 10 , 0
fmt_n db "Procesadores en línea (sysconf)              : %ld" , 10 , 10 , 0
fmt_h db "Jerarquía de caché (CPUID.4):" , 10 , 0
fmt_k db "  L%d %-13s %8d KB  línea=%d B  vías=%-3d compartida por <= %d CPU lógicas" , 10 , 0
s_data db "datos" , 0
s_inst db "instrucciones" , 0
s_unif db "unificada" , 0
section .bss vendor resb 16
section .text main : push rbx push r12 push r13 push r14 push r15 ; 5 pushes + ret = 48 -> alineada sub rsp , 16 ; espacio para el 7º argumento de printf ; ---- CPUID hoja 0: cadena del fabricante en EBX:EDX:ECX ---- xor eax , eax cpuid mov [vendor], ebx mov [vendor+ 4 ], edx mov [vendor+ 8 ], ecx mov byte [vendor+ 12 ], 0 lea rdi , [fmt_v] lea rsi , [vendor] xor eax , eax call printf ; ---- CPUID hoja 1 ---- mov eax , 1 cpuid mov r12d , ebx mov esi , r12d shr esi , 16 and esi , 0xff ; procesadores lógicos por paquete lea rdi , [fmt_l] xor eax , eax call printf mov esi , r12d shr esi , 8 and esi , 0xff shl esi , 3 ; CLFLUSH line size * 8 = bytes lea rdi , [fmt_c] xor eax , eax call printf ; ---- sysconf(_SC_NPROCESSORS_ONLN = 84) ---- mov edi , 84 call sysconf mov rsi , rax lea rdi , [fmt_n] xor eax , eax call printf lea rdi , [fmt_h] xor eax , eax call printf ; ---- CPUID hoja 4: un sub-índice por cada caché (Intel) ---- xor r12d , r12d ; sub-índice
.loop : mov eax , 4 mov ecx , r12d cpuid mov r13d , eax ; guardar EAX and eax , 0x1f ; tipo: 0 = no hay más cachés jz .end mov r14d , eax ; tipo ; tamaño = vías * particiones * línea * conjuntos mov r15d , ebx shr r15d , 22 inc r15d ; vías mov eax , ebx shr eax , 12 and eax , 0x3ff inc eax ; particiones mov r8d , ebx and r8d , 0xfff inc r8d ; tamaño de línea inc ecx ; conjuntos imul eax , r15d imul eax , r8d imul eax , ecx shr eax , 10 ; KB mov ecx , eax ; 4º arg: KB mov r9d , r15d ; 6º arg: vías mov eax , r13d shr eax , 14 and eax , 0xfff inc eax mov [ rsp ], rax ; 7º arg (pila): CPUs que la comparten mov esi , r13d shr esi , 5 and esi , 7 ; 2º arg: nivel lea rdx , [s_data] cmp r14d , 1 je .p lea rdx , [s_inst] cmp r14d , 2 je .p lea rdx , [s_unif] .p : lea rdi , [fmt_k] xor eax , eax call printf inc r12d jmp .loop .end : add rsp , 16 pop r15 pop r14 pop r13 pop r12 pop rbx xor eax , eax ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Ejecución y salida de referencia Copiar

```
$ ./ex01_cpuid Fabricante (CPUID.0)                         : GenuineIntel
Procesadores lógicos/paquete (CPUID.1 EBX[23:16]): 2
Tamaño de línea de caché (CPUID.1 EBX[15:8]*8)   : 64 bytes
Procesadores en línea (sysconf)              : 2

Jerarquía de caché (CPUID.4):
  L1 datos               48 KB  línea=64 B  vías=12  compartida por <= 1 CPU lógicas
  L1 instrucciones       32 KB  línea=64 B  vías=8   compartida por <= 1 CPU lógicas
  L2 unificada         2048 KB  línea=64 B  vías=16  compartida por <= 1 CPU lógicas
  L3 unificada       266240 KB  línea=64 B  vías=20  compartida por <= 2 CPU lógicas
```

Preguntas

1. ¿Cuántos procesadores lógicos tiene su equipo? Compare con `nproc` y `lscpu` .
2. ¿Qué niveles de caché son **privados** de cada núcleo y cuáles son **compartidos** ? ¿Por qué el hecho de que existan cachés privadas obliga a tener un protocolo de coherencia?
3. Anote el tamaño de L1d y L2 por núcleo; los usará en el Ejercicio 3.

## 2 Speedup y rendimiento

Teoría · §12.3

En multiprocesadores, el **speedup** indica cuánto más rápido corre un programa en un sistema con *n* procesadores que en uno con **un** procesador del mismo tipo:

S(n) = T(1) / T(n)

En las gráficas de speedup el origen suele estar en **(1, 1)** y no en (0, 0), porque se mide respecto de una máquina de *un* procesador, no de cero.

### 2.1 Limitaciones del speedup

Teoría · §12.3.1

Un multiprocesador ideal lograría **speedup lineal** : con *n* procesadores el tiempo sería 1/ *n* del tiempo con uno. En la práctica, con pocos procesadores se obtiene un speedup casi lineal; al crecer *n* la curva se separa del ideal y termina aplanándose o incluso cayendo. Las tres razones más comunes son:

1. **Comunicación entre procesadores.** Cuando un procesador calcula un valor que necesita la parte del programa que corre en otro, ese valor tiene que comunicarse, y eso toma tiempo. En un uniprocesador no existe este costo.
2. **Sincronización.** Muchas veces todos los procesadores deben terminar una fase antes de que alguno empiece la siguiente. Por ejemplo, una simulación física por pasos de tiempo (el flujo de aire sobre un objeto) necesita que todos acaben el paso *t* antes de calcular *t* +1. Sincronizar requiere comunicación y añade un costo que el uniprocesador no tiene.
3. **Balance de carga.** A menudo es difícil repartir el trabajo de modo que cada procesador tarde lo mismo. Los que terminan antes quedan ociosos esperando al más lento, y el tiempo total lo fija ese último.

Cuanto mayor es la **latencia de comunicación** , menor es el speedup. La latencia afecta directamente al envío de datos y también a la sincronización, que se implementa como una secuencia de comunicaciones. El balance de carga no depende directamente de la latencia, pero los sistemas con latencia baja pueden usar algoritmos de **balance dinámico** , que mueven trabajo de los procesadores atrasados a los ociosos. Con latencias largas esos algoritmos ayudan menos, porque mover una unidad de trabajo cuesta más.

Un modelo simple que resume lo anterior (problema resuelto 12.1): el programa paralelo debe hacer **todo el trabajo secuencial más** el de comunicación y sincronización, de modo que cada procesador recibe más de 1/ *n* del trabajo original:

T(n) = max i ( trabajo i ) + T comunicación (n) + T sincronización (n)  ⇒  S(n) &lt; n

#### Calculadora: costo de sincronización y comunicación (problemas 12.3 y 12.4)

Iteraciones del lazo

120

Ciclos por iteración

10000

Sincronización al final (ciclos)

50000

Comunicación por iteración y por procesador

0

Calcular

Modelo: T(1) = it·ciclos.  Para n&gt;1: T(n) = ⌈it/n⌉·(ciclos + com·n) + sinc. (Con com = 500 se reproduce el problema 12.4: 1000 ciclos/iteración con 2 procesadores, +500 por cada procesador adicional.)

#### Calculadora: balance de carga con tareas indivisibles (problema 12.5)

Duración de cada tarea (ciclos, separadas por coma)

2000, 4000, 6000, 8000, 10000

Procesadores

2

Repartir óptimamente

### EJERCICIO 2 Speedup y balance de carga con hilos POSIX

El programa tiene **K = 64 tareas indivisibles** ; la tarea *k* cuesta (k+1)·600 000 iteraciones de un generador *xorshift* , así que hay tareas pequeñas y grandes. Se reparten entre *T* hilos de tres maneras:

|   Modo | Reparto                                                                               | Qué ilustra                                                                 |
|--------|---------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
|      0 | Estático por **bloques** : el hilo *i* recibe las tareas contiguas [i·K/T, (i+1)·K/T) | Mal balance: el último bloque contiene las tareas más pesadas               |
|      1 | Estático **cíclico** : *k* = i, i+T, i+2T...                                          | Reparto estático mejor pensado                                              |
|      2 | **Dinámico** : cada hilo toma la siguiente tarea libre de un contador compartido      | Balance dinámico; necesita comunicación (una instrucción atómica por tarea) |

El reparto dinámico es una cola de trabajo de una sola instrucción. `LOCK XADD` lee el contador y le suma 1 de forma **indivisible** , así que dos hilos nunca reciben la misma tarea:

Fragmento de ex02\_speedup.asm: balance dinámico Copiar

```
.dinamico : ; toma la siguiente tarea libre mov eax , 1 lock xadd [next_task], rax ; rax = tarea asignada (atómico) cmp rax , K jae .fin mov rdi , rax call do_task
```

El hilo principal crea los hilos con `pthread_create` y espera con `pthread_join` , que es la sincronización final. Cada hilo guarda sus estadísticas en una ranura de **64 bytes** propia para no compartir líneas de caché (ver Ejercicio 7). El *checksum* sale idéntico en todos los modos: el resultado no depende del reparto.

Código completo: `ex02_speedup.asm`

ex02\_speedup.asm Copiar Descargar

```
; =====================================================================
; ex02_speedup.asm - Speedup y balance de carga con hilos POSIX
;
;   El programa tiene K = 64 tareas indivisibles. La tarea k cuesta
;   (k+1)*BASE iteraciones, es decir, las tareas tienen tamaños distintos
;   (como en el problema resuelto 12.5).  Se reparten entre T hilos:
;
;     modo 0 : reparto estático por BLOQUES   (tareas contiguas)
;     modo 1 : reparto estático CÍCLICO       (k = id, id+T, id+2T, ...)
;     modo 2 : reparto DINÁMICO               (cola compartida con LOCK XADD)
;
;   Uso:   ./ex02_speedup  <hilos 1..64>  <modo 0|1|2>
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex02_speedup.asm
;     gcc -no-pie ex02_speedup.o -o ex02_speedup -lpthread
; =====================================================================
default rel
extern printf, atoi, pthread_create, pthread_join global main, worker, do_task K equ 64 ; número de tareas
BASE equ 600000 ; iteraciones de la tarea más pequeña
MAXT equ 64
section .data usage db "uso: %s <hilos 1..64> <modo 0=bloques 1=ciclico 2=dinamico>" , 10 , 0
fmt_hdr db "hilos=%ld  modo=%ld  tiempo=%.1f ms  checksum=%016lx" , 10 , 0
fmt_thr db "  hilo %2ld: %2ld tareas, %10ld iteraciones, ocupado %.1f ms" , 10 , 0
align 8
ms_div dq 1000000.0
section .bss nthreads resq 1
mode resq 1
alignb 64
next_task resq 8 ; contador compartido (su propia línea)
alignb 64
tids resq MAXT alignb 64
; Estadísticas por hilo, 64 bytes c/u para no compartir líneas de caché:
;   [+0] checksum  [+8] tareas  [+16] iteraciones  [+24] ns ocupado
stats resb 64 *MAXT %include "sync.inc"
section .text ; ---------------------------------------------------------------------
; do_task: rdi = k   -> ejecuta (k+1)*BASE iteraciones de xorshift64
;           devuelve rax = estado final, rdx = iteraciones realizadas
; ---------------------------------------------------------------------
do_task : lea rcx , [ rdi + 1 ] imul rcx , rcx , BASE ; iteraciones mov rdx , rcx lea rax , [ rdi + 1 ] ; semilla determinista por tarea
.l : mov r8 , rax ; x ^= x << 13 shl r8 , 13 xor rax , r8 mov r8 , rax ; x ^= x >> 7 shr r8 , 7 xor rax , r8 mov r8 , rax ; x ^= x << 17 shl r8 , 17 xor rax , r8 dec rcx jnz .l ret
; ---------------------------------------------------------------------
; void *worker(void *id)
; ---------------------------------------------------------------------
worker : push rbx push r12 push r13 push r14 push r15 ; pila alineada (5 pushes + ret) mov r12 , rdi ; id xor r13 , r13 ; checksum local xor r14 , r14 ; tareas hechas xor r15 , r15 ; iteraciones hechas call now_ns mov rbx , rax ; t_inicio mov rax , [mode] cmp rax , 1 je .ciclico cmp rax , 2 je .dinamico .bloques : ; [id*K/T , (id+1)*K/T) mov rax , r12 imul rax , rax , K xor edx , edx div qword [nthreads] push rax ; inicio (se guarda en la pila) lea rax , [ r12 + 1 ] imul rax , rax , K xor edx , edx div qword [nthreads] push rax ; fin
.b_loop : mov rdi , [ rsp + 8 ] cmp rdi , [ rsp ] jae .b_end call do_task add r13 , rax add r15 , rdx inc r14 inc qword [ rsp + 8 ] jmp .b_loop .b_end : add rsp , 16 jmp .fin .ciclico : ; k = id, id+T, id+2T ... push r12 push r12 ; [rsp] = k actual (2 pushes: alineado)
.c_loop : mov rdi , [ rsp ] cmp rdi , K jae .c_end call do_task add r13 , rax add r15 , rdx inc r14 mov rax , [nthreads] add [ rsp ], rax jmp .c_loop .c_end : add rsp , 16 jmp .fin .dinamico : ; toma la siguiente tarea libre mov eax , 1 lock xadd [next_task], rax ; rax = tarea asignada (atómico) cmp rax , K jae .fin mov rdi , rax call do_task add r13 , rax add r15 , rdx inc r14 jmp .dinamico .fin : call now_ns sub rax , rbx mov rdi , r12 shl rdi , 6 ; id * 64 lea rsi , [stats] add rsi , rdi mov [ rsi ], r13 mov [ rsi + 8 ], r14 mov [ rsi + 16 ], r15 mov [ rsi + 24 ], rax pop r15 pop r14 pop r13 pop r12 pop rbx xor eax , eax ret
; ---------------------------------------------------------------------
main : push rbx push r12 push r13 push r14 ; 4 pushes + ret = 40 -> desalineada sub rsp , 8 ; ... ahora alineada mov rbx , rsi ; argv cmp edi , 3 jge .args_ok lea rdi , [usage] mov rsi , [ rbx ] xor eax , eax call printf mov eax , 1 jmp .ret .args_ok : mov rdi , [ rbx + 8 ] call atoi cmp eax , 1 jge .t1 mov eax , 1
.t1 : cmp eax , MAXT jle .t2 mov eax , MAXT .t2 : mov [nthreads], rax mov rdi , [ rbx + 16 ] call atoi mov [mode], rax call now_ns mov r14 , rax ; t0 xor r12 , r12 ; crear T hilos
.create : cmp r12 , [nthreads] jae .join_init lea rdi , [tids] lea rdi , [ rdi + r12 * 8 ] ; &tids[i] xor esi , esi ; atributos por defecto lea rdx , [worker] mov rcx , r12 ; argumento = id call pthread_create inc r12 jmp .create .join_init : xor r12 , r12
.join : cmp r12 , [nthreads] jae .joined lea rax , [tids] mov rdi , [ rax + r12 * 8 ] xor esi , esi call pthread_join ; sincronización final ("barrera") inc r12 jmp .join .joined : call now_ns sub rax , r14 ; tiempo total (ns) ; checksum global = suma de los checksums parciales xor r13 , r13 xor r12 , r12 lea rcx , [stats] .sum : cmp r12 , [nthreads] jae .print mov rdx , r12 shl rdx , 6 add r13 , [ rcx + rdx ] inc r12 jmp .sum .print : cvtsi2sd xmm0 , rax divsd xmm0 , [ms_div] lea rdi , [fmt_hdr] mov rsi , [nthreads] mov rdx , [mode] mov rcx , r13 mov eax , 1 ; 1 argumento en registro XMM call printf xor r12 , r12
.pthr : cmp r12 , [nthreads] jae .done mov rax , r12 shl rax , 6 lea r13 , [stats] add r13 , rax cvtsi2sd xmm0 , qword [ r13 + 24 ] divsd xmm0 , [ms_div] lea rdi , [fmt_thr] mov rsi , r12 mov rdx , [ r13 + 8 ] mov rcx , [ r13 + 16 ] mov eax , 1 call printf inc r12 jmp .pthr .done : xor eax , eax
.ret : add rsp , 8 pop r14 pop r13 pop r12 pop rbx ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia (2 núcleos) Copiar

```
$ ./ex02_speedup 1 0 hilos=1  modo=0  tiempo=2688.2 ms  checksum=ecc88861f1970334 $ ./ex02_speedup 2 0 hilos=2  modo=0  tiempo=2022.0 ms  checksum=ecc88861f1970334
  hilo  0: 32 tareas,  316800000 iteraciones, ocupado 703.1 ms
  hilo  1: 32 tareas,  931200000 iteraciones, ocupado 2021.8 ms $ ./ex02_speedup 2 1 hilos=2  modo=1  tiempo=1379.5 ms  checksum=ecc88861f1970334
  hilo  0: 32 tareas,  614400000 iteraciones, ocupado 1346.8 ms
  hilo  1: 32 tareas,  633600000 iteraciones, ocupado 1379.3 ms $ ./ex02_speedup 2 2 hilos=2  modo=2  tiempo=1366.9 ms  checksum=ecc88861f1970334
  hilo  0: 32 tareas,  633600000 iteraciones, ocupado 1366.7 ms
  hilo  1: 32 tareas,  614400000 iteraciones, ocupado 1318.8 ms
```

Con bloques, el hilo 0 hace las tareas 0-31 (suma de costos 1+...+32 = 528 unidades) y el hilo 1 las 32-63 (33+...+64 = 1552 unidades). El speedup máximo posible es 2080/1552 ≈ **1.34** , y se midió 2688/2022 ≈ 1.33. Los modos cíclico y dinámico se acercan a 2.

#### Procedimiento

1. Compile y ejecute con *T* = 1, 2, 4, 8 y, si su equipo los tiene, con *T* = número de núcleos y el doble. Use los tres modos.
2. Llene la tabla y grafique S(T) de los tres modos junto a la recta ideal S = T.

|   T | T(n) modo 0 [ms]   |   S modo 0 | T(n) modo 1 [ms]   |   S modo 1 | T(n) modo 2 [ms]   |   S modo 2 |
|-----|--------------------|------------|--------------------|------------|--------------------|------------|
|   1 |                    |       1.00 |                    |       1.00 |                    |       1.00 |
|   2 |                    |            |                    |            |                    |            |
|   4 |                    |            |                    |            |                    |            |
|   8 |                    |            |                    |            |                    |            |

GDB · ver los hilos trabajando

Copiar

```
$ gdb -q ./ex02_speedup
(gdb) break do_task
(gdb) run 2 2 Thread 2 "ex02_speedup" hit Breakpoint 1, do_task () at ex02_speedup.asm:52 (gdb) continue Thread 3 "ex02_speedup" hit Breakpoint 1, do_task () at ex02_speedup.asm:52 (gdb) continue Thread 2 "ex02_speedup" hit Breakpoint 1, do_task () at ex02_speedup.asm:52 (gdb) info threads Id   Target Id                                      Frame
  1    Thread 0x7ffff7faa740 (LWP 631) "ex02_speedup" __futex_abstimed_wait_common64 (...)
* 2    Thread 0x7ffff7bff6c0 (LWP 634) "ex02_speedup" do_task () at ex02_speedup.asm:52
  3    Thread 0x7ffff73fe6c0 (LWP 635) "ex02_speedup" do_task[l] () at ex02_speedup.asm:65 (gdb) x/gd &next_task 0x404180 <next_task>:	3 (gdb) p/d $rdi $1 = 2
```

El hilo 1 ( `main` ) está dormido en `pthread_join` (un *futex* ). Los hilos 2 y 3 se reparten las tareas y `next_task` muestra cuántas se han entregado. Pruebe `thread apply all bt` y `thread 3` seguido de `info registers rdi rcx` .

Preguntas

1. Calcule el speedup **teórico** del modo 0 para T = 4 usando la suma de costos de cada bloque. Compárelo con su medición.
2. ¿Por qué el modo 2 casi nunca es peor que el 1, y en qué situación podría serlo? Piense en el costo de la instrucción `LOCK XADD` y en tareas muy pequeñas.
3. ¿Qué pasa con el speedup cuando T supera el número de núcleos? Explíquelo con las tres causas de §12.3.1.
4. Relacione la columna «ocupado» de cada hilo con el concepto de procesadores ociosos que «esperan a que los demás terminen».

### 2.2 Speedup superlineal

Teoría · §12.3.2

En general el speedup ideal es *n* , pero algunos programas muestran **speedup superlineal** (mayor que *n* con *n* procesadores). Ocurre cuando el programa es *más eficiente* en el multiprocesador y cada procesador termina su parte en menos de 1/ *n* del tiempo uniprocesador. Hay dos razones comunes:

1. **Más caché en total.** Cada procesador suele tener tanta caché como el uniprocesador, así que la caché total del multiprocesador es mayor. Si los datos no caben en la caché de un procesador pero la porción de cada uno sí cabe en la suya, la latencia promedio de memoria baja. Si el uniprocesador de referencia tuviera tanta caché como todo el multiprocesador, ya no habría speedup superlineal.
2. **Mejor estructura.** Algunos programas hacen *menos trabajo* en paralelo. Por ejemplo, una búsqueda exhaustiva de la mejor solución puede, en su versión paralela, examinar las posibilidades en otro orden que descarta más candidatos sin evaluarlos. Si se reescribe el programa secuencial para usar ese mismo orden, el speedup vuelve a ser lineal o menor.

### EJERCICIO 3 Latencia de memoria y speedup superlineal por caché

El programa reserva un arreglo de *TAM* KB formado por nodos de 64 bytes (una línea de caché por nodo), lo divide en *T* porciones y enlaza los nodos de cada porción en un **ciclo aleatorio** con el algoritmo de Sattolo. Cada hilo recorre su porción «persiguiendo punteros». Cada acceso depende del anterior y el orden es aleatorio, así que el *prefetcher* no puede adelantarse y el tiempo por acceso refleja la latencia del nivel de memoria donde viven los datos. El **total** de accesos es fijo (2 25 ) y se reparte entre los hilos, de modo que el trabajo es el mismo para cualquier *T* .

Fragmento de ex03\_cache.asm: el lazo medido Copiar

```
.hop : mov rax , [ rax ] ; p = p->next   (acceso dependiente) dec rcx jnz .hop
```

Código completo: `ex03_cache.asm`

ex03\_cache.asm Copiar Descargar

```
; =====================================================================
; ex03_cache.asm - Latencia de memoria vs. tamaño de datos, y speedup
;                  superlineal por aumento de caché total
;
;   Se reserva un arreglo de TAM KB formado por nodos de 64 bytes (una
;   línea de caché cada uno). El arreglo se divide en T porciones; en cada
;   porción los nodos se enlazan en un ciclo aleatorio (algoritmo de
;   Sattolo) para derrotar al prefetcher. Cada hilo recorre ("persigue
;   punteros") SU porción. El total de accesos es fijo (2^25) y se reparte
;   entre los T hilos, así que el trabajo total es el mismo para cualquier T.
;
;   Uso:   ./ex03_cache <tam_KB> <hilos>
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex03_cache.asm
;     gcc -no-pie ex03_cache.o -o ex03_cache -lpthread
; =====================================================================
default rel
extern printf, atoi, aligned_alloc, malloc, free extern pthread_create, pthread_join global main, chaser ACCESSES equ 1 << 25 ; accesos totales (todos los hilos)
MAXT equ 64
section .data usage db "uso: %s <tam_KB> <hilos>" , 10 , 0
fmt db "tam=%7ld KB  hilos=%2ld  KB/hilo=%7ld  tiempo=%8.1f ms  latencia=%6.2f ns/acceso" , 10 , 0
align 8
ms_div dq 1000000.0
section .bss nthreads resq 1
size_kb resq 1
nodes resq 1 ; puntero al arreglo de nodos
perm resq 1 ; arreglo auxiliar para la permutación
rng resq 1
alignb 64
start resq MAXT ; nodo inicial de cada hilo
tids resq MAXT alignb 64
sink resq MAXT* 8 ; resultado de cada hilo (líneas separadas)
%include "sync.inc"
section .text ; ---------------------------------------------------------------------
; xorshift64 -> rax
; ---------------------------------------------------------------------
rand64 : mov rax , [rng] mov rdx , rax shl rdx , 13 xor rax , rdx mov rdx , rax shr rdx , 7 xor rax , rdx mov rdx , rax shl rdx , 17 xor rax , rdx mov [rng], rax ret
; ---------------------------------------------------------------------
; build_cycle(rdi = primer nodo (índice), rsi = n nodos)
;   Enlaza los nodos [first, first+n) en un único ciclo aleatorio.
; ---------------------------------------------------------------------
build_cycle : push rbx push r12 push r13 mov r12 , rdi ; first mov r13 , rsi ; n mov rbx , [perm] xor ecx , ecx ; perm[i] = first + i
.init : cmp rcx , r13 jae .shuffle lea rax , [ r12 + rcx ] mov [ rbx + rcx * 8 ], rax inc rcx jmp .init .shuffle : ; Sattolo: i = n-1 .. 1, j en [0, i) mov rcx , r13 dec rcx
.s_loop : cmp rcx , 1 jl .link push rcx call rand64 pop rcx xor edx , edx div rcx ; rdx = rand % i mov rax , [ rbx + rcx * 8 ] ; swap perm[i], perm[j] mov r8 ,  [ rbx + rdx * 8 ] mov [ rbx + rcx * 8 ], r8 mov [ rbx + rdx * 8 ], rax dec rcx jmp .s_loop .link : ; nodo[perm[i]].next = &nodo[perm[i+1]] mov r9 , [nodes] xor ecx , ecx
.l_loop : cmp rcx , r13 jae .done lea rdx , [ rcx + 1 ] cmp rdx , r13 jb .nowrap xor edx , edx
.nowrap : mov rax , [ rbx + rcx * 8 ] shl rax , 6 add rax , r9 ; dirección del nodo i mov r8 , [ rbx + rdx * 8 ] shl r8 , 6 add r8 , r9 ; dirección del siguiente mov [ rax ], r8 inc rcx jmp .l_loop .done : mov rax , [ rbx ] ; nodo de inicio = perm[0] shl rax , 6 add rax , r9 pop r13 pop r12 pop rbx ret
; ---------------------------------------------------------------------
; void *chaser(void *id) : recorre su ciclo ACCESSES/T veces
; ---------------------------------------------------------------------
chaser : lea rax , [start] mov rax , [ rax + rdi * 8 ] ; p = start[id] push rdi mov rcx , ACCESSES xchg rax , rcx xor edx , edx div qword [nthreads] ; accesos por hilo xchg rax , rcx
.hop : mov rax , [ rax ] ; p = p->next   (acceso dependiente) dec rcx jnz .hop pop rdi shl rdi , 6 lea rdx , [sink] mov [ rdx + rdi ], rax ; evita que el trabajo sea "inútil" xor eax , eax ret
; ---------------------------------------------------------------------
main : push rbx push r12 push r13 push r14 push r15 mov rbx , rsi cmp edi , 3 jge .ok lea rdi , [usage] mov rsi , [ rbx ] xor eax , eax call printf mov eax , 1 jmp .ret .ok : mov rdi , [ rbx + 8 ] call atoi mov [size_kb], rax mov rdi , [ rbx + 16 ] call atoi cmp eax , 1 jge .a mov eax , 1
.a : cmp eax , MAXT jle .b mov eax , MAXT .b : mov [nthreads], rax mov rax , 88172645463325252 ; semilla del generador mov [rng], rax mov r12 , [size_kb] shl r12 , 4 ; nodos totales = KB*1024/64 = KB*16 mov edi , 64 mov rsi , r12 shl rsi , 6 call aligned_alloc ; nodos alineados a línea de caché mov [nodes], rax mov rdi , r12 shl rdi , 3 call malloc mov [perm], rax mov rax , r12 ; nodos por hilo xor edx , edx div qword [nthreads] mov r13 , rax xor r14 , r14 ; i
.build : cmp r14 , [nthreads] jae .run mov rdi , r14 imul rdi , r13 mov rsi , r13 call build_cycle lea rdx , [start] mov [ rdx + r14 * 8 ], rax inc r14 jmp .build .run : call now_ns mov r15 , rax xor r14 , r14
.cr : cmp r14 , [nthreads] jae .jn0 lea rdi , [tids] lea rdi , [ rdi + r14 * 8 ] xor esi , esi lea rdx , [chaser] mov rcx , r14 call pthread_create inc r14 jmp .cr .jn0 : xor r14 , r14
.jn : cmp r14 , [nthreads] jae .fin lea rax , [tids] mov rdi , [ rax + r14 * 8 ] xor esi , esi call pthread_join inc r14 jmp .jn .fin : call now_ns sub rax , r15 cvtsi2sd xmm0 , rax ; xmm0 = ms divsd xmm0 , [ms_div] ; latencia = ns * T / ACCESSES cvtsi2sd xmm1 , rax cvtsi2sd xmm2 , qword [nthreads] mulsd xmm1 , xmm2 mov rax , ACCESSES cvtsi2sd xmm2 , rax divsd xmm1 , xmm2 mov rax , [size_kb] xor edx , edx div qword [nthreads] mov rcx , rax ; KB por hilo lea rdi , [fmt] mov rsi , [size_kb] mov rdx , [nthreads] mov eax , 2 call printf xor eax , eax
.ret : pop r15 pop r14 pop r13 pop r12 pop rbx ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

#### Parte A: curva de latencia (1 hilo)

Salida de referencia Copiar

```
$ for s in 16 32 256 1024 2048 3072 4096 16384 65536 262144; do ./ex03_cache $s 1; done tam=     16 KB  hilos= 1  KB/hilo=     16  tiempo=    61.4 ms  latencia=  1.83 ns/acceso
tam=     32 KB  hilos= 1  KB/hilo=     32  tiempo=    62.4 ms  latencia=  1.86 ns/acceso
tam=    256 KB  hilos= 1  KB/hilo=    256  tiempo=   195.2 ms  latencia=  5.82 ns/acceso
tam=   1024 KB  hilos= 1  KB/hilo=   1024  tiempo=   416.9 ms  latencia= 12.42 ns/acceso
tam=   2048 KB  hilos= 1  KB/hilo=   2048  tiempo=   963.5 ms  latencia= 28.72 ns/acceso
tam=   3072 KB  hilos= 1  KB/hilo=   3072  tiempo=  1212.9 ms  latencia= 36.15 ns/acceso
tam=   4096 KB  hilos= 1  KB/hilo=   4096  tiempo=  1193.4 ms  latencia= 35.57 ns/acceso
tam=  16384 KB  hilos= 1  KB/hilo=  16384  tiempo=  4106.6 ms  latencia=122.39 ns/acceso
tam=  65536 KB  hilos= 1  KB/hilo=  65536  tiempo=  4455.2 ms  latencia=132.77 ns/acceso
tam= 262144 KB  hilos= 1  KB/hilo= 262144  tiempo=  4830.4 ms  latencia=143.96 ns/acceso
```

Se ven los escalones de la jerarquía: unos 2 ns mientras los datos caben en L1 (48 KB), entre 6 y 12 ns en L2 (2 MB), unos 35 ns más allá de L2 y más de 120 ns cuando hay que ir a memoria principal. En la máquina de referencia también influyen los fallos de TLB.

#### Parte B: speedup superlineal

Escoja un tamaño total **mayor** que la L2 de un núcleo pero **menor** que la suma de las L2 de *T* núcleos, y compare T = 1 con T = 2:

Salida de referencia Copiar

```
$ ./ex03_cache 3072 1 tam=   3072 KB  hilos= 1  KB/hilo=   3072  tiempo=  1187.5 ms  latencia= 35.39 ns/acceso $ ./ex03_cache 3072 2 tam=   3072 KB  hilos= 2  KB/hilo=   1536  tiempo=   187.0 ms  latencia= 11.15 ns/acceso # speedup = 1187.5 / 187.0 = 6.35  > 2  ¡superlineal!
$ ./ex03_cache 262144 1      # 256 MB: no cabe en ninguna caché tam= 262144 KB  hilos= 1  KB/hilo= 262144  tiempo=  4830.4 ms  latencia=143.96 ns/acceso $ ./ex03_cache 262144 2 tam= 262144 KB  hilos= 2  KB/hilo= 131072  tiempo=  2363.5 ms  latencia=140.88 ns/acceso # speedup = 2.04 (lineal: la latencia por acceso no cambió)
```

Por qué ocurre

Con 3 MB y un hilo, los datos no caben en los 2 MB de L2 de ese núcleo, así que cada acceso va a L3 (unos 35 ns). Con dos hilos, cada uno trabaja sobre 1.5 MB que **sí caben en su propia L2** (unos 11 ns). El multiprocesador no solo divide el trabajo: además lo hace más eficiente. Es la primera causa de §12.3.2 y el mismo razonamiento del problema 12.6.

Preguntas

1. Grafique latencia (ns/acceso) contra tamaño (escala logarítmica en X) e identifique L1, L2, L3 y DRAM en su equipo.
2. Prediga con los datos del Ejercicio 1 qué tamaño total produce speedup superlineal con T = 2 y con T = 4. Verifíquelo.
3. ¿Seguiría habiendo speedup superlineal si comparara contra un uniprocesador con el *doble* de L2? Justifique.
4. Proponga un ejemplo de la segunda causa (mejor estructura) que podría programar.

## 3 Sistemas multiprocesador

Teoría · §12.4

Un multiprocesador es un conjunto de procesadores conectados por una **red de comunicaciones** . Los primeros usaban procesadores diseñados especialmente para multiprocesadores. Hoy casi todos usan los mismos procesadores que los uniprocesadores, aprovechando su gran volumen de ventas para bajar costos, y esos procesadores ya integran funciones de soporte multiprocesador. En este capítulo la red se trata como una «caja negra» que permite a cualquier procesador comunicarse con cualquier otro.

Según dónde esté la memoria hay dos organizaciones:

|                 | Memoria centralizada                                                                                                                                                                                                       | Memoria distribuida                                                                                                                                                             |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ventajas        | Todos los datos son accesibles por cualquier procesador. Nunca hay varias copias de un dato en memoria. Diseño y programación más simples.                                                                                 | Más ancho de banda total (un sistema de memoria por procesador). Menor latencia al acceder a la memoria local, que está físicamente cerca.                                      |
| Desventajas     | El ancho de banda **no crece** con el número de procesadores. A cada referencia se le suma la latencia de la red.                                                                                                          | Cada procesador solo accede directamente a su memoria; lo demás exige comunicación. Puede haber varias copias de un dato con valores distintos: el **problema de coherencia** . |
| Mitigación      | Una **caché local** por procesador: solo los fallos viajan por la red, lo que reduce el tráfico y permite más procesadores. A cambio, varias cachés pueden tener copia de una línea y reaparece el problema de coherencia. | El paso de mensajes evita gran parte del problema porque no permite leer ni escribir la memoria de otro procesador.                                                             |
| Cuándo conviene | Pocos procesadores, cuando una memoria (con cachés) satisface la demanda de ancho de banda.                                                                                                                                | Muchos procesadores, o redes con latencia tan larga que la memoria centralizada sería inaceptablemente lenta.                                                                   |

Conexión con su computadora

Un procesador multinúcleo de escritorio es, en esencia, un sistema de **memoria centralizada con cachés privadas** (L1 y L2 por núcleo, como vio en el Ejercicio 1). Los servidores de varios *sockets* son sistemas **NUMA** ( *Non-Uniform Memory Access* ): la memoria está físicamente distribuida, una porción por socket, pero el hardware ofrece un único espacio de direcciones con coherencia (memoria compartida distribuida). Pruebe:

Copiar

```
$ lscpu | grep -i numa
$ ls /sys/devices/system/node/            # un directorio nodeN por banco de memoria
$ numactl --hardware                      # (paquete numactl) distancias entre nodos
```

## 4 Sistemas de paso de mensajes

Teoría · §12.5

Hay dos grandes modelos de programación para multiprocesadores: **memoria compartida** y **paso de mensajes** . En memoria compartida, el sistema de memoria se encarga de la comunicación: todos los procesadores ven los datos que escribe cualquiera. En paso de mensajes la comunicación es **explícita** :

- Para enviar, un procesador ejecuta `SEND(dato, destino)` (normalmente una llamada a procedimiento) y el hardware envía el dato al procesador destino.
- Más tarde el destino ejecuta `RECEIVE(buffer)` , que copia el dato recibido en el buffer y lo deja disponible.
- Si el RECEIVE se ejecuta antes de que llegue el SEND correspondiente, **espera** . Así se impone el orden SEND → RECEIVE.

Cada procesador tiene su **propio espacio de direcciones** y no puede leer ni escribir los datos de otro. Por eso muchos sistemas de paso de mensajes se construyen como máquinas de **memoria distribuida** : obtienen la baja latencia de tener memoria junto a cada procesador sin la complejidad de permitir accesos a memorias ajenas.

### EJERCICIO 4 SEND / RECEIVE entre procesos con espacios de direcciones separados

Dos **procesos** (creados con la llamada al sistema `fork` ) hacen el papel de dos procesadores de una máquina de paso de mensajes: cada uno tiene su propio espacio de direcciones y solo se comunican por un `pipe` del kernel. Las primitivas son llamadas directas al sistema con `SYSCALL` :

Fragmento de ex04\_msgpass.asm: las primitivas Copiar

```
; SEND(rdi = fd, rsi = &dato)
send : mov eax , SYS_WRITE ; write(fd, &dato, 8) mov edx , 8 syscall ret
; RECEIVE(rdi = fd, rsi = &buffer)   -- bloqueante
receive : mov eax , SYS_READ ; read(fd, &buffer, 8) mov edx , 8 syscall ret
```

- **Parte A.** P1 modifica su copia de la variable global `dato` (42), «computa» 1 s y hace `SEND` . P0 ejecuta `RECEIVE` de inmediato y queda **bloqueado** hasta que llega el mensaje. Después P0 imprime el valor recibido y su propia variable `dato` , que sigue en 0.
- **Parte B.** Un «ping-pong» de 100 000 idas y vueltas mide la **latencia de comunicación** por mensaje.

Código completo: `ex04_msgpass.asm`

ex04\_msgpass.asm Copiar Descargar

```
; =====================================================================
; ex04_msgpass.asm - Paso de mensajes: SEND / RECEIVE entre procesos
;
;   Dos procesos (P0 = padre, P1 = hijo) con ESPACIOS DE DIRECCIONES
;   SEPARADOS se comunican solo mediante mensajes explícitos por un
;   pipe del kernel:
;       SEND(dato, destino)  ->  write(fd, &dato, 8)
;       RECEIVE(buffer)      ->  read(fd, &buffer, 8)   (bloqueante)
;
;   Parte A: RECEIVE espera a que se ejecute el SEND correspondiente.
;   Parte B: "ping-pong" para medir la latencia de comunicación.
;
;   Las llamadas al sistema se hacen directamente con SYSCALL; printf
;   solo se usa para mostrar resultados.
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex04_msgpass.asm
;     gcc -no-pie ex04_msgpass.o -o ex04_msgpass
; =====================================================================
default rel
extern printf, fflush, exit global main SYS_READ equ 0
SYS_WRITE equ 1
SYS_PIPE equ 22
SYS_NANOSLEEP equ 35
SYS_FORK equ 57
SYS_WAIT4 equ 61
ROUNDS equ 100000 ; viajes de ida y vuelta en la parte B
section .data dato dq 0 ; cada proceso tendrá SU PROPIA copia
f_a0 db "[P0] Ejecuto RECEIVE (se bloquea hasta que P1 haga SEND)..." , 10 , 0
f_a1 db "[P1] Calculo durante 1 s y luego SEND(dato=%ld, P0)" , 10 , 0
f_a2 db "[P0] RECEIVE completado tras %ld ms: buffer=%ld, mi variable dato=%ld" , 10 , 0
f_b db "[P0] %d viajes ida/vuelta en %ld ms -> latencia ~ %ld ns por mensaje" , 10 , 0
ts_1s dq 1 , 0 ; struct timespec {1 s, 0 ns}
section .bss fd_a resd 2 ; pipe P1 -> P0 (parte A) / P0 -> P1 (parte B)
fd_b resd 2 ; pipe P1 -> P0 (parte B)
buffer resq 1
t0 resq 1
%include "sync.inc"
section .text ; SEND(rdi = fd, rsi = &dato)
send : mov eax , SYS_WRITE mov edx , 8 syscall ret
; RECEIVE(rdi = fd, rsi = &buffer)
receive : mov eax , SYS_READ mov edx , 8 syscall ret
main : push rbx sub rsp , 16 ; alineada ; ================= PARTE A ================= mov eax , SYS_PIPE lea rdi , [fd_a] syscall xor edi , edi call fflush ; vaciar stdout antes de fork() mov eax , SYS_FORK syscall test rax , rax jnz .padre_a ; ---------- hijo: P1 ---------- mov qword [dato], 42 ; solo cambia la copia de P1 lea rdi , [f_a1] mov rsi , [dato] xor eax , eax call printf xor edi , edi call fflush mov eax , SYS_NANOSLEEP ; "computar" 1 segundo lea rdi , [ts_1s] xor esi , esi syscall mov edi , [fd_a+ 4 ] ; extremo de escritura lea rsi , [dato] call send ; SEND(dato, P0) xor edi , edi call exit .padre_a : mov rbx , rax ; pid del hijo lea rdi , [f_a0] xor eax , eax call printf xor edi , edi call fflush call now_ns mov [t0], rax mov edi , [fd_a] ; extremo de lectura lea rsi , [buffer] call receive ; RECEIVE(buffer)  <-- bloquea call now_ns sub rax , [t0] xor edx , edx mov ecx , 1000000 div rcx lea rdi , [f_a2] mov rsi , rax mov rdx , [buffer] mov rcx , [dato] ; ¡sigue en 0 en P0! xor eax , eax call printf mov eax , SYS_WAIT4 mov rdi , rbx xor esi , esi xor edx , edx xor r10 , r10 syscall ; ================= PARTE B ================= mov eax , SYS_PIPE lea rdi , [fd_a] ; P0 -> P1 syscall mov eax , SYS_PIPE lea rdi , [fd_b] ; P1 -> P0 syscall xor edi , edi call fflush mov eax , SYS_FORK syscall test rax , rax jnz .padre_b ; ---------- hijo: eco ---------- mov ebx , ROUNDS .eco : mov edi , [fd_a] lea rsi , [buffer] call receive inc qword [buffer] mov edi , [fd_b+ 4 ] lea rsi , [buffer] call send dec ebx jnz .eco xor edi , edi call exit .padre_b : push rax ; pid del hijo push rax call now_ns mov [t0], rax mov qword [buffer], 0 mov ebx , ROUNDS .ping : mov edi , [fd_a+ 4 ] lea rsi , [buffer] call send ; ping mov edi , [fd_b] lea rsi , [buffer] call receive ; pong dec ebx jnz .ping call now_ns sub rax , [t0] mov rbx , rax ; ns totales xor edx , edx mov rcx , 2 *ROUNDS ; mensajes en total div rcx mov rcx , rax ; ns por mensaje mov rax , rbx xor edx , edx mov r8d , 1000000 div r8 mov rdx , rax ; ms lea rdi , [f_b] mov esi , ROUNDS xor eax , eax call printf pop rdi pop rdi mov eax , SYS_WAIT4 xor esi , esi xor edx , edx xor r10 , r10 syscall add rsp , 16 pop rbx xor eax , eax ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia Copiar

```
$ ./ex04_msgpass [P0] Ejecuto RECEIVE (se bloquea hasta que P1 haga SEND)...
[P1] Calculo durante 1 s y luego SEND(dato=42, P0)
[P0] RECEIVE completado tras 1000 ms: buffer=42, mi variable dato=0
[P0] 100000 viajes ida/vuelta en 2074 ms -> latencia ~ 10373 ns por mensaje
```

GDB · dos espacios de direcciones, la misma dirección virtual

Con `detach-on-fork off` , GDB controla a la vez al padre (inferior 1) y al hijo (inferior 2). Se detiene a P0 justo antes del RECEIVE y a P1 justo antes del SEND, y se examina `dato` en ambos:

Copiar

```
$ gdb -q ./ex04_msgpass
(gdb) set detach-on-fork off
(gdb) break 105                       # call receive  (P0)
(gdb) break 90                        # call send     (P1)
(gdb) run Thread 1.1 "ex04_msgpass" hit Breakpoint 1.1, main.padre_a () at ex04_msgpass.asm:105 (gdb) info inferiors Num  Description       Connection           Executable
* 1    process 716       1 (native)           /home/.../ex04_msgpass
  2    process 719       1 (native)           /home/.../ex04_msgpass (gdb) inferior 2
(gdb) continue Thread 2.1 "ex04_msgpass" hit Breakpoint 2.2, main () at ex04_msgpass.asm:90 (gdb) print/d (long)dato $1 = 42 (gdb) print &dato $2 = (<data variable, no debug info> *) 0x404030 <dato> (gdb) inferior 1
(gdb) print/d (long)dato $3 = 0 (gdb) print &dato $4 = (<data variable, no debug info> *) 0x404030 <dato> (gdb) inferior 2
(gdb) continue                        # P1 ejecuta SEND y termina
(gdb) inferior 1
(gdb) continue                        # el RECEIVE de P0 se completa [P0] RECEIVE completado tras 1015 ms: buffer=42, mi variable dato=0
```

La **misma dirección virtual** ( `0x404030` ) contiene 42 en un proceso y 0 en el otro: son espacios de direcciones distintos. P0 solo puede conocer el valor de P1 si este se lo envía.

Honestidad experimental

Su computadora es, en hardware, un sistema de memoria compartida. Aquí el paso de mensajes es una **emulación** por software: el kernel copia los 8 bytes de un proceso a otro. Por eso la latencia medida (microsegundos) incluye dos llamadas al sistema y cambios de contexto, y es mucho mayor que la de una transferencia de línea de caché entre núcleos (decenas de nanosegundos). En un *cluster* real con MPI y una red de alto rendimiento las latencias son del orden de 1 a 10 µs.

Preguntas

1. ¿Qué propiedad del RECEIVE hace innecesario usar candados o barreras para que P0 lea el dato correcto?
2. Cambie el programa para que P1 haga el SEND *antes* de dormir. ¿Cuánto tarda ahora el RECEIVE? Relaciónelo con los problemas 12.7 b y c.
3. Con la latencia por mensaje medida en la parte B, estime el speedup máximo de un programa que necesita un mensaje cada 20 µs de cómputo útil.

## 5 Sistemas de memoria compartida

Teoría · §12.6

En memoria compartida la comunicación es **implícita** . Existe un **único espacio de direcciones** que todos los procesadores pueden leer y escribir. Cuando un procesador escribe una dirección, cualquier lectura posterior de esa dirección, hecha por cualquier procesador, ve el resultado. El sistema realiza la comunicación necesaria para que las operaciones de memoria sean visibles en todos los procesadores.

### EJERCICIO 5 Un único espacio de direcciones

Este programa contrasta con el anterior en dos partes:

- **Parte A (procesos).** Tras `fork` , una variable global normal queda **privada** (copy-on-write). En cambio, una página creada con `mmap(MAP_SHARED | MAP_ANONYMOUS)` es memoria compartida: lo que escribe P1 lo lee P0 sin ningún SEND ni RECEIVE.
- **Parte B (hilos).** Los hilos de un proceso comparten todo el espacio de direcciones. Un hilo escribe `dato_hilos = 333` y después levanta una `bandera` ; el principal espera la bandera con un *spin loop* y lee el dato.

Fragmento de ex05\_shm.asm Copiar

```
productor : ; hilo productor mov qword [dato_hilos], 333 ; 1) dato mov qword [bandera], 1 ; 2) bandera ...
.espera : ; hilo principal (consumidor) inc rbx pause cmp qword [bandera], 0 je .espera mov rdx , [dato_hilos] ; ¿garantizado que vale 333?
```

Código completo: `ex05_shm.asm`

ex05\_shm.asm Copiar Descargar

```
; =====================================================================
; ex05_shm.asm - Memoria compartida: comunicación IMPLÍCITA
;
;   Parte A (procesos): tras fork(), una variable global normal queda
;   PRIVADA (cada proceso tiene su espacio de direcciones), pero una
;   región creada con mmap(MAP_SHARED) es un ÚNICO espacio visible para
;   ambos: lo que escribe P1 lo lee P0 sin SEND/RECEIVE.
;
;   Parte B (hilos): todos los hilos de un proceso comparten el espacio
;   de direcciones. Un hilo escribe un dato y levanta una bandera; el
;   hilo principal espera la bandera y lee el dato.
;
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex05_shm.asm
;     gcc -no-pie ex05_shm.o -o ex05_shm -lpthread
; =====================================================================
default rel
extern printf, fflush, exit, pthread_create, pthread_join global main, productor SYS_MMAP equ 9
SYS_FORK equ 57
SYS_WAIT4 equ 61
section .data privado dq 0
f_a db "[P0] tras fork: privado=%ld (copia propia)   compartido=%ld (escrito por P1)" , 10 , 0
f_b db "[main] bandera vista tras %ld giros: dato_hilos=%ld (escrito por otro hilo)" , 10 , 0
section .bss compartido resq 1 ; puntero a la página MAP_SHARED
alignb 64
dato_hilos resq 8
alignb 64
bandera resq 8
tid resq 1
section .text ; hilo productor: escribe el dato y luego la bandera
productor : mov qword [dato_hilos], 333 ; 1) dato mov qword [bandera], 1 ; 2) bandera (x86 no reordena store-store) xor eax , eax ret
main : push rbx ; ---------------- PARTE A ---------------- mov eax , SYS_MMAP xor edi , edi ; addr = NULL mov esi , 4096 ; una página mov edx , 3 ; PROT_READ | PROT_WRITE mov r10d , 0x21 ; MAP_SHARED | MAP_ANONYMOUS mov r8 , - 1 ; fd = -1 xor r9d , r9d ; offset = 0 syscall mov [compartido], rax mov qword [ rax ], 0 xor edi , edi call fflush mov eax , SYS_FORK syscall test rax , rax jnz .padre ; ---- hijo P1 ---- mov qword [privado], 111 ; copy-on-write: solo su copia mov rax , [compartido] mov qword [ rax ], 222 ; misma página física que P0 xor edi , edi call exit .padre : mov rdi , rax mov eax , SYS_WAIT4 ; esperar a P1 xor esi , esi xor edx , edx xor r10 , r10 syscall lea rdi , [f_a] mov rsi , [privado] mov rax , [compartido] mov rdx , [ rax ] xor eax , eax call printf ; ---------------- PARTE B ---------------- lea rdi , [tid] xor esi , esi lea rdx , [productor] xor ecx , ecx call pthread_create xor ebx , ebx ; contador de giros
.espera : inc rbx pause cmp qword [bandera], 0 ; lectura de memoria compartida je .espera mov rdx , [dato_hilos] ; x86 no reordena load-load lea rdi , [f_b] mov rsi , rbx xor eax , eax call printf mov rdi , [tid] xor esi , esi call pthread_join pop rbx xor eax , eax ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia Copiar

```
$ ./ex05_shm [P0] tras fork: privado=0 (copia propia)   compartido=222 (escrito por P1)
[main] bandera vista tras 1469 giros: dato_hilos=333 (escrito por otro hilo)
```

Preguntas

1. ¿Quién realizó la «comunicación» del valor 222 de P1 a P0? Compare con el Ejercicio 4.
2. La parte B funciona en x86 porque este no reordena dos escrituras entre sí ni dos lecturas entre sí. En un procesador con un modelo más relajado (por ejemplo, ARM), ¿podría el consumidor ver `bandera = 1` y aun así leer el valor viejo de `dato_hilos` ? Las secciones 5.1 y 5.2 responden esta pregunta.

### 5.1 Modelos de consistencia de memoria

Teoría · §12.6.1

Gran parte de la complejidad de un sistema de memoria compartida viene de que debe dar la **ilusión de una sola memoria** aunque físicamente haya muchas. Sea centralizado o distribuido, siempre habrá cachés por procesador para reducir la latencia, así que pueden existir **varias copias** de un dato. El sistema debe especificar en qué condiciones pueden existir esas copias y hacer cumplir esas condiciones para que los programas funcionen.

El **modelo de consistencia** de un multiprocesador define **cuándo** las operaciones de memoria ejecutadas en un procesador se vuelven visibles en los demás.

- **Consistencia fuerte** : la memoria se comporta exactamente como si hubiera una sola memoria que los procesadores usan por turnos. Es el modelo más común.
- **Consistencia relajada** : varios modelos permiten que distintos procesadores vean valores distintos de un mismo dato hasta que el programa pide explícitamente que las memorias se hagan consistentes.

### 5.2 Consistencia fuerte (secuencial)

Teoría · §12.6.2

Con **consistencia fuerte** , también llamada **secuencial** , el sistema puede ejecutar varias operaciones de memoria en paralelo, pero el resultado debe ser **el mismo que si se hubieran ejecutado en una única memoria compartida** por todos. Es más fácil de programar, porque cualquier escritura es visible de inmediato para todos. Los sistemas relajados exigen más esfuerzo al programador, pero suelen rendir más porque permiten más operaciones en paralelo.

Implementarla exige dos requisitos:

1. **Orden de programa:** en cada procesador, el resultado debe ser el mismo que si las operaciones de memoria ocurrieran en el orden en que aparecen en el programa. Un procesador superescalar fuera de orden ya exige esto a sus programas, así que la consistencia fuerte es compatible con la ejecución fuera de orden.
2. **Orden global único:** en todos los procesadores, el resultado debe ser el mismo que si todas las operaciones hubieran ocurrido en **algún orden secuencial** . Si un procesador ve dos operaciones en cierto orden, todos deben verlas en ese mismo orden.

¿Qué se puede paralelizar sin violar el modelo?

| Operaciones                                                        | ¿En paralelo?     | Razón                                               |
|--------------------------------------------------------------------|-------------------|-----------------------------------------------------|
| Referencias a direcciones **distintas**                            | Sí                | Da el mismo resultado que hacerlas en secuencia     |
| Varias **lecturas** a la misma dirección                           | Sí                | Devuelven el mismo valor en cualquier orden         |
| Lectura y escritura, o varias escrituras, a la **misma** dirección | No: se serializan | Cada escritura debe ocurrir en un instante definido |

¿Y x86?

Los procesadores x86-64 **no** ofrecen consistencia secuencial pura. Implementan **TSO** ( *Total Store Order* ), un modelo levemente relajado. Cada núcleo tiene un **store buffer** donde sus escrituras esperan antes de llegar a la caché, y una lectura posterior a *otra* dirección puede completarse antes de que esa escritura sea visible para los demás. Todas las escrituras se ven en el mismo orden global (requisito 2), pero el orden *escritura → lectura* del requisito 1 se relaja. Para recuperar el orden fuerte donde haga falta, el programador usa `MFENCE` o una instrucción con prefijo `LOCK` (o `XCHG` con memoria), que vacían el store buffer.

### EJERCICIO 6 Prueba de tornasol «Store Buffering» (Dekker)

Dos hilos, con `x = y = 0` al inicio:

| Hilo 0            | Hilo 1            |
|-------------------|-------------------|
| `x ← 1`  `r1 ← y` | `y ← 1`  `r2 ← x` |

**Razonamiento con consistencia fuerte:** en el orden global único, una de las dos escrituras es la primera de las cuatro operaciones. Si es `x←1` , la lectura `r2←x` viene después y lee 1. Si es `y←1` , entonces `r1` = 1. Por lo tanto el resultado **(r1, r2) = (0, 0) es imposible** . El programa repite el experimento un millón de veces, sincronizando a los dos hilos con una **barrera** en cada iteración, y cuenta cada resultado.

Fragmento de ex06\_consistencia.asm (hilo 0) Copiar

```
lea rdi , [barrera] call barrier_wait ; ambos hilos arrancan "a la vez" mov qword [x], 1 ; STORE x ; modo 1: mfence  |  modo 2: el store se hace con XCHG mov rax , [y] ; LOAD y mov [r1], rax lea rdi , [barrera] call barrier_wait ; ambos terminaron
```

Código completo: `ex06_consistencia.asm`

ex06\_consistencia.asm Copiar Descargar

```
; =====================================================================
; ex06_consistencia.asm - ¿Ofrece x86 consistencia FUERTE (secuencial)?
;
;   Prueba de tornasol "Store Buffering" (algoritmo de Dekker):
;        inicialmente x = y = 0
;        Hilo 0:  x = 1 ;  r1 = y          Hilo 1:  y = 1 ;  r2 = x
;
;   Bajo consistencia fuerte existe un orden secuencial global de las
;   cuatro operaciones; en cualquier intercalado alguno de los stores
;   precede a ambos loads, por lo que (r1,r2) = (0,0) es IMPOSIBLE.
;   x86-64 implementa TSO (Total Store Order), un modelo relajado: cada
;   núcleo tiene un "store buffer" y un load puede adelantarse a un store
;   anterior a otra dirección  ->  (0,0) SÍ puede ocurrir.
;
;   Uso:  ./ex06_consistencia <iteraciones> <modo>
;      modo 0 : sin barrera
;      modo 1 : MFENCE entre el store y el load
;      modo 2 : store con XCHG (LOCK implícito = barrera completa)
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex06_consistencia.asm
;     gcc -no-pie ex06_consistencia.o -o ex06_consistencia -lpthread
; =====================================================================
default rel
extern printf, atoi, pthread_create, pthread_join global main, hilo0, hilo1 section .data usage db "uso: %s <iteraciones> <modo 0=nada 1=mfence 2=xchg>" , 10 , 0
f_res db "modo=%ld  iteraciones=%ld" , 10 db "  (r1,r2)=(0,0): %9ld   <-- prohibido con consistencia fuerte" , 10 db "  (r1,r2)=(0,1): %9ld" , 10 db "  (r1,r2)=(1,0): %9ld" , 10 db "  (r1,r2)=(1,1): %9ld" , 10 , 0
align 64
barrera dq 0 , 0 , 2 ; contador, generación, 2 hilos times 5 dq 0
section .bss iters resq 1
mode resq 1
alignb 64
x resq 8 ; cada variable en su propia línea de caché
y resq 8
r1 resq 8
r2 resq 8
cuenta resq 4 ; histograma de resultados
t0 resq 1
t1 resq 1
%include "sync.inc"
section .text ; ---------------- Hilo 0: x = 1 ; r1 = y ----------------
hilo0 : push rbx mov rbx , [iters] .it : lea rdi , [barrera] call barrier_wait ; ambos hilos arrancan "a la vez" mov rcx , [mode] cmp rcx , 2 je .xchg mov qword [x], 1 ; STORE x test rcx , rcx jz .ld mfence ; vacía el store buffer jmp .ld .xchg : mov eax , 1 xchg [x], rax ; STORE atómico (barrera implícita)
.ld : mov rax , [y] ; LOAD y mov [r1], rax lea rdi , [barrera] call barrier_wait ; ambos terminaron ; el hilo 0 anota el resultado y reinicia x, y mov rax , [r1] shl rax , 1 or rax , [r2] lea rdx , [cuenta] inc qword [ rdx + rax * 8 ] mov qword [x], 0 mov qword [y], 0 dec rbx jnz .it pop rbx xor eax , eax ret
; ---------------- Hilo 1: y = 1 ; r2 = x ----------------
hilo1 : push rbx mov rbx , [iters] .it : lea rdi , [barrera] call barrier_wait mov rcx , [mode] cmp rcx , 2 je .xchg mov qword [y], 1 ; STORE y test rcx , rcx jz .ld mfence jmp .ld .xchg : mov eax , 1 xchg [y], rax
.ld : mov rax , [x] ; LOAD x mov [r2], rax lea rdi , [barrera] call barrier_wait dec rbx jnz .it pop rbx xor eax , eax ret
main : push rbx mov rbx , rsi cmp edi , 3 jge .ok lea rdi , [usage] mov rsi , [ rbx ] xor eax , eax call printf mov eax , 1 pop rbx ret
.ok : mov rdi , [ rbx + 8 ] call atoi mov [iters], rax mov rdi , [ rbx + 16 ] call atoi mov [mode], rax lea rdi , [t0] xor esi , esi lea rdx , [hilo0] xor ecx , ecx call pthread_create lea rdi , [t1] xor esi , esi lea rdx , [hilo1] xor ecx , ecx call pthread_create mov rdi , [t0] xor esi , esi call pthread_join mov rdi , [t1] xor esi , esi call pthread_join sub rsp , 16 ; 7º argumento va en la pila mov rax , [cuenta+ 24 ] mov [ rsp ], rax ; (1,1) lea rdi , [f_res] mov rsi , [mode] mov rdx , [iters] mov rcx , [cuenta] ; (0,0) mov r8 ,  [cuenta+ 8 ] ; (0,1) mov r9 ,  [cuenta+ 16 ] ; (1,0) xor eax , eax call printf add rsp , 16 pop rbx xor eax , eax ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia Copiar

```
$ ./ex06_consistencia 1000000 0          # sin barrera de memoria modo=0  iteraciones=1000000
  (r1,r2)=(0,0):     76530   <-- prohibido con consistencia fuerte
  (r1,r2)=(0,1):    765169
  (r1,r2)=(1,0):    151938
  (r1,r2)=(1,1):      6363 $ ./ex06_consistencia 1000000 1          # MFENCE entre store y load modo=1  iteraciones=1000000
  (r1,r2)=(0,0):         0   <-- prohibido con consistencia fuerte
  (r1,r2)=(0,1):    761688
  (r1,r2)=(1,0):     17883
  (r1,r2)=(1,1):    220429 $ ./ex06_consistencia 1000000 2          # store con XCHG (LOCK implícito) modo=2  iteraciones=1000000
  (r1,r2)=(0,0):         0   <-- prohibido con consistencia fuerte
  ...
```

Interpretación

Más de 76 000 veces cada hilo leyó el valor **viejo** de la variable del otro: cada escritura seguía en el store buffer de su núcleo cuando el otro hizo la lectura. Ningún orden secuencial único explica ese resultado, así que x86 sin barreras no es fuertemente consistente. Con `MFENCE` o `XCHG` el resultado prohibido desaparece y se recupera la semántica fuerte **para este fragmento** , a cambio de esperar a que el store buffer se vacíe. Es el compromiso de §12.6.2: el modelo relajado permite más paralelismo en memoria y el programador debe pedir consistencia donde la necesite.

Preguntas

1. Indique cuál de los dos requisitos de la consistencia fuerte viola el resultado (0,0) y por qué.
2. Mida el tiempo ( `time ./ex06_consistencia 5000000 m` ) de los tres modos. ¿Cuánto cuesta la consistencia fuerte en este fragmento?
3. ¿Por qué el algoritmo de exclusión mutua de Dekker o el de Peterson, correctos con consistencia secuencial, **fallan** en x86 sin `MFENCE` ?
4. Relacione el ejercicio con el problema 12.13: ¿por qué un modelo relajado puede rendir más y por qué es más difícil de programar?

### 5.3 Coherencia de caché

Teoría · §12.6.3

El **protocolo de coherencia de caché** define cómo se comparten y replican los datos entre procesadores. El modelo de consistencia dice **cuándo** un programa verá las operaciones de otros procesadores; el protocolo de coherencia es el **conjunto concreto de acciones** que mantiene consistente la visión de memoria de cada procesador. Los protocolos trabajan con **líneas de caché completas** : cuando hace falta, transfieren la línea entera y no una sola palabra.

Hay dos familias:

- **Basados en invalidación:** varios procesadores pueden tener copias de *solo lectura* de una línea mientras nadie tenga una copia escribible. Solo un procesador puede tener una copia escribible, y entonces nadie más puede tener copia. Para escribir una línea de la que otros tienen copia, esas copias se **invalidan** : los demás deben renunciar a ellas.
- **Basados en actualización:** varios procesadores pueden tener copias escribibles. Cuando uno escribe, el nuevo valor se **transmite** a todos los que comparten la línea.

|                    | Invalidación                                                                                                           | Actualización                                                                                                 |
|--------------------|------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Comunica cuando... | un procesador sin copia necesita la línea, o uno con copia de solo lectura quiere escribirla                           | **cada vez** que se escribe una línea compartida                                                              |
| Mejor para...      | aplicaciones con mucha **localidad** : un procesador hace muchas operaciones sobre la línea antes de que otro la toque | un procesador **actualiza repetidamente** un dato que **muchos** otros leen (productor → muchos consumidores) |

### 5.4 Protocolo MESI

Teoría · §12.6.4

MESI es un protocolo de **invalidación** muy usado. Cada línea de cada caché está en uno de cuatro estados:

| Estado       | Significado                                        | ¿Leer?                                                                 | ¿Escribir?                                                             | ¿Memoria al día?                                             |
|--------------|----------------------------------------------------|------------------------------------------------------------------------|------------------------------------------------------------------------|--------------------------------------------------------------|
| M Modificado | Única copia, y **fue escrita** desde que se obtuvo | sí                                                                     | sí, libremente                                                         | no: al invalidarla hay que escribirla de vuelta (write-back) |
| E Exclusivo  | Única copia, **no escrita** desde que se obtuvo    | sí                                                                     | sí, libremente (pasa a M sin mensajes)                                 | sí: puede descartarse sin más                                |
| S Compartido | Este procesador y al menos otro tienen copia       | sí                                                                     | solo tras invalidar las otras copias                                   | sí                                                           |
| I Inválido   | No hay copia                                       | cualquier acceso envía una petición a la memoria que contiene la línea | cualquier acceso envía una petición a la memoria que contiene la línea | -                                                            |

MESI separa **E** de **M** para saber dónde está el valor más reciente. Si la línea está en E, la memoria está al día y el procesador puede descartarla al invalidarla. Si está en M, el procesador tiene el único valor actualizado y debe escribirlo de vuelta a memoria al invalidarla.

#### Simulador de coherencia: MESI, variante sin E y protocolo de actualización

Protocolo MESI (invalidación) MESI sin estado E (problema 12.10) Actualización I/E/S (12.11 y 12.12)

Reiniciar

Cargar secuencia del problema 12.9

### EJERCICIO 7 El costo de la coherencia: falso compartimiento

Dos hilos incrementan, N = 5·10 7 veces cada uno, **su propio** contador. Lógicamente no comparten nada, pero la coherencia trabaja por **líneas** , no por variables:

|   Disposición | Ubicación de los contadores             | Qué hace MESI                                                                                                                                            |
|---------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
|             0 | Misma línea de 64 B, a 8 B de distancia | **Falso compartimiento** : cada escritura necesita la línea en M, así que invalida la copia del otro núcleo. La línea rebota M → I → M entre las cachés. |
|             1 | Líneas distintas (128 B de separación)  | Cada línea se queda en M en su núcleo: cero tráfico de coherencia.                                                                                       |
|             2 | El mismo contador                       | Compartimiento verdadero: rebote de la línea y, si no es atómico, pérdida de actualizaciones.                                                            |
|             3 | Un solo hilo hace 2N incrementos        | Referencia uniprocesador.                                                                                                                                |

El segundo argumento elige `ADD [mem],1` (no atómico) o `LOCK ADD [mem],1` (atómico). La versión atómica obliga a tener la línea en estado M en el momento exacto de cada incremento y a vaciar el store buffer, así que expone el costo de coherencia sin que el hardware pueda esconderlo.

Código completo: `ex07_coherencia.asm`

ex07\_coherencia.asm Copiar Descargar

```
; =====================================================================
; ex07_coherencia.asm - El costo del protocolo de coherencia (MESI)
;
;   Dos hilos incrementan N veces cada uno un contador en memoria.
;   <disposición>:
;     0 : contadores DISTINTOS en la MISMA línea de caché (8 B de
;         separación)  -> "falso compartimiento" (false sharing):
;         cada escritura invalida la copia del otro núcleo y la
;         línea rebota M -> I -> M entre las cachés.
;     1 : contadores en líneas DISTINTAS (128 B de separación)
;         -> cada línea queda en estado M en su núcleo; sin tráfico.
;     2 : el MISMO contador (compartimiento verdadero).
;     3 : un solo hilo hace 2N incrementos (referencia uniprocesador).
;   <atómico>:
;     0 : ADD [mem],1        (load+add+store, NO atómico entre núcleos)
;     1 : LOCK ADD [mem],1   (read-modify-write atómico: exige la línea
;                             en estado M y vacía el store buffer)
;
;   Uso: ./ex07_coherencia <disposición> <atómico>
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex07_coherencia.asm
;     gcc -no-pie ex07_coherencia.o -o ex07_coherencia -lpthread
; =====================================================================
default rel
extern printf, atoi, pthread_create, pthread_join global main, incrementa, incrementa_lock N equ 50000000
section .data usage db "uso: %s <disp 0=misma linea 1=lineas distintas 2=mismo contador 3=un hilo> <atomico 0|1>" , 10 , 0
f_res db "disp=%ld atomico=%ld  tiempo=%7.1f ms   c[0]=%-10ld c[1]=%-10ld (&c0=%p, &c1=%p)" , 10 , 0
align 8
ms_div dq 1000000.0
section .bss mode resq 1
atom resq 1
alignb 64
area resb 256 ; aquí viven los contadores
pc0 resq 1 ; dirección del contador del hilo 0
pc1 resq 1 ; dirección del contador del hilo 1
th0 resq 1
th1 resq 1
iter resq 1
%include "sync.inc"
section .text ; void *incrementa(uint64_t *c) : N veces  c++  (load + add + store)
incrementa : mov rcx , [iter] .l : add qword [ rdi ], 1 ; escribe -> necesita la línea en estado M dec rcx jnz .l xor eax , eax ret
; void *incrementa_lock(uint64_t *c) : N veces  lock c++
incrementa_lock : mov rcx , [iter] .l : lock add qword [ rdi ], 1 ; RMW atómico dec rcx jnz .l xor eax , eax ret
main : push rbx push r12 push r13 ; alineada cmp edi , 3 jge .ok lea rdi , [usage] mov rsi , [ rsi ] xor eax , eax call printf mov eax , 1 jmp .ret .ok : mov rbx , rsi mov rdi , [ rbx + 8 ] call atoi mov [mode], rax mov rdi , [ rbx + 16 ] call atoi mov [atom], rax mov qword [iter], N lea rax , [area] mov [pc0], rax lea rdx , [ rax + 8 ] ; modo 0: misma línea mov rcx , [mode] cmp rcx , 1 jne .m2 lea rdx , [ rax + 128 ] ; modo 1: otra línea
.m2 : cmp rcx , 2 jne .m3 mov rdx , rax ; modo 2: el mismo contador
.m3 : mov [pc1], rdx lea rbx , [incrementa] ; rbx = rutina a usar cmp qword [atom], 0 je .sel lea rbx , [incrementa_lock] .sel : call now_ns mov r12 , rax cmp qword [mode], 3 jne .dos_hilos mov qword [iter], 2 *N ; modo 3: un hilo, todo el trabajo mov rdi , [pc0] call rbx jmp .medir .dos_hilos : lea rdi , [th0] xor esi , esi mov rdx , rbx mov rcx , [pc0] call pthread_create lea rdi , [th1] xor esi , esi mov rdx , rbx mov rcx , [pc1] call pthread_create mov rdi , [th0] xor esi , esi call pthread_join mov rdi , [th1] xor esi , esi call pthread_join .medir : call now_ns sub rax , r12 cvtsi2sd xmm0 , rax divsd xmm0 , [ms_div] sub rsp , 16 ; 7º argumento (entero) en la pila mov rax , [pc1] mov [ rsp ], rax lea rdi , [f_res] mov rsi , [mode] mov rdx , [atom] mov rax , [pc0] mov rcx , [ rax ] mov rax , [pc1] mov r8 , [ rax ] mov r9 , [pc0] mov eax , 1 call printf add rsp , 16 xor eax , eax
.ret : pop r13 pop r12 pop rbx ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia Copiar

```
$ for d in 3 1 0 2; do ./ex07_coherencia $d 1; done      # LOCK ADD disp=3 atomico=1  tiempo=  694.1 ms   c[0]=100000000  c[1]=0          (&c0=0x404180, &c1=0x404188)
disp=1 atomico=1  tiempo=  367.2 ms   c[0]=50000000   c[1]=50000000   (&c0=0x404180, &c1=0x404200)
disp=0 atomico=1  tiempo= 1659.7 ms   c[0]=50000000   c[1]=50000000   (&c0=0x404180, &c1=0x404188)
disp=2 atomico=1  tiempo= 1728.8 ms   c[0]=100000000  c[1]=100000000  (&c0=0x404180, &c1=0x404180) $ for d in 3 1 0 2; do ./ex07_coherencia $d 0; done      # ADD simple disp=3 atomico=0  tiempo=   40.4 ms   c[0]=100000000  c[1]=0          (&c0=0x404180, &c1=0x404188)
disp=1 atomico=0  tiempo=   26.2 ms   c[0]=50000000   c[1]=50000000   (&c0=0x404180, &c1=0x404200)
disp=0 atomico=0  tiempo=   32.6 ms   c[0]=50000000   c[1]=50000000   (&c0=0x404180, &c1=0x404188)
disp=2 atomico=0  tiempo=   30.3 ms   c[0]=66991386   c[1]=66991386   (&c0=0x404180, &c1=0x404180)
```

Interpretación

- Con `LOCK ADD` , separar los contadores en líneas distintas da speedup ≈ 1.9 respecto del hilo único (694 → 367 ms). Ponerlos en la **misma línea** hace el programa paralelo **2.4 veces más lento que el secuencial** (1660 ms): un speedup menor que 1, causado solo por tráfico de invalidaciones. Ese tráfico es una forma de «comunicación entre procesadores» (§12.3.1) que el programador no escribió.
- Con `ADD` simple, en la máquina de referencia el efecto casi no se nota: el núcleo acumula escrituras en el store buffer y técnicas como el renombrado de memoria ( *memory renaming* ) ocultan parte del rebote. En otros procesadores la diferencia entre las disposiciones 0 y 1 sí aparece. Verifíquelo en el suyo.
- La disposición 2 con `ADD` simple pierde un tercio de las actualizaciones (66 991 386 en vez de 10 8 ): la coherencia garantiza que todos vean el mismo valor final de la línea, pero **no** que una lectura-modificación-escritura sea atómica. Para eso se necesita sincronización (§5.6).

Preguntas

1. Dibuje la secuencia de estados MESI de la línea de los contadores en los núcleos 0 y 1 durante tres incrementos alternados en la disposición 0. Use el simulador para comprobarlo.
2. ¿Por qué el Ejercicio 2 guarda las estadísticas de cada hilo en ranuras de 64 bytes?
3. Si este sistema usara un protocolo de **actualización** , ¿cuántos mensajes generaría cada incremento en la disposición 0? ¿Sería mejor o peor que la invalidación? (Vea el problema 12.12.)

### 5.5 Sistemas de memoria compartida basados en bus

Teoría · §12.6.5

Un diseño común usa un **bus** como red que conecta los procesadores entre sí y con la memoria centralizada. Se usa porque permite un número variable de procesadores sin cambiar el hardware y porque facilita la coherencia. Su desventaja principal es que el **ancho de banda del bus no crece** con el número de procesadores, lo que lo hace inadecuado para más de unos pocos.

La coherencia es fácil porque cada procesador puede **observar el bus** y ver todas las peticiones que los demás hacen a memoria. Esto se llama **snooping** («fisgoneo»): todas las cachés espían lo que hacen las demás. Si un procesador pide una dirección que está en la caché de otro, este ve la petición, responde con el dato y ajusta el estado de su copia, sin involucrar a la memoria principal. Por eso una referencia puede completarse **más rápido** si otro procesador tiene la línea que si hay que leerla de memoria.

En procesadores actuales

Los multinúcleo modernos ya no usan un bus compartido sino anillos o mallas en el chip, con **filtros de snoop** o directorios que evitan difundir cada petición a todos los núcleos. Lógicamente siguen el mismo principio. Intel usa una variante llamada **MESIF** (añade el estado *Forward* : qué copia S responde) y AMD usa **MOESI** (añade *Owned* : una línea modificada que se comparte sin escribirla a memoria). Las transferencias caché a caché son justamente lo que encarece el falso compartimiento del Ejercicio 7.

### 5.6 Sincronización

Teoría · §12.6.6

En memoria compartida hay **poco orden entre las operaciones** de distintos procesadores. En paso de mensajes, quien ejecuta RECEIVE sabe que el emisor ya ejecutó su SEND, porque el RECEIVE no termina antes. En memoria compartida las referencias pueden ocurrir en cualquier momento, así que el programa debe incluir **operaciones explícitas de sincronización** cuando necesita un orden. Las dos más comunes son:

- **Barreras:** ningún procesador puede salir de la barrera hasta que todos hayan llegado a ella. Sirven para programas por fases. Por ejemplo, una simulación del clima no deja que nadie empiece la hora siguiente hasta que todos terminaron la actual.
- **Candados (locks):** garantizan que un solo procesador a la vez accede a una variable o ejecuta un procedimiento. Con *lock* , el procesador se detiene hasta obtener el candado; al terminar ejecuta *unlock* para que otro pueda entrar.

Hay muchas implementaciones de barreras y candados, y cada una conviene más a ciertas redes, arquitecturas y números de procesadores. **Cómo** se implementa la sincronización y **dónde** se coloca influyen mucho en el rendimiento. Es uno de los mayores retos de aprender a programar multiprocesadores.

En x86 los ladrillos de la sincronización son las instrucciones **atómicas de lectura-modificación-escritura** . Con el prefijo `LOCK` (o `XCHG` con memoria, que lo lleva implícito), el núcleo obtiene la línea en estado M y la retiene mientras dura la operación, así que ningún otro núcleo puede intervenir en medio. Además actúan como barrera completa de memoria.

Candado test-and-test-and-set (sync.inc) Copiar

```
spin_lock : .try : mov eax , 1 xchg rax , [ rdi ] ; test-and-set atómico (LOCK implícito) test rax , rax jz .got ; estaba en 0: el candado es nuestro
.wait : pause cmp qword [ rdi ], 0 ; espera LEYENDO: la línea queda en S en je .try ; todas las cachés y no genera tráfico ...
spin_unlock : mov qword [ rdi ], 0 ; en TSO un store simple basta para liberar
```

La espera se hace con lecturas ( *test-and-* ***test*** *-and-set* ) por una razón de coherencia: si cada intento usara `XCHG` , cada uno exigiría la línea en M e invalidaría la copia de los demás, que es el mismo rebote del Ejercicio 7. Leyendo, la línea queda en S en todos los que esperan y solo se genera tráfico cuando el dueño la libera.

### EJERCICIO 8 Condiciones de carrera y candados

*T* hilos incrementan un contador compartido 10 6 veces cada uno, de tres formas: sin sincronización ( `mov/inc/mov` ), con `LOCK INC` , o con el *spin lock* protegiendo una sección crítica no atómica.

Código completo: `ex08_candados.asm`

ex08\_candados.asm Copiar Descargar

```
; =====================================================================
; ex08_candados.asm - Sincronización con CANDADOS (locks)
;
;   T hilos incrementan un contador compartido N veces cada uno.
;     modo 0 : sin sincronización  (mov rax,[c] / inc / mov [c],rax)
;              -> condición de carrera: se pierden actualizaciones
;     modo 1 : instrucción atómica  LOCK INC [c]
;     modo 2 : candado de espera activa (spin lock) con XCHG que protege
;              una sección crítica NO atómica
;
;   Uso: ./ex08_candados <hilos> <modo>
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex08_candados.asm
;     gcc -no-pie ex08_candados.o -o ex08_candados -lpthread
; =====================================================================
default rel
extern printf, atoi, pthread_create, pthread_join global main, worker, seccion_critica N equ 1000000
MAXT equ 64
section .data usage db "uso: %s <hilos> <modo 0=sin sincronizacion 1=lock inc 2=spinlock>" , 10 , 0
f_res db "hilos=%ld modo=%ld  esperado=%ld  obtenido=%ld  perdidos=%ld  tiempo=%.1f ms" , 10 , 0
align 8
ms_div dq 1000000.0
section .bss nthreads resq 1
mode resq 1
alignb 64
contador resq 8 ; variable compartida (su propia línea)
alignb 64
candado resq 8 ; 0 = libre, 1 = tomado (su propia línea)
tids resq MAXT %include "sync.inc"
section .text worker : push rbx mov rbx , N mov rax , [mode] cmp rax , 1 je w_atomico cmp rax , 2 je w_spin w_carrera : ; ---- modo 0 ---- mov rax , [contador] ; 1) leer inc rax ; 2) modificar mov [contador], rax ; 3) escribir  (otro hilo pudo escribir entre 1 y 3) dec rbx jnz w_carrera jmp w_fin w_atomico : ; ---- modo 1 ---- lock inc qword [contador] ; RMW indivisible dec rbx jnz w_atomico jmp w_fin w_spin : ; ---- modo 2 ---- lea rdi , [candado] call spin_lock ; LOCK
seccion_critica : ; (etiqueta global para GDB) mov rax , [contador] inc rax mov [contador], rax lea rdi , [candado] call spin_unlock ; UNLOCK dec rbx jnz w_spin w_fin : pop rbx xor eax , eax ret
main : push rbx push r12 push r13 mov rbx , rsi cmp edi , 3 jge .ok lea rdi , [usage] mov rsi , [ rbx ] xor eax , eax call printf mov eax , 1 jmp .ret .ok : mov rdi , [ rbx + 8 ] call atoi cmp eax , 1 jge .a mov eax , 1
.a : cmp eax , MAXT jle .b mov eax , MAXT .b : mov [nthreads], rax mov rdi , [ rbx + 16 ] call atoi mov [mode], rax call now_ns mov r13 , rax xor r12 , r12
.cr : cmp r12 , [nthreads] jae .j0 lea rdi , [tids] lea rdi , [ rdi + r12 * 8 ] xor esi , esi lea rdx , [worker] mov rcx , r12 call pthread_create inc r12 jmp .cr .j0 : xor r12 , r12
.j : cmp r12 , [nthreads] jae .fin lea rax , [tids] mov rdi , [ rax + r12 * 8 ] xor esi , esi call pthread_join inc r12 jmp .j .fin : call now_ns sub rax , r13 cvtsi2sd xmm0 , rax divsd xmm0 , [ms_div] mov rdx , [nthreads] imul rdx , rdx , N ; esperado mov rcx , [contador] ; obtenido mov r8 , rdx sub r8 , rcx ; perdidos lea rdi , [f_res] mov rsi , [nthreads] mov r9 , rcx mov rcx , rdx mov rdx , [mode] mov eax , 1 ; printf(fmt, hilos, modo, esperado, obtenido, perdidos, ms) xchg r8 , r9 ; r8 = obtenido, r9 = perdidos call printf xor eax , eax
.ret : pop r13 pop r12 pop rbx ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia Copiar

```
$ for m in 0 1 2; do ./ex08_candados 1 $m; ./ex08_candados 2 $m; ./ex08_candados 4 $m; done hilos=1 modo=0  esperado=1000000  obtenido=1000000  perdidos=0  tiempo=2.6 ms
hilos=2 modo=0  esperado=2000000  obtenido=1032021  perdidos=967979  tiempo=3.1 ms
hilos=4 modo=0  esperado=4000000  obtenido=2808256  perdidos=1191744  tiempo=7.4 ms
hilos=1 modo=1  esperado=1000000  obtenido=1000000  perdidos=0  tiempo=7.8 ms
hilos=2 modo=1  esperado=2000000  obtenido=2000000  perdidos=0  tiempo=31.2 ms
hilos=4 modo=1  esperado=4000000  obtenido=4000000  perdidos=0  tiempo=62.7 ms
hilos=1 modo=2  esperado=1000000  obtenido=1000000  perdidos=0  tiempo=11.0 ms
hilos=2 modo=2  esperado=2000000  obtenido=2000000  perdidos=0  tiempo=78.8 ms
hilos=4 modo=2  esperado=4000000  obtenido=4000000  perdidos=0  tiempo=176.8 ms
```

GDB · watchpoint de hardware sobre la variable compartida

Un **watchpoint** de hardware se dispara cuando *cualquier* hilo escribe la dirección. Es la memoria compartida vista desde el depurador:

Copiar

```
$ gdb -q ./ex08_candados
(gdb) watch *(long *)&contador Hardware watchpoint 1: *(long *)&contador (gdb) run 2 0 Thread 2 "ex08_candados" hit Hardware watchpoint 1: *(long *)&contador
Old value = 0
New value = 2
w_carrera () at ex08_candados.asm:54 (gdb) continue Thread 3 "ex08_candados" hit Hardware watchpoint 1: *(long *)&contador
Old value = 2
New value = 3 (gdb) continue Thread 3 "ex08_candados" hit Hardware watchpoint 1: *(long *)&contador
Old value = 3
New value = 5 (gdb) info threads
(gdb) delete
(gdb) continue hilos=2 modo=0  esperado=2000000  obtenido=2000000  perdidos=0  tiempo=20.7 ms
```

Observe dos cosas. (1) Los dos hilos escriben la misma dirección y GDB indica cuál lo hizo. (2) Bajo el depurador el resultado final salió **correcto** : detener los hilos cambia los intercalados y el error desaparece. Es el típico *heisenbug* de los programas concurrentes, y la razón por la que una prueba que pasa no demuestra la ausencia de carreras.

Inspeccionar el candado dentro de la sección crítica Copiar

```
(gdb) set disassembly-flavor intel
(gdb) break seccion_critica
(gdb) run 2 2 Thread 2 "ex08_candados" hit Breakpoint 1, seccion_critica () at ex08_candados.asm:68
68	        mov     rax, [contador] (gdb) x/gd &candado 0x4041c0 <candado>:	1                 # tomado por el hilo 2 (gdb) set scheduler-locking step       # durante stepi solo avanza el hilo actual
(gdb) stepi 6                          # mov, inc, mov, lea, call, mov [rdi],0
(gdb) x/i $pc => 0x4011c5 <spin_unlock+7>:	ret (gdb) x/gd &candado 0x4041c0 <candado>:	0                 # liberado (gdb) x/gd &contador 0x404180 <contador>:	1
```

Sin `set scheduler-locking step` , mientras usted avanza con `stepi` los otros hilos siguen corriendo. Puede ocurrir que, justo después del `unlock` , el hilo 3 tome el candado y GDB vuelva a mostrar `candado = 1` . Pruébelo: es otra forma de ver que el orden entre hilos no está determinado.

Preguntas

1. Explique con una línea de tiempo de dos hilos cómo se pierde una actualización en el modo 0.
2. ¿Por qué `LOCK INC` con un solo hilo es unas 3 veces más lento que `INC` ? ¿Y por qué con 2 hilos es aún más lento? Use MESI en la explicación.
3. El modo 2 es el más lento. ¿Qué ventaja tiene un candado frente a una instrucción atómica cuando la sección crítica tiene muchas instrucciones?
4. Modifique `spin_lock` para que espere usando solo `XCHG` (sin la lectura previa) y mida con 2 y 4 hilos. Explique la diferencia con el protocolo de coherencia.

### EJERCICIO 9 Barreras en una simulación por fases

Este programa modela la simulación por pasos de tiempo del texto. En cada fase *p* , el hilo *i* «simula» (con una duración que varía según el hilo y la fase), publica `estado[i] = p+1` y lee el estado de **todos** los hilos para preparar la siguiente fase. Si algún vecino aún no publicó, o ya publicó la fase siguiente, la lectura es inconsistente.

Barrera centralizada con generación (sync.inc) Copiar

```
barrier_wait : mov r8 , [ rdi + 8 ] ; generación actual (leerla ANTES de llegar) mov eax , 1 lock xadd [ rdi ], rax ; llegada atómica inc rax cmp rax , [ rdi + 16 ] ; ¿soy el último? jne .spin_init mov qword [ rdi ], 0 ; reiniciar contador inc r8 mov [ rdi + 8 ], r8 ; liberar a todos: nueva generación ret
.spin : pause cmp [ rdi + 8 ], r8 ; esperar a que cambie la generación ...
```

Código completo: `ex09_barreras.asm`

ex09\_barreras.asm Copiar Descargar

```
; =====================================================================
; ex09_barreras.asm - Sincronización con BARRERAS
;
;   Modelo de una simulación por pasos de tiempo (como la del clima del
;   texto): en cada fase p, el hilo i "simula" (trabajo de duración
;   variable), publica su resultado estado[i] = p y luego lee los
;   resultados de TODOS los hilos para la fase siguiente.
;   Si algún vecino todavía no publicó la fase p (o ya publicó p+1),
;   el hilo usa un dato equivocado -> se cuenta un error.
;
;     modo 0 : sin barreras
;     modo 1 : barrera después de publicar y barrera después de leer
;
;   Uso: ./ex09_barreras <hilos> <fases> <modo>
;   Compilar:
;     nasm -f elf64 -g -F dwarf ex09_barreras.asm
;     gcc -no-pie ex09_barreras.o -o ex09_barreras -lpthread
; =====================================================================
default rel
extern printf, atoi, pthread_create, pthread_join global main, worker MAXT equ 64
section .data usage db "uso: %s <hilos> <fases> <modo 0=sin barrera 1=con barrera>" , 10 , 0
f_res db "hilos=%ld fases=%ld modo=%ld  lecturas inconsistentes=%ld de %ld  tiempo=%.1f ms" , 10 , 0
align 8
ms_div dq 1000000.0
align 64
barrera dq 0 , 0 , 0 ; contador, generación, n (se fija en main) times 5 dq 0
section .bss nthreads resq 1
fases resq 1
mode resq 1
alignb 64
estado resq 8 *MAXT ; estado[i] en la línea i (64 B c/u)
alignb 64
errores resq 8 *MAXT tids resq MAXT %include "sync.inc"
section .text ; trabajo "de simulación" de longitud variable según el hilo y la fase
simula : ; rdi = id, rsi = fase lea rcx , [ rdi + rsi ] and rcx , 7 inc rcx imul rcx , rcx , 2000
.l : dec rcx jnz .l ret
worker : ; rdi = id push rbx push r12 push r13 push r14 push r15 mov r12 , rdi ; id xor r13 , r13 ; fase p xor r14 , r14 ; errores
.fase : cmp r13 , [fases] jae .fin mov rdi , r12 mov rsi , r13 call simula mov rax , r12 ; estado[id] = p + 1 (publicar) shl rax , 6 lea rdx , [estado] lea rcx , [ r13 + 1 ] mov [ rdx + rax ], rcx cmp qword [mode], 0 je .leer lea rdi , [barrera] call barrier_wait ; BARRERA 1: todos publicaron
.leer : xor r15 , r15 ; j lea rcx , [ r13 + 1 ] ; valor esperado
.chk : cmp r15 , [nthreads] jae .chk_fin mov rax , r15 shl rax , 6 lea rdx , [estado] cmp [ rdx + rax ], rcx je .okv inc r14 ; lectura inconsistente
.okv : inc r15 jmp .chk .chk_fin : cmp qword [mode], 0 je .sig lea rdi , [barrera] call barrier_wait ; BARRERA 2: todos leyeron
.sig : inc r13 jmp .fase .fin : mov rax , r12 shl rax , 6 lea rdx , [errores] mov [ rdx + rax ], r14 pop r15 pop r14 pop r13 pop r12 pop rbx xor eax , eax ret
main : push rbx push r12 push r13 mov rbx , rsi cmp edi , 4 jge .ok lea rdi , [usage] mov rsi , [ rbx ] xor eax , eax call printf mov eax , 1 jmp .ret .ok : mov rdi , [ rbx + 8 ] call atoi cmp eax , 1 jge .a mov eax , 1
.a : cmp eax , MAXT jle .b mov eax , MAXT .b : mov [nthreads], rax mov [barrera+ 16 ], rax mov rdi , [ rbx + 16 ] call atoi mov [fases], rax mov rdi , [ rbx + 24 ] call atoi mov [mode], rax call now_ns mov r13 , rax xor r12 , r12
.cr : cmp r12 , [nthreads] jae .j0 lea rdi , [tids] lea rdi , [ rdi + r12 * 8 ] xor esi , esi lea rdx , [worker] mov rcx , r12 call pthread_create inc r12 jmp .cr .j0 : xor r12 , r12
.j : cmp r12 , [nthreads] jae .fin lea rax , [tids] mov rdi , [ rax + r12 * 8 ] xor esi , esi call pthread_join inc r12 jmp .j .fin : call now_ns sub rax , r13 cvtsi2sd xmm0 , rax divsd xmm0 , [ms_div] xor r8 , r8 ; total de errores xor r12 , r12
.s : cmp r12 , [nthreads] jae .p mov rax , r12 shl rax , 6 lea rdx , [errores] add r8 , [ rdx + rax ] inc r12 jmp .s .p : mov r9 , [nthreads] ; lecturas totales = T*T*fases imul r9 , r9 imul r9 , [fases] lea rdi , [f_res] mov rsi , [nthreads] mov rdx , [fases] mov rcx , [mode] mov eax , 1 call printf xor eax , eax
.ret : pop r13 pop r12 pop rbx ret
section .note.GNU-stack noalloc noexec nowrite progbits
```

Salida de referencia Copiar

```
$ ./ex09_barreras 2 10000 0 hilos=2 fases=10000 modo=0  lecturas inconsistentes=19999 de 40000  tiempo=44.0 ms $ ./ex09_barreras 2 10000 1 hilos=2 fases=10000 modo=1  lecturas inconsistentes=0 de 40000  tiempo=44.8 ms $ ./ex09_barreras 4 2000 1               # 4 hilos en 2 núcleos hilos=4 fases=2000 modo=1  lecturas inconsistentes=0 de 32000  tiempo=371.1 ms
```

Preguntas

1. ¿Por qué hacen falta **dos** barreras por fase? Quite la segunda y explique los errores que aparecen.
2. Con 4 hilos en 2 núcleos, el tiempo con barrera se dispara. ¿Por qué una barrera de espera activa es mala idea cuando hay más hilos que procesadores? ¿Qué hace la rutina para mitigarlo?
3. Mida el tiempo con y sin barrera para T = número de núcleos. ¿Cuánto cuesta la sincronización? Relaciónelo con el problema 12.3.
4. ¿Por qué la barrera lee la generación *antes* del `LOCK XADD` y no después?

## 6 Paso de mensajes frente a memoria compartida

Teoría · §12.7

Ambos paradigmas seguirán dominando, porque cada uno tiene ventajas que impiden que el otro se imponga.

|                            | Memoria compartida                                                                                                                                                                                                                     | Paso de mensajes                                                                                                                                    |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Principal ventaja          | El sistema se encarga de la comunicación: se puede escribir un programa paralelo sin pensar en cuándo deben viajar los datos.                                                                                                          | El programador controla la comunicación y puede lograr mayor eficiencia.                                                                            |
| Pero...                    | Para rendir bien hay que pensar cómo usan los datos los procesadores para minimizar peticiones, invalidaciones y actualizaciones. Con memoria distribuida, además, hay que decidir qué memoria guarda la copia principal de cada dato. | Hay que especificar **toda** la comunicación de forma explícita.                                                                                    |
| Control de la comunicación | Limitado: el hardware decide **cuánto** se transfiere (una línea) y **cuándo** (al pedirlo). Es difícil enviar un bloque grande de una vez o adelantar un dato a quien lo necesitará después.                                          | Total: se envía el dato **cuando está disponible** y no cuando se necesita, y en el tamaño que conviene a la aplicación y no en el tamaño de línea. |
| Sincronización             | Requiere operaciones explícitas (candados, barreras).                                                                                                                                                                                  | SEND y RECEIVE ya sincronizan buena parte del programa.                                                                                             |
| Aplicaciones ideales       | **Irregulares** : es difícil prever qué comunicación hará falta al escribir el programa.                                                                                                                                               | **Científicas regulares** : la estructura deja claro qué datos se deben comunicar.                                                                  |

Sistemas híbridos y paralelización incremental

Como cada modelo conviene a aplicaciones distintas, muchos multiprocesadores admiten **ambos** . Eso permite la **paralelización incremental** : primero se escribe el programa con memoria compartida, que es más rápido de implementar, y una vez correcto se reescriben con paso de mensajes solo las comunicaciones críticas. Así se cambia esfuerzo de implementación por rendimiento de forma muy gradual. Hoy es lo habitual en supercómputo: MPI entre nodos y memoria compartida (hilos u OpenMP) dentro de cada nodo.

Actividad de síntesis

1. Con sus mediciones, compare el costo de comunicar un valor por **mensaje** (Ejercicio 4, parte B) con el de comunicarlo por **memoria compartida** (Ejercicio 7, disposición 2: tiempo ÷ número de transferencias de línea). ¿Cuántas veces más caro es el mensaje en su máquina? ¿Qué parte de ese costo se debe al hardware y qué parte al sistema operativo?
2. Reescriba el Ejercicio 2 (modo dinámico) con paso de mensajes: un proceso «maestro» envía números de tarea por un pipe y los «trabajadores» responden con su checksum. ¿Qué modelo le resultó más fácil de programar? ¿Cuál rinde mejor?

## 7 Resumen

§12.8

- Los multiprocesadores combinan varios procesadores para superar el límite que la tecnología de fabricación impone a uno solo, a un costo de hardware bastante mayor.
- Su rendimiento se mide con el **speedup** respecto de un uniprocesador. El ideal es *n* , pero la **comunicación** , la **sincronización** y el **desbalance de carga** lo reducen (Ejercicios 2, 7, 8 y 9). Algunos programas logran speedup **superlineal** porque son más eficientes en paralelo, por ejemplo por la caché adicional (Ejercicio 3).
- La memoria puede ser **centralizada** (simple, pero sin escalar en ancho de banda) o **distribuida** (escalable y de baja latencia local, pero con datos ajenos inaccesibles directamente y el problema de coherencia).
- **Paso de mensajes** : SEND y RECEIVE explícitos, espacios de direcciones separados (Ejercicio 4). **Memoria compartida** : un solo espacio de direcciones y comunicación implícita (Ejercicio 5). Los mensajes suelen ser más eficientes; la memoria compartida suele requerir menos esfuerzo de programación.
- La memoria compartida necesita un **modelo de consistencia** (fuerte o relajado; x86 usa TSO, Ejercicio 6), un **protocolo de coherencia** (invalidación como MESI, o actualización) y **sincronización** explícita con candados y barreras.
- La investigación sigue buscando reducir los costos de comunicación y sincronización y facilitar la programación para obtener buenos speedups.

## 8 Problemas

Resuelva cada problema antes de abrir la solución. Varios pueden comprobarse con las calculadoras y el simulador de esta guía.

#### 8.1 Costos de comunicación y sincronización

Explique por qué la comunicación y la sincronización hacen que muchos programas obtengan speedups menores que lineales.

Solución

Comunicar y sincronizar es trabajo **adicional** que la versión paralela hace y la secuencial no. El trabajo total del programa paralelo es el trabajo secuencial más esos tiempos. Al repartirlo entre *n* procesadores, a cada uno le toca más de 1/ *n* del programa original, así que el speedup es menor que *n* .

#### 8.2 Balance de carga

Explique por qué un mal balance de carga produce speedup sublineal.

Solución

El programa no termina hasta que **todos** los procesadores acaban su parte. Si la carga está mal repartida, algunos procesadores tienen más trabajo que el que les corresponde y tardan más que con un reparto equitativo. El tiempo total lo fija el más cargado, así que es mayor que con una división pareja (compare los modos 0 y 1 del Ejercicio 2).

#### 8.3 Costo de sincronización

Un programa ejecuta repetidamente un lazo de 120 iteraciones de 10 000 ciclos cada una. En los multiprocesadores se necesitan 50 000 ciclos para sincronizar a los procesadores cuando terminan todas las iteraciones. Calcule el tiempo de cada ejecución del lazo (a) en un uniprocesador, (b) con 2 procesadores y (c) con 4 procesadores, junto con el speedup de (b) y (c).

Solución

(a) 120 × 10 000 = 1 200 000 ciclos. (b) 60 iteraciones por procesador = 600 000 ciclos, más 50 000 de sincronización = 650 000; S = 1.85. (c) 30 iteraciones = 300 000 + 50 000 = 350 000; S = 3.43. Puede comprobarlo con la calculadora de la sección 2.1.

#### 8.4 Tiempo de comunicación

Mismo programa, sin costo de sincronización, pero cada iteración tiene un costo fijo de comunicación de 500 ciclos por procesador del sistema (1000 ciclos por iteración con 2 procesadores y 500 más por cada procesador adicional). ¿Cuál es el speedup con 2, 4 y 8 procesadores?

Solución

2 procesadores: 60 × (10 000 + 1000) = 660 000 → S = 1.82. 4: 30 × (10 000 + 2000) = 360 000 → S = 3.33. 8: 15 × (10 000 + 4000) = 210 000 → S = 5.71. Fíjese en cómo la eficiencia (S/n) cae de 91 % a 71 % al crecer el costo de comunicación.

#### 8.5 Balance de carga con tareas indivisibles

Un programa tiene cinco tareas de 2000, 4000, 6000, 8000 y 10 000 ciclos que no pueden dividirse entre procesadores. No hay costos de comunicación ni de sincronización. Repartiendo las tareas de la forma más rápida posible, ¿cuál es el speedup con 2, 4 y 8 procesadores?

Solución

T(1) = 30 000. (a) 2 procesadores: lo más parejo es 16 000 / 14 000 (por ejemplo {10 000, 6000} y {8000, 4000, 2000}), así que T = 16 000 y S = 1.875. (b) 4 procesadores: {10 000}, {8000}, {6000}, {4000 + 2000}, así que T = 10 000 y S = 3. (c) 8 procesadores: una tarea por procesador, tres quedan ociosos, y el tiempo lo fija la tarea más larga: T = 10 000, S = 3. Más procesadores no ayudan cuando la granularidad de las tareas lo impide.

#### 8.6 Speedup superlineal

Un programa usa 280 KB de datos. En un multiprocesador muestra speedup sublineal con 2 y 4 procesadores, pero superlineal con 8. Si cada procesador tiene 64 KB de caché, ¿cuál es la explicación más probable?

Solución

El aumento de caché total. Con 1, 2 o 4 procesadores la caché total (64, 128 o 256 KB) es menor que los 280 KB de datos. Con 8 procesadores hay 512 KB de caché, suficiente para todo el conjunto de datos, así que la latencia promedio baja y el speedup supera a 8. Es exactamente lo que se midió en el Ejercicio 3.

#### 8.7 Paso de mensajes (I)

Un programa de paso de mensajes corre en 2 procesadores. Un mensaje tarda 1000 ciclos desde que se envía hasta que puede recibirse en el destino, y un RECEIVE tarda 500 ciclos si el mensaje ya está disponible. (a) ¿Cuál es el retardo mínimo entre el envío y el momento en que el programa destino puede usar el contenido? (b) En el ciclo 100, P0 envía un mensaje a P1; en el ciclo 200, P1 ejecuta RECEIVE. ¿Cuándo termina el RECEIVE? (c) ¿Y si P1 ejecuta el RECEIVE en el ciclo 2000?

Solución

(a) 1000 + 500 = 1500 ciclos. (b) El RECEIVE se bloquea hasta que el mensaje llega a P1 en el ciclo 100 + 1000 = 1100 y luego tarda 500: termina en el ciclo **1600** . (c) El mensaje ya llegó (ciclo 1100) cuando se ejecuta el RECEIVE en el ciclo 2000, así que termina en 2000 + 500 = **2500** .

#### 8.8 Paso de mensajes (II)

Con los parámetros del problema anterior, y suponiendo que el emisor queda ocupado los 1000 ciclos que el mensaje tarda en llegar:

| Procesador 0            | Procesador 1            |
|-------------------------|-------------------------|
| Computa 1000 ciclos     | Computa 500 ciclos      |
| Recibe el mensaje 1     | Envía el mensaje 1 a P0 |
| Computa 2000 ciclos     | Computa 500 ciclos      |
| Envía el mensaje 2 a P1 | Recibe el mensaje 2     |
| Computa 5000 ciclos     | Computa 7000 ciclos     |

¿Cuál es el tiempo total de ejecución?

Solución

P1 envía el mensaje 1 en el ciclo 500 y queda ocupado hasta 1500, cuando el mensaje llega. Computa hasta 2000 y ejecuta RECEIVE del mensaje 2. P0 ejecuta RECEIVE en 1000, pero el mensaje llega en 1500, así que termina en 2000. P0 computa hasta 4000, envía el mensaje 2 (ocupado hasta 5000, cuando llega) y computa 5000 ciclos más: termina en **10 000** . P1, bloqueado desde 2000, completa el RECEIVE en 5000 + 500 = 5500 y computa 7000 ciclos: termina en **12 500** . El tiempo total es **12 500 ciclos** .

#### 8.9 Protocolo MESI (I)

Un sistema de 4 procesadores usa MESI. Partiendo de la línea de `a` inválida en todas las cachés, dé el estado de esa línea en cada caché tras cada operación: P0 lee a; P1 lee a; P2 lee a; P3 escribe a; P0 lee a. (Use el botón «Cargar secuencia del problema 12.9» del simulador.)

Solución

| Operación    | P0   | P1   | P2   | P3   |
|--------------|------|------|------|------|
| P0 lee a     | E    | I    | I    | I    |
| P1 lee a     | S    | S    | I    | I    |
| P2 lee a     | S    | S    | S    | I    |
| P3 escribe a | I    | I    | I    | M    |
| P0 lee a     | S    | I    | I    | S    |

En el último paso P3 tiene la línea en M: ve la petición de P0 (snooping), entrega el valor, lo escribe a memoria y ambos quedan en S.

#### 8.10 Protocolo MESI (II)

Si al leer una línea que nadie tiene el protocolo entregara una copia compartida en vez de exclusiva, ¿cómo cambiarían los estados del problema anterior?

Solución

Solo cambia el primer paso: P0 queda en S en lugar de E. Los demás pasos son iguales. Para esta secuencia no hay diferencia, pero en general perder el estado E obliga a enviar una invalidación (BusUpgr) la primera vez que un procesador escribe una línea que solo él leyó.

#### 8.11 Protocolo de actualización (I)

Para la misma secuencia, dé los estados si se usa un protocolo de actualización con tres estados: I (sin copia), E (única copia) y S (varias copias).

Solución

| Operación    | P0   | P1   | P2   | P3   |
|--------------|------|------|------|------|
| P0 lee a     | E    | I    | I    | I    |
| P1 lee a     | S    | S    | I    | I    |
| P2 lee a     | S    | S    | S    | I    |
| P3 escribe a | S    | S    | S    | S    |
| P0 lee a     | S    | S    | S    | S    |

La escritura no invalida: actualiza las copias y todos conservan la línea, así que la lectura final de P0 es un acierto.

#### 8.12 Protocolo de actualización (II)

En la secuencia anterior, ¿cuántos mensajes de actualización se necesitan, contando uno por cada nodo que debe recibir el nuevo valor (red punto a punto, sin difusión)?

Solución

Solo las escrituras generan actualizaciones y hay una sola (P3 escribe a). En ese momento P0, P1 y P2 tienen copia, así que se necesitan **3** mensajes. Un bus con difusión podría hacerlo con uno.

#### 8.13 Modelos de consistencia

(a) ¿Por qué un modelo de consistencia relajado puede rendir más que uno fuerte? (b) ¿Por qué es más difícil programar con un modelo relajado? (Pregunta abierta.)

Solución

(a) La consistencia fuerte exige que todos vean la misma memoria en todo momento: cada cambio debe hacerse visible en todo el sistema, y si una dirección cambia a menudo eso supone muchos mensajes. Un modelo relajado solo exige consistencia en puntos concretos, por ejemplo cuando el programa lo pide. Si un procesador escribe 10 veces una dirección entre dos puntos de sincronización, basta comunicar el valor final y no los 10. En x86 el store buffer permite además que las lecturas no esperen a las escrituras pendientes (Ejercicio 6).

(b) Con un modelo **relajado** el programador debe decidir **dónde** la memoria debe hacerse consistente e insertar esas peticiones (barreras como `MFENCE` , instrucciones `LOCK` , operaciones de sincronización). Entre esos puntos, distintos procesadores pueden ver valores distintos de una misma dirección, lo que produce errores sutiles si no se tiene cuidado, como el resultado (0,0) del Ejercicio 6.

#### 8.14 ¿Memoria compartida o paso de mensajes?

Si todo lo demás es igual, ¿qué tipo de multiprocesador conviene para un programa (a) cuyos valores se calculan mucho antes de usarse, y (b) cuya estructura de control es tan complicada que es difícil predecir qué datos necesitará cada procesador?

Solución

(a) **Paso de mensajes** : cada valor puede enviarse en cuanto se calcula, de modo que llega antes de que se necesite y la latencia queda oculta. En memoria compartida el dato solo viaja cuando alguien lo pide, y quien lo pide debe esperar.

(b) **Memoria compartida** : comunica implícitamente los datos a medida que se referencian, sin que el programador tenga que predecir la comunicación. Con mensajes habría que enviar todo a todos los que podrían necesitarlo (comunicación innecesaria) o implementar peticiones explícitas de datos, lo que equivale a reconstruir en software un sistema de memoria compartida.

## 9 Entregables y evaluación

Entregue un informe en PDF (y los fuentes modificados) con:

1. **Plataforma:** salida del Ejercicio 1 y de `lscpu` .
2. **Speedup:** tabla y gráfica del Ejercicio 2 con la recta ideal; análisis de las tres causas de speedup sublineal.
3. **Caché:** curva de latencia y demostración (o explicación de la ausencia) de speedup superlineal (Ejercicio 3).
4. **Modelos de programación:** salidas y capturas de GDB de los Ejercicios 4 y 5; respuesta a la actividad de síntesis de la sección 6.
5. **Consistencia y coherencia:** histogramas del Ejercicio 6, tiempos del Ejercicio 7 y diagramas MESI pedidos.
6. **Sincronización:** resultados de los Ejercicios 8 y 9, con la modificación de `spin_lock` .
7. Respuesta a **todas** las preguntas de los recuadros morados y a los problemas 8.3, 8.5, 8.8 y 8.9 con el procedimiento completo.

| Criterio                                                     | Peso   |
|--------------------------------------------------------------|--------|
| Corrección de los programas y modificaciones pedidas         | 20 %   |
| Calidad de las mediciones (repeticiones, tablas, gráficas)   | 20 %   |
| Explicación de los resultados con los conceptos del capítulo | 35 %   |
| Problemas resueltos                                          | 15 %   |
| Uso de GDB (sesiones documentadas)                           | 10 %   |

## A Apéndice: GDB con hilos y procesos

| Comando                               | Para qué                                                                              |
|---------------------------------------|---------------------------------------------------------------------------------------|
| `info threads`                        | Lista los hilos; `*` marca el actual                                                  |
| `thread N`                            | Cambia al hilo N (registros y pila de ese hilo)                                       |
| `thread apply all bt`                 | Pila de llamadas de todos los hilos                                                   |
| `break etiqueta thread N`             | Punto de ruptura solo para el hilo N                                                  |
| `set scheduler-locking on`            | Al hacer `step` o `continue` solo avanza el hilo actual (permite forzar intercalados) |
| `watch *(long *)&var`                 | Watchpoint de hardware: se detiene cuando *cualquier* hilo escribe `var`              |
| `x/gd &var` · `x/4gx &var`            | Examina memoria (g = 8 bytes; d decimal, x hexadecimal)                               |
| `info registers rax rdi` · `p/x $rax` | Registros del hilo actual                                                             |
| `stepi` · `nexti` · `display/i $pc`   | Avance instrucción por instrucción mostrando la siguiente                             |
| `disassemble hilo0`                   | Ver el código máquina (útil para ubicar `mfence` o `lock` )                           |
| `set detach-on-fork off`              | Tras `fork` , controlar padre e hijo                                                  |
| `set follow-fork-mode child`          | Seguir al hijo en vez de al padre                                                     |
| `info inferiors` · `inferior N`       | Listar o cambiar de proceso depurado                                                  |

Reto opcional: forzar la carrera con GDB

En el Ejercicio 8 (modo 0), use `break w_carrera thread 2` y `set scheduler-locking on` para ejecutar con `stepi` el `mov rax,[contador]` del hilo 2. Cambie al hilo 3, ejecute su lectura, incremento y escritura completas, vuelva al hilo 2 y termine su escritura. Muestre con `x/gd &contador` que se perdió una actualización.
