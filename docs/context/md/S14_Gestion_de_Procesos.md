<!-- Fuente: docs/context/presentaciones/Semana_14/Gestion_de_Procesos.pdf | Docling, ocr=True -->
# Gestion_de_Procesos

## Página 1

## Gestión de Procesos

## Un Vistazo al Corazón del Sistema Operativo

---

## Página 2

## Conceptos Fundamentales: Proceso e Hilo

## · ¿Qué es un Proceso?

- – Es un conjunto de instrucciones de máquina que se está ejecutando.
- – Se considera una entidad dinámica que realiza acciones.
- – Asociado a un proceso están su código, datos y los recursos que se le han asignado.
- ¿Qué es un Hilo (Thread)?
- – Es un flujo de ejecución dentro del código de un proceso.
- – Posee su propio contador de programa, registros del sistema y pila.
- – Los sistemas operativos pueden ser monohilo o multihilo.
- ¿Por qué el Multiprocesamiento?
- – Permite a los usuarios realizar múltiples tareas concurrentes y utiliza los recursos de manera más eficiente.
- – Mientras un proceso espera por una operación de E/S, la CPU puede ser asignada a otro proceso.

---

## Página 3

## Planificación de Procesos: ¿Quién y Cuándo?

- La planificación determina qué proceso obtiene el control de la CPU. Se divide en tres fases principales:

## Planificación a Largo Plazo (Job Scheduler)

- Determina qué trabajos o procesos pueden competir por los recursos del sistema.
- Su objetivo es mantener un número adecuado de trabajos activos en el sistema.

## Planificación a Medio Plazo (Swapper)

- Intercambia (hace "swapping") procesos entre la memoria principal y el almacenamiento secundario.
- Permite que más procesos compartan un sistema de los que físicamente caben en la memoria.

## Planificación a Corto Plazo (Dispatcher)

- Asigna la CPU a un proceso que está cargado en memoria y listo para ejecutarse.
- Generalmente, asigna la CPU por un período máximo de tiempo fijo.

---

## Página 4

## El Ciclo de Vida de un Proceso: Estados

- Un proceso puede existir en varios estados a lo largo de su vida. Los estados básicos son:
- – Ejecución (Running): El proceso se está ejecutando actualmente en una CPU.
- – Listo (Ready): El proceso está listo para ejecutarse, pero está esperando ser asignado a una CPU.
- – Bloqueado (Blocked): El proceso no puede continuar hasta que ocurra un evento externo, como la finalización de una operación de E/S.
- – Terminado (Terminated): El proceso ha finalizado su ejecución, pero el sistema operativo aún mantiene un registro de él.
- – Otros Estados: Modelos más complejos incluyen estados para procesos que han sido sacados de la memoria, como Bloqueado-Intercambiado (SwappedBlocked) y Listo-Intercambiado (Swapped-Ready).

---

## Página 5

Fig.2-1.Process state transition diagram.

<!-- figura -->

---

## Página 6

## Criterios de Planificación: ¿Qué hace a un algoritmo "bueno"?

- La elección de un algoritmo de planificación depende de los objetivos de rendimiento del sistema. Algunos criterios clave son:
- – Utilización de la CPU: Mantener la CPU ocupada el mayor tiempo posible.
- – Rendimiento (Throughput): El número de procesos que el sistema puede ejecutar en un período de tiempo.
- – Tiempo de Retorno (Turnaround Time): El tiempo total que tarda un proceso en ejecutarse, desde su creación hasta su terminación.
- – Tiempo de Espera (Wait Time): El tiempo que un proceso pasa esperando en la cola de listos.
- – Tiempo de Respuesta (Response Time): En sistemas interactivos, el tiempo que tarda el sistema en empezar a responder a las entradas del usuario.
- – Justicia (Fairness): Asegurar que a todos los procesos se les dé una oportunidad equitativa de ejecutarse y evitar la inanición (starvation).

---

## Página 7

## Algoritmos de Planificación

## · Primero en Llegar, Primero en Servir (FCFS)

- – Los trabajos se planifican en el orden en que llegan. Es un algoritmo no apropiativo.
- – Tiende a favorecer a los procesos ligados a la CPU.
- Trabajo Más Corto Primero (SJF)
- – Selecciona el trabajo con el menor tiempo de procesamiento esperado. Es no apropiativo.
- – Puede causar la inanición de trabajos largos.
- Tiempo Restante Más Corto (SRT)
- – Es la versión apropiativa de SJF.
- – Si llega un nuevo proceso con un tiempo restante menor que el del proceso actual, este último es desalojado.

---

## Página 8

## Algoritmos de Planificación

## · Round Robin (RR)

- – Algoritmo apropiativo usado extensamente en sistemas de tiempo compartido.
- – Asigna a cada proceso un pequeño cuanto de tiempo (time quantum); si el proceso no termina o se bloquea, es desalojado y puesto al final de la cola.

## · Prioridad

- – A cada proceso se le asigna una prioridad, y se selecciona el de mayor prioridad.
- – Puede ser apropiativo o no apropiativo.

## · Colas Multinivel con Retroalimentación (MFQ)

- – Personaliza la planificación basándose en el comportamiento del proceso. Los procesos pueden moverse entre varias colas, cada una con su propio algoritmo o cuanto de tiempo.

---

## Página 9

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 10

## La Identidad del Proceso: El Bloque de Control de Proceso (PCB)

- El sistema operativo almacena toda la información vital sobre un proceso en una estructura de datos llamada PCB (Process Control Block).
- – Contenido del PCB:
- Estado actual del proceso (listo, en ejecución, etc.) e información de planificación como la prioridad.
- Valores de los registros del hardware, como el contador de programa.
- Información de gestión de memoria (punteros a tablas de páginas, etc.).
- Información de contabilidad y control de acceso (ID de usuario, archivos abiertos).
- ID del proceso, ID del proceso padre, e IDs de los procesos hijos.

---

## Página 11

## Gestión Activa: Llamadas al Supervisor

## · Creación de Procesos:

- – El SO debe proveer un mecanismo para crear nuevos procesos.
- – Un enfoque común en sistemas como Unix es usar fork y exec.
- fork: Crea un proceso hijo que es una copia casi idéntica del padre.
- exec: Reemplaza la imagen de memoria del proceso actual con un nuevo programa cargado desde un archivo.

## · Terminación de Procesos:

- – Un proceso puede terminar voluntariamente (exit) o ser terminado por otro proceso (abort) o por el SO.
- – La terminación de un padre puede llevar a una "terminación en cascada" de todos sus hijos.

---

## Página 12

## Conclusión

- La gestión de procesos es una función central de cualquier sistema operativo moderno.
- Los conceptos de proceso e hilo son la base para la ejecución de programas.

La planificación utiliza diversos algoritmos (FCFS, SJF, Round Robin, etc.) para decidir qué proceso se ejecuta, balanceando criterios como la eficiencia y la justicia.

- El ciclo de vida de un proceso se describe a través de sus estados (listo, en ejecución, bloqueado).
- El PCB actúa como el "pasaporte" de un proceso, conteniendo toda la información que el SO necesita para gestionarlo.
