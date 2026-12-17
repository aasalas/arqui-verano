# Arquitectura de Computadores — curso de verano

Repositorio del grupo para el curso de verano (repetición de Arquitectura de Computadores, EL4314).
La idea del profesor es construir a lo largo del curso un **procesador superescalar en SystemVerilog (`.sv`)**,
documentando cada bloque con diagramas de bloques, diseño modular y señales tipadas.

## Estado

| Tema | Dónde | Estado |
|---|---|---|
| Jerarquía de memoria L1 / L2 / L3 (mapeo directo): tamaños, diagramas de bloques de nivel 1 y 2, señales tipadas | [`docs/jerarquia_memoria/`](docs/jerarquia_memoria/README.md) | Documentado (solo diagramas y especificación, sin código) |
| Procesador superescalar | — | Por empezar |

## Estructura

```
docs/
  jerarquia_memoria/   especificación + diagramas de bloques (nivel 1 y 2) + tabla de señales tipadas
  context/md/          apuntes del curso anterior (diapositivas transcritas a Markdown)
  context/practicas/   prácticas de caché con gem5 del curso anterior
herramientas/          scripts de apoyo (ver herramientas/README.md)
```

El código SystemVerilog se agregará en carpetas propias (`rtl/`, `tb/`) cuando el curso lo pida.

## Cómo trabajamos con git (sin Pull Requests)

Resumen; el detalle está en [`CONTRIBUTING.md`](CONTRIBUTING.md).

1. La rama de integración es **`develop`**. No se commitea directo en ella.
2. Cada tarea va en su **propia rama creada desde `develop`**: `feature/…`, `fix/…`, `refactor/…`, `chore/…` o `docs/…`.
3. Commits pequeños con **Conventional Commits** en español: `tipo(alcance): descripción corta`.
4. Al terminar la tarea se integra con **merge commit** (`git merge --no-ff`), se publica `develop` y se borra la rama de trabajo.
5. **No usamos PR.** Como todos tienen permiso de escritura, hay que **traer `develop` antes de integrar** para no pisar el trabajo de otros.
