# Herramientas

Scripts de apoyo. Los marcados «heredado» vienen de la carpeta `SII 2026` (II semestre 2026, curso anterior de Arquitectura) y **no se han probado en este repositorio**.

| Herramienta | Origen | Para qué |
|---|---|---|
| `calc_geometria.py` | Nueva (este repo) | Calcula líneas, offset/índice/tag y tamaño de la matriz de tags de cada nivel de caché, y desglosa una dirección. Fuente de las cifras de `docs/jerarquia_memoria/`. |
| `transcribir_docling.py` | Heredado de `p2-arqui-gem5/tools` | Convierte PDF/HTML de clase a Markdown con [Docling](https://github.com/docling-project/docling). Lee `docs/context/presentaciones/` y escribe en `docs/context/md/`. Requiere `pip install docling`. |
| `gem5/` | Heredado de `p2-arqui-gem5/scripts` | Utilidades de gem5 del proyecto 2 del curso anterior (parseo de `stats.txt`, tablas, gráficas, preparación del entorno). **Dependen de la estructura de ese proyecto** (`results/`, `bin/`, `make all`) y de un contenedor con gem5; sirven de referencia o punto de partida, no funcionan tal cual aquí. |

## Pendiente de copiar

No se copiaron las herramientas del normalizador AVX2 (`p1-arqui-juaa/tools`) ni las de DSP, por ser específicas de esos proyectos.
