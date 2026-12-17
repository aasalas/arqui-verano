<!-- Fuente: docs/context/presentaciones/Semana_6/Presentacion_Memoria_Virtual_Capitulo_10.pdf | Docling, ocr=True -->
# Presentacion_Memoria_Virtual_Capitulo_10

## Página 1

## Memoria Virtual: Almacenamiento y Protección

Basado en el Capítulo 10 de Schaum's Outline of Computer Architecture

---

## Página 2

## Conceptos Fundamentales de Memoria Virtual

- La memoria virtual fue desarrollada para superar las limitaciones de memoria de los primeros sistemas.
- – Permite a los programas usar más memoria de la que hay disponible físicamente (usando el disco).
- – Proporciona una capa crucial de protección entre programas en un sistema multiprogramado.
- – Términos clave:
- Dirección Virtual vs. Dirección Física.
- Páginas y Marco de Página (Page Frame).

---

## Página 3

## El Proceso de Traducción de Direcciones

- La traducción de direcciones convierte las direcciones virtuales en direcciones físicas.
- – El hardware y el sistema operativo utilizan la tabla de páginas para este mapeo.
- – Pasos del proceso:
- 1. Un programa solicita una dirección virtual.
- 2. El sistema busca en la tabla de páginas para encontrar la dirección física correspondiente.
- 3. Si no se encuentra (Page Fault), el sistema carga la página desde el disco.
- – La dirección virtual se divide en un número de página y un offset.

---

## Página 4

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 5

Virtual Address

Fig. 10-4.Converting virtual addresses to physical addresses.

<!-- figura -->

---

## Página 6

## Demand Paging vs. Swapping

- Dos modelos para manejar el movimiento de datos entre memoria principal y disco.
- – Demand Paging (Paginación bajo Demanda):
- Solo carga una página a la vez, cuando se referencia. Más eficiente para programas grandes que no usan todos sus datos.
- – Swapping (Intercambio):
- Carga todos los datos de un programa en memoria cuando se ejecuta. Puede ser ineficiente si el programa usa solo una pequeña parte de sus datos.a

---

## Página 7

## Tablas de Páginas

- Estructura de datos que almacena los mapeos de direcciones.
- – Tabla de un solo nivel: Un array que mapea directamente cada página virtual a una física.
- – Tablas de varios niveles: Solución para sistemas con grandes espacios de direcciones.
- Divide la tabla de páginas en páginas, almacenando la mayoría en el disco.
- – Tablas de páginas invertidas: Mapean la memoria física en lugar de la virtual. Útil para arquitecturas de 64 bits con grandes espacios de direcciones.

Page

Table

Entries

Fig. 10-5. Single-level page table.

<!-- figura -->

---

## Página 8

Fig. 10-6. Address translation using a page table.

<!-- figura -->

---

## Página 9

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 10

## Translation Lookaside Buffers (TLB)

- Una caché para la tabla de páginas.
- – Reduce la latencia de la traducción de direcciones, evitando múltiples accesos a la memoria principal.
- – TLB Miss: Cuando la traducción no está en el TLB. Se accede a la tabla de páginas para encontrarla.
- – Page Fault: Ocurre si la página no está en la memoria principal. Es una operación mucho más lenta.
- – Organización: Similar a las cachés (conjunto asociativo, etc.).

---

## Página 11

Fig. 10-9.Address translation with TLB.

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 12

## Protección de Memoria

- La memoria virtual aísla los programas entre sí.
- – Cada programa tiene su propio espacio de direcciones virtuales, pero comparten el espacio de direcciones físicas.
- – La traducción de direcciones previene que un programa acceda a los datos de otro.
- – Simplifica la programación, ya que los programas no necesitan preocuparse por los demás.

---

## Página 13

Fig. 10-11. Protection through virtual memory.

<!-- figura -->

---

## Página 14

## Interacción con las Cachés

- ¿Cuándo se realiza la traducción de direcciones en relación con el acceso a la caché?
- – Caché virtualmente direccionada, físicamente etiquetada:
- La traducción y el acceso a la caché ocurren en paralelo. Proporciona la mejor combinación de velocidad y protección.
- – Cachés físicamente direccionadas, físicamente etiquetadas:
- La traducción debe completarse antes del acceso a la caché. Más lenta pero no tiene problemas de aliasing.

Fig. 10-12.  Virtually addressed/physically tagged cache access.

<!-- figura -->

---

## Página 15

## Resumen y Conclusiones

- La memoria virtual es una técnica fundamental que ofrece una gran capacidad de almacenamiento y una protección robusta.
- – Conceptos Clave:
- Traducción de direcciones: el mapeo de direcciones virtuales a físicas.
- Tablas de páginas y TLBs: estructuras que aceleran la traducción.
- Protección: aísla los espacios de direcciones de los programas para una operación segura.
- La interacción con la caché es clave para el rendimiento.
- – El diseño de la memoria virtual es un pilar de los sistemas operativos modernos.
