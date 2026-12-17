# CLAUDE.md

Guía para Claude Code en este repositorio. Las reglas de git de `CONTRIBUTING.md` aplican sin volver a preguntar.

## Qué es

Repo del curso de verano de Arquitectura de Computadores (EL4314). El proyecto del curso es un **procesador superescalar en SystemVerilog**, hecho en grupo. Todo se documenta con diagramas de bloques de primer y segundo nivel, diseño modular y **señales tipadas**.

Por ahora el repo es **solo documentación**: no hay RTL ni testbenches, y no se deben agregar sin que el grupo lo pida.

## Reglas de trabajo

- Idioma: español en documentación, commits y comentarios.
- **Git sin PR**: ramas por tarea desde `develop` (`feature/`, `fix/`, `refactor/`, `chore/`, `docs/`), Conventional Commits en español, integrar con `git merge --no-ff` a `develop`, publicar `develop` y borrar la rama de trabajo. Nunca commitear directo en `develop` ni `main`; nunca `push --force`; `main` solo cuando el grupo lo pida.
- Antes de integrar: `git fetch`, traer los cambios nuevos de `origin/develop` a la rama de trabajo y revisar de nuevo.
- Es un repo compartido: antes de editar un archivo que no sea tuyo, revisar `git log origin/develop -- <archivo>`.

## Convenciones de documentación de diagramas

- Los diagramas los genera `herramientas/diagramas/bloques.py` (SVG con coordenadas explícitas, PNG vía Edge/Chrome). **No usar Mermaid ni layouts automáticos:** el grupo pidió líneas rectas a 90° y datapath de izquierda a derecha.
- **Nivel 1** = bloques del sistema; **nivel 2** = el interior de cada bloque del nivel 1.
- Cada flecha se etiqueta con la señal y su tipo: `nombre: tipo_t`. Los tipos se definen **una sola vez** en la tabla de señales tipadas del documento; no se inventan anchos sueltos en los diagramas.
- Convención de nombres para cuando llegue el RTL: tipos `*_t`, enums `*_e`, constantes `MAYUSCULAS`, señales `snake_case`, handshake `*_valid` / `*_ready`, un módulo por archivo, `clk` y `rst_n` (reset activo en bajo).
- Cualquier cifra de tamaño o ancho sale de una fórmula escrita en el documento (tag = dirección − índice − offset). Si cambias un tamaño, recalcula toda la tabla.

## Notas

- `docs/context/md/` son apuntes del curso anterior (transcritos de PDF). Son contexto, no especificación del curso actual: si algo contradice lo que pidió el profesor este verano, manda el profesor.
- No incluir correos ni datos personales de compañeros en archivos del repo.
