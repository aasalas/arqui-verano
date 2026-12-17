<!-- Fuente: docs/context/presentaciones/Semana_4/Presentacion_Cache.pdf | Docling, ocr=True -->
# Presentacion_Cache

## Página 1

## Cachés: Acelerando el Sistema de Memoria

Basado en el Capítulo 9 de Schaum's Outline of Computer Architecture Por: Dr-Ing Ronny García Ramírez

---

## Página 2

## Introducción a las Cachés

- Las cachés son el nivel más alto y rápido de la jerarquía de memoria.
- – Son pequeñas y rápidas, implementadas con SRAM.
- – Contienen hardware para rastrear direcciones y mover datos.
- – Puntos clave de este capítulo:
- Organización, políticas, y categorización de fallos.

<!-- figura -->

---

## Página 3

## Conceptos Básicos de Caché

- Términos para describir una caché:
- – Capacidad: La cantidad total de datos que puede almacenar (p. ej., 32 KB).
- – Longitud de línea (Line Length): El tamaño del bloque de datos que se transfiere (p. ej., 64 bytes).
- – Cachés de Instrucciones vs. Datos:
- Cachés de Harvard: Separadas para instrucciones y datos. Permiten accesos simultáneos.
- Cachés unificadas: Almacenan ambos. Menos ancho de banda.

<!-- figura -->

---

## Página 4

## Mapeo y Asociatividad

- Define dónde puede residir una dirección de memoria en la caché.
- – Directamente Mapeada: Cada dirección solo tiene una ubicación posible.
- – Completamente Asociativa: Cualquier dirección puede ir a cualquier ubicación. Muy flexible.
- – Conjunto Asociativo (Set-Associative): Un punto intermedio. Una dirección tiene un número fijo de ubicaciones posibles dentro de un conjunto.

Fig. 9-5.Address breakdown.

<!-- figura -->

---

## Página 5

## Directamente mapeado

Fig.9-4.Direct-mapped cache.

<!-- figura -->

---

## Página 6

## Completamente asociativo

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 7

## Conjunto asociativo

Fig.9-6.Two-way set-associative cache.

<!-- figura -->

---

## Página 8

## Políticas de Reemplazo y Escritura

- Política de reemplazo: Decide qué línea se expulsa cuando la caché está llena.
- – LRU (Least-Recently Used): Expulsa la línea usada hace más tiempo. El más común.
- – Aleatoria: Expulsa una línea seleccionada al azar. Más simple de implementar.
- – Políticas de escritura: Manejan las operaciones de almacenamiento (stores).
- Write-Back: Escribe los datos solo en la caché y actualiza la memoria principal cuando la línea se expulsa.
- Write-Through: Escribe los datos en la caché y en la memoria principal al mismo tiempo.

---

## Página 9

Fig.9-7.LRUvs.not-most-recently-used replacement.

<!-- figura -->

---

## Página 10

## Categorías de Fallos de Caché

- Comprender los fallos ayuda a mejorar el diseño de la caché:
- – Fallos obligatorios (Compulsory): Ocurren en la primera referencia a un bloque.
- – Fallos de capacidad (Capacity): Ocurren porque el conjunto de datos es más grande que la caché.
- – Fallos de conflicto (Conflict): Ocurren cuando varias líneas compiten por el mismo espacio en una caché no completamente asociativa.

---

## Página 11

## Implementación de la Caché

- Los componentes clave de una caché:
- – Array de Tags: Almacena las direcciones de los datos en la caché. Contiene bits de validez y suciedad (dirty bits).
- – Array de Datos: Almacena los datos reales de la caché.
- – Lógica de Acierto/Fallo: Compara la dirección solicitada con los tags para determinar si hay un acierto.

Fig.9-9.Tag array entry.

<!-- figura -->

Onerowfor each setin the cache

All entries from the selected set are sent to the hit/miss logic

<!-- figura -->

Fig. 9-8.Tag array for 4-way set-associative cache.

---

## Página 12

Fig.9-11.Data array organization.

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 13

Fig. 9-10. Hit/miss logic.

<!-- figura -->

_(página gráfica: sin texto extraíble)_

---

## Página 14

## Cachés Multinivel

- Muchos sistemas usan más de un nivel de caché para mejorar el rendimiento.
- – L1 (Nivel 1): Generalmente en el chip del procesador. Pequeña y muy rápida. A menudo se separa en caché de instrucciones y de datos.
- – L2 y L3: Más grandes y lentas que L1. Suelen ser unificadas.
- – Cada nivel de la jerarquía es más grande y lento que el nivel superior.

Fig. 9-12. Multilevel cache hierarchy.

<!-- figura -->

---

## Página 15

## Resumen y Conclusiones

- Una caché es una memoria pequeña y rápida que reduce la latencia promedio de acceso a la memoria.
- – Conceptos Clave:
- La capacidad, la longitud de línea y la asociatividad son los parámetros clave de diseño.
- Las políticas de reemplazo y escritura equilibran rendimiento y complejidad.
- Los fallos se clasifican en obligatorios, de capacidad y de conflicto.
- Las cachés multinivel son comunes para un mejor rendimiento.
- – El diseño de la caché es fundamental para el rendimiento del sistema en su conjunto.
