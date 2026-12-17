# CLAUDE.md

Guía para Claude Code en este repositorio. Las reglas de git de `CONTRIBUTING.md` aplican sin volver a preguntar.

## Qué es

Repo del curso de verano de Arquitectura de Computadores (EL4314). El proyecto del curso es un **procesador superescalar en SystemVerilog**, hecho en grupo. Todo se documenta con diagramas de bloques de primer y segundo nivel, diseño modular y **señales tipadas**.

## Reglas de trabajo

- Idioma: español en documentación, commits y comentarios.
- **Git sin PR**: ramas por tarea desde `develop` (`feature/`, `fix/`, `refactor/`, `chore/`, `docs/`), Conventional Commits en español, integrar con `git merge --no-ff` a `develop`, publicar `develop` y borrar la rama de trabajo. Nunca commitear directo en `develop` ni `main`; nunca `push --force`; `main` solo cuando el grupo lo pida.
- Antes de integrar: `git fetch`, traer los cambios nuevos de `origin/develop` a la rama de trabajo y compilar de nuevo.
- Es un repo compartido: antes de editar un archivo que no sea tuyo, revisar `git log origin/develop -- <archivo>`.

## Convenciones de SystemVerilog

- Tipos compartidos en paquetes (`rtl/pkg/`): `typedef logic [..]`, `typedef enum`, `typedef struct packed`. **Los puertos usan tipos del paquete, no `logic [N:0]` sueltos.**
- Nombres: tipos `*_t`, enums `*_e`, parámetros y constantes `MAYUSCULAS`, señales `snake_case`. Handshake `*_valid` / `*_ready`.
- Un módulo por archivo, con el mismo nombre del archivo. `clk` y `rst_n` (reset activo en bajo, asíncrono) en todos.
- Módulos parametrizables: la misma `cache_dm` sirve para L1I, L1D, L2 y L3 cambiando `CACHE_BYTES`.
- Cualquier cifra de geometría sale de **una** fórmula: `mem_hier_pkg` ↔ `herramientas/calc_geometria.py` ↔ la tabla de `docs/jerarquia_memoria/README.md` deben coincidir (lo comprueba `tb/tb_mem_hier_pkg.sv`).

## Comandos

```bash
mkdir -p build
iverilog -g2012 -o build/tb_geom rtl/pkg/*.sv rtl/mem/*.sv tb/tb_mem_hier_pkg.sv && vvp build/tb_geom   # compila y verifica geometría
python herramientas/calc_geometria.py                    # tabla Markdown de tamaños
python herramientas/calc_geometria.py --dir 0x1234ABCD   # desglosa una dirección en tag/índice/offset
```

## Notas

- `docs/context/md/` son apuntes del curso anterior (transcritos de PDF). Son contexto, no especificación del curso actual: si algo contradice lo que pidió el profesor este verano, manda el profesor.
- Los diagramas se escriben en Mermaid (`docs/jerarquia_memoria/diagramas/*.mmd`) y se exportan a PNG para el README.
- No incluir correos ni datos personales de compañeros en archivos del repo.
