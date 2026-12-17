# Flujo de trabajo con git

Reglas del grupo. **No usamos Pull Requests**: cada quien integra su rama a `develop` con un merge commit.
Por eso todos los integrantes tienen permiso de escritura en el repositorio, y por eso importa seguir el orden.

## Ramas

| Rama | Para qué |
|---|---|
| `main` | Estable. De momento solo tiene el commit inicial. Solo recibe cambios desde `develop` y **solo cuando el grupo lo decida**. |
| `develop` | Integración. Aquí vive lo terminado. **Nunca se commitea directo.** |
| `feature/…` `fix/…` `refactor/…` `chore/…` `docs/…` | Una por tarea, creada desde `develop`, nombre corto en minúsculas (`feature/cache-dm`, `docs/diagrama-l2`). |

## Paso a paso de una tarea

```bash
# 1. Empezar: develop al día y rama nueva desde ahí
git switch develop
git pull --ff-only origin develop
git switch -c feature/nombre-corto

# 2. Trabajar con commits pequeños, uno por cambio lógico
git add <archivos>
git commit -m "feat(cache): agregar comparador de tags"

# 3. Terminar: volver a traer develop por si alguien integró antes que tú
git fetch origin
git log --oneline HEAD..origin/develop      # ¿hay cambios nuevos?
git merge origin/develop                    # si los hay, mézclalos EN TU RAMA y resuelve conflictos ahí
#    -> compila y corre las pruebas otra vez antes de seguir

# 4. Integrar con merge commit (sin rebase ni squash)
git switch develop
git pull --ff-only origin develop
git merge --no-ff feature/nombre-corto -m "Merge branch 'feature/nombre-corto' into develop"
git push origin develop

# 5. Limpiar
git branch -d feature/nombre-corto
```

Si `git push origin develop` falla por «non-fast-forward», alguien publicó mientras integrabas: repite desde el paso 3. **Nunca `git push --force`.**

## Commits (Conventional Commits, en español)

`tipo(alcance): descripción corta` — imperativo, minúscula, sin punto final, hasta 72 caracteres.

- Tipos: `feat`, `fix`, `refactor`, `chore`, `docs`, `test`.
- Ejemplos: `docs(memoria): dibujar diagrama de nivel 2 de la caché`, `chore(herramientas): agregar script de transcripción`.
- El cuerpo es opcional y explica el porqué.

## Antes de integrar

- El árbol está limpio (`git status`) y la rama no trae commits ajenos inesperados (`git log develop..mi-rama`).
- Los diagramas siguen coherentes con las tablas: si cambiaste un tamaño o el tipo de una señal, actualiza **a la vez** `herramientas/diagramas/bloques.py`, los SVG/PNG regenerados y la tabla del documento.
- Los enlaces entre documentos funcionan y las imágenes se ven al abrir el README en GitHub.
- Si más adelante se agrega código (`rtl/`, `tb/`), tiene que compilar antes de integrarse.

## Qué no se hace

- No se commitea en `develop` ni en `main`.
- No se hace `push --force`, ni se reescribe historia ya publicada, ni se borran ramas de otras personas.
- No se suben secretos, correos ni datos personales, ni binarios pesados (videos, `.vcd` grandes).
- Los archivos binarios (`.pdf`, `.pptx`, `.docx`) no se fusionan: avisen en el grupo antes de editar uno que otra persona pueda haber tocado.
