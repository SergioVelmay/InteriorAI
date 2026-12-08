# Paso 59 — Versión 4.3.0

## 1. Objetivo

Publicar la 4.3.0 con lo hecho desde la 4.2.0:

- **La documentación:** la web con Zensical ([Paso 57](paso-57-zensical.md), B-103) y en español e
  inglés ([Paso 58](paso-58-web-bilingue.md), B-128).
- **El mantenimiento de dependencias** integrado antes en `main`: `soupsieve` 4.1.4 exigiendo
  Python 3.11.5 (B-127, PR #91), Pillow sin el override (B-024, PR #92), el cierre de las E2E
  intermitentes con Edge (B-120, PR #93) y las actualizaciones de Dependabot (PRs #85 a #90).

## 2. Decisiones tomadas (usuario)

| Tema | Decisión |
|------|----------|
| Versión | **4.3.0** (2026-12-08), decidida antes de empezar el Paso 57: funciones nuevas en la documentación y mantenimiento, sin cambios incompatibles |
| Publicación | Etiqueta y Release solo con el OK del usuario, tras el merge y con la CI de `main` en verde |

## 3. Implementación

| Parte | Cambios |
|-------|---------|
| Versión | `4.3.0` en los cuatro `pyproject.toml` (y en `/health`), `uv.lock` y `docs/referencia/openapi.json` |
| CHANGELOG | «Sin publicar» pasa a `[4.3.0] — 2026-12-08`, con la nota de actualización: sin cambios en el `.env` ni migración; fuera de Docker hace falta Python 3.11.5 o superior. Enlace `[4.3.0]` al final |
| README y web | Versión 4.3.0 en `README.md` y `README.en.md`; página Versiones, en los dos idiomas, con la fila nueva y la nota «Desde la 4.2.0 a la 4.3.0» |
| Bitácora | Cierre de los Pasos 57 (PR #94, `f320679`) y 58 (PR #95, `bde2add`) con lo comprobado en la web publicada; B-103 y B-128 resueltas; B-129 sigue abierta |

## 4. Validación

| Prueba | Resultado |
|--------|-----------|
| `uv run ruff check .` y `uv run ruff format --check .` | ✅ All checks passed; 262 archivos ya formateados |
| `uv run pytest` | ✅ 421 passed (incluye el esquema OpenAPI con la versión nueva) |
| `uvx pre-commit run --all-files` | ✅ |
| `uv run --group docs python tools/web.py build` | ✅ Los dos idiomas sin avisos; 0 enlaces rotos en 56 páginas |
| CI de la PR [#96](https://github.com/SergioVelmay/InteriorAI/pull/96) | ✅ Lint y tests (49 s), gitleaks de todo el historial (12 s), Docker y extremo a extremo (4 min 30 s), documentación (18 s). Publicar en GitHub Pages se omitió, como corresponde en una PR |
| `/health` tras reconstruir Docker (`docker compose up --build -d --wait`) | ✅ `version` 4.3.0, `mode` `mock`; `data-init` Exited (0), backend y frontend healthy, frontend 200 |

Coste del paso: **0 €**. Ninguna llamada a IA.

## 5. Estado final

✅ Cerrado — rama `feat/paso-59`, PR [#96](https://github.com/SergioVelmay/InteriorAI/pull/96)
revisada y mergeada por el usuario (2026-12-08, commit `e410c80`). Con la CI de `main` en verde
(CI y Documentación) y el OK del usuario: etiqueta anotada `v4.3.0` sobre `e410c80` y
[Release «InteriorAI 4.3.0»](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.3.0), la
última, con las notas del CHANGELOG (enlaces relativos reescritos a `blob/v4.3.0/`).

Comprobado tras publicar: la Release y el enlace de sus notas devuelven 200; la página Versiones
de la web lista la 4.3.0 en los dos idiomas; `/health` responde la versión 4.3.0 en `mock`.

## 6. Pendiente / futuro

- **B-129**: los textos de la búsqueda de Zensical en inglés (revisar con cada actualización).
