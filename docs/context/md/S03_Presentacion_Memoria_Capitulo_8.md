<!-- Fuente: docs/context/presentaciones/Semana_3/Presentacion_Memoria_Capitulo_8.pdf | Docling, ocr=True -->
# Presentacion_Memoria_Capitulo_8

## Página 1

## Sistemas de Memoria: Velocidad, Capacidad y Jerarquía

Basado en el Capítulo 8 de Schaum's Outline of Computer Architecture Por: Dr-Ing Ronny García R

<!-- figura -->

---

## Página 2

## Introducción

- La memoria no es una "caja negra" uniforme. Su rendimiento es clave para la velocidad general del sistema.
- Cubriremos tres áreas principales:

Métricas de rendimiento (Latencia, Rendimiento, Ancho de Banda).

Jerarquías de memoria.

Tecnologías de memoria (SRAM, DRAM).

<!-- figura -->

---

## Página 3

## Métricas de Rendimiento de la Memoria

- ¿Cómo medimos la velocidad de la memoria? Con tres términos clave:
- – · Latencia: Tiempo que tarda una operación en completarse (en ns).
- – · Rendimiento (Throughput): Tasa de operaciones (operaciones/s).
- – · Ancho de Banda (Bandwidth): Tasa total de datos (bytes/s).
- – Ejemplo: Un sistema con 10 ns de latencia y 32 bits por operación tiene un rendimiento de 100M operaciones/s y un ancho de banda de 400M bytes/s.

<!-- figura -->

---

## Página 4

## Optimizando el Rendimiento de la Memoria

- Las operaciones de memoria no siempre son secuenciales. Se usan técnicas para mejorar el rendimiento:
- – Pipelining: Múltiples operaciones se superponen en ejecución para aumentar el rendimiento.
- – Precarga (Precharge): Realiza trabajo por adelantado para que la siguiente operación sea más rápida.
- – Paralelismo (Bancos de Memoria): Múltiples memorias procesan solicitudes en paralelo.
- Sistemas Replicados: Copias completas de la memoria.
- Sistemas Bancarizados: Datos divididos entre bancos, más eficientes.

Fig. 8-1. Banked/replicated memory system.

<!-- figura -->

---

## Página 5

## Jerarquías de Memoria

- Los sistemas modernos son jerarquías de memoria de varios niveles.
- – ¿Por qué una jerarquía? El costo por bit es inversamente proporcional a la velocidad.
- – Niveles superiores: pequeños y rápidos (Cachés de SRAM).
- – Niveles inferiores: grandes y lentos (Memoria principal DRAM, discos duros).
- – El objetivo es una memoria con velocidad promedio alta y costo promedio bajo.

Fig. 8-2.N Memory hierarchies.

<!-- figura -->

---

## Página 6

## Terminología de la Jerarquía de Memoria

- Términos clave para entender la jerarquía:
- – · Acierto (Hit): Cuando se encuentra una dirección en un nivel.
- – · Fallo (Miss): Cuando no se encuentra una dirección.
- – · Tasa de aciertos/fallos: Porcentaje de aciertos/fallos en un nivel.
- – · Evicción o Reemplazo: Eliminar un bloque para hacer espacio.
- – Políticas de escritura: Write-back vs. Writethrough.

---

## Página 7

## Cálculo del Tiempo de Acceso Promedio

Fórmula: Tiempo\_acceso\_promedio = (T\_acierto × P\_acierto) + (T\_fallo × T\_fallo\_promedio)

## Ejemplo de 3 niveles:

- Caché: 5 ns, tasa de aciertos del 80%.
- Memoria principal: 100 ns, tasa de aciertos del 99.5%.
- Memoria virtual (disco): 10 ms (10,000,000 ns).

## Cálculo paso a paso:

1. Memoria principal: (100 ns × 0.995) + (10,000,000 ns × 0.005) = 50,099.5 ns
2. Caché: (5 ns × 0.80) + (50,099.5 ns × 0.20) = 10,024 ns

Conclusión: El tiempo de acceso promedio es de 10,024 ns, a pesar de que la caché es de solo 5 ns. Esto muestra el gran impacto de los fallos.

---

## Página 8

## Tecnologías de Memoria: SRAM vs. DRAM

- SRAM (Static RAM):
- – Tecnología: Usa transistores (flip-flop). Mantiene los datos estáticamente.
- – Velocidad: Muy rápida.
- – Densidad: Baja, es más cara por bit. Uso: Cachés.
- DRAM (Dynamic RAM):
- – Tecnología: Usa un transistor y un capacitor. Pierde datos dinámicamente.
- – Velocidad: Más lenta.
- – Densidad: Alta, es más barata por bit. Uso: Memoria principal.

Fig. 8-3.1 Memory chip organization.

<!-- figura -->

---

## Página 9

## Tecnologías de Memoria: SRAM

Fig. 8-4. SRAM bit cell.

<!-- figura -->

Fig.8-5.SRAM access.

---

## Página 10

## Organización y Acceso a la Memoria DRAM

- Acceso a la DRAM:
- – La dirección se divide en dirección de fila (RAS) y de columna (CAS).
- – Modo de página (Page Mode):
- Lee una fila de datos completa en un búfer. Accesos subsecuentes a la misma fila solo requieren la dirección de columna.
- – SDRAM: Versión sincronizada de DRAM que usa pipelining para mayor ancho de banda.

---

## Página 11

## Tecnologías de Memoria: DRAM

<!-- figura -->

Normal Access Page ModeAccess

Fig. 8-9. Page mode access.

---

## Página 12

## Resumen y Conclusiones

- El rendimiento de la memoria es un equilibrio constante.
- Conceptos clave:
- – Métricas: Latencia vs. Rendimiento vs. Ancho de banda.
- – Organización: Pipelining y sistemas bancarizados para aumentar el paralelismo.
- – Jerarquía: Cachés (SRAM) y memoria principal (DRAM) logran un alto rendimiento y bajo costo.
- – El promedio de acceso a la memoria es una función crítica de las tasas de aciertos.
- Un diseño exitoso no es solo tener una tecnología ultra-rápida, sino combinar varias de forma inteligente.
