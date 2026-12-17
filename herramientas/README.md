# Herramientas

Scripts de apoyo. Los heredados de la carpeta `SII 2026` (II semestre 2026, curso anterior de Arquitectura) **no se han probado en este repositorio**.

| Herramienta | Origen | Para qué |
|---|---|---|
| `diagramas/bloques.py` | Nuevo (este repo) | Genera los diagramas de bloques de `docs/jerarquia_memoria/diagramas/` como SVG y PNG, con líneas rectas a 90° y datapath de izquierda a derecha. Sin dependencias; el PNG usa Edge o Chrome. Probado aquí en Windows. |
| `transcribir_docling.py` | `p2-arqui-gem5/tools` | Convierte PDF/HTML de clase a Markdown con [Docling](https://github.com/docling-project/docling). Lee `docs/context/presentaciones/` y escribe en `docs/context/md/`. Requiere `pip install docling`. |
| `gem5/` | `p2-arqui-gem5/scripts` | Utilidades de gem5 del proyecto 2 del curso anterior (parseo de `stats.txt`, tablas, gráficas, preparación del entorno). **Dependen de la estructura de ese proyecto** (`results/`, `bin/`, `make all`) y de un contenedor con gem5; sirven de referencia o punto de partida, no funcionan tal cual aquí. |

## No se copiaron

Las herramientas del normalizador AVX2 (`p1-arqui-juaa/tools`) ni las de DSP, por ser específicas de esos proyectos.
