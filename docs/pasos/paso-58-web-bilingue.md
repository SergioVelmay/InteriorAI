# Paso 58 — La web en español e inglés (B-128)

## 1. Objetivo

Publicar toda la web pública también en inglés, con un selector de idioma en la cabecera, y
traducir `README.md`, `CONTRIBUTING.md` y `SECURITY.md`. El español sigue siendo el original y no
cambia de dirección. Segundo paso de la 4.3.0, sobre la migración a Zensical (Paso 57).

## 2. Decisiones tomadas

Decisiones del usuario (2026-12-08):

| # | Tema | Decisión |
|---|------|----------|
| 1 | Rutas | Las mismas en los dos idiomas (`/en/manual/bocetos/`), para que el selector conserve la página |
| 2 | Alcance | La web completa más `README.en.md`, `CONTRIBUTING.en.md` y `SECURITY.en.md`. La bitácora, `docs/agent/` y el CHANGELOG siguen en español |
| 3 | Interfaz | Sigue en español: el inglés cita sus textos en español con la traducción y usa las mismas capturas |
| 4 | Swagger | El del Paso 57 (jsDelivr con SRI), común a los dos idiomas |
| 5 | Versión | Se publica la 4.3.0 al final (Paso 59) |

Decisiones técnicas:

| Tema | Decisión | Por qué |
|------|----------|---------|
| Dos construcciones | `mkdocs.yml` (español, `docs/` → `site/`) y `mkdocs.en.yml` (inglés, `docs/en/` → `site/en/`) | Zensical solo admite un idioma por proyecto. El inglés hereda con `INHERIT` y redefine solo dirección, idioma, menú, textos del tema y `edit_uri` |
| Lo común, una sola vez | Capturas, estilos, scripts, `openapi.json` y `swagger.html` viven en `docs/`; `tools/web.py` los copia a `docs/en/` antes de construir (copias en `.gitignore`) | Duplicar las 98 capturas (3,5 MB) obligaría a cambiarlas dos veces. Zensical no lee fuera de su `docs_dir` |
| `tools/web.py` | `build` (los dos idiomas, como la CI) y `serve` (los dos juntos bajo `/InteriorAI/`, como GitHub Pages) | `zensical serve` sirve un solo idioma, así que el selector no se podría probar en local |
| Selector de idioma | `extra.alternate` más `docs/javascripts/idioma.js` | El selector de Zensical busca la página en el `sitemap.xml` del otro idioma, pero **desde el inglés nunca lo intenta** (`/InteriorAI/en/` empieza por `/InteriorAI/`, así que cree estar ya en el español) y en local el sitemap lleva las URL de producción: siempre llevaba a la portada. Con rutas iguales basta con cambiar la raíz; el script se adelanta a Zensical en la fase de captura del clic. El anclaje no se conserva porque los títulos traducidos tienen otro |
| Traducción | Cinco agentes en paralelo con unas reglas y un glosario comunes (`docs/agent/web_bilingue.md`), revisados después por muestreo y con las comprobaciones automáticas | 26 páginas y unas 17 600 palabras con la raíz. El glosario se queda para mantener la web |
| Que no se desincronicen | Regla en `AGENTS.md`, `flujo_de_trabajo.md` y la plantilla de PR, más `tools/tests/test_web_i18n.py` | Mismas páginas, mismo menú, configuración heredada, enlaces e imágenes con destino y línea de idioma en los documentos de la raíz |

## 3. Implementación

| Archivo | Cambio |
|---------|--------|
| `mkdocs.yml` | Comandos de `tools/web.py`, `en/` fuera del español, `extra.alternate` e `idioma.js` |
| `mkdocs.en.yml` | Nuevo: hereda de `mkdocs.yml`; inglés en `docs/en/` → `site/en/` |
| `docs/en/**/*.md` | Nuevo: las 26 páginas en inglés, con las mismas rutas |
| `docs/javascripts/idioma.js` | Nuevo: el selector abre la misma página en el otro idioma |
| `tools/web.py` | Nuevo: copia lo común, construye los dos idiomas y los sirve en local |
| `tools/tests/test_web_i18n.py` | Nuevo: paridad entre idiomas (33 comprobaciones) |
| `README.en.md`, `CONTRIBUTING.en.md`, `SECURITY.en.md` | Nuevos; los originales llevan la línea «**Español** · [English]» |
| `docs/agent/web_bilingue.md` | Nuevo: cómo está montada la web, la regla de los dos idiomas, cómo se traduce y glosario |
| `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `docs/agent/flujo_de_trabajo.md`, `.github/pull_request_template.md`, `docs/desarrollo/index.md` (y su versión inglesa) | La regla de los dos idiomas y los comandos de `tools/web.py` |
| `.github/workflows/docs.yml` | Construye con `tools/web.py build`; se dispara también con `mkdocs.en.yml` y `tools/web.py` |
| `pyproject.toml` | `tools/tests` en `testpaths` |
| `.gitignore` | Las copias de lo común en `docs/en/` |
| `CHANGELOG.md`, `docs/pasos/` | «Sin publicar», B-128 y el cierre de los resultados del Paso 57 |

## 4. Validación

Todo en local, sin coste.

| Comprobación | Resultado |
|--------------|-----------|
| `uv run --group docs python tools/web.py build` | ✅ Los dos idiomas: «No issues found» (0,7 s el español, 1,7 s el inglés) |
| `uv run pytest tools/tests` | ✅ 33 passed |
| Enlaces internos del HTML generado (script propio sobre `site/`, página y anclaje) | ✅ 56 páginas, 0 enlaces rotos. Los 5 enlaces con anclaje entre páginas apuntan a los títulos traducidos |
| Selector de idioma en Edge con Playwright (`tools/web.py serve`) | ✅ Bocetos → `/en/manual/bocetos/`, `/en/manual/composicion/` → `/manual/composicion/`, portadas en los dos sentidos, API REST y Licencia; 0 errores. Antes de `idioma.js`, los dos sentidos llevaban a la portada |
| Páginas inglesas en Edge | ✅ Las capturas cargan (16 a 19 por página del manual, ninguna rota), el Swagger (7 grupos) y los diagramas mermaid traducidos se dibujan; 0 errores de consola en 10 páginas |
| CI de la PR #95 | ✅ Lint y tests (48 s, con las 33 pruebas nuevas), gitleaks de todo el historial (13 s), Docker y extremo a extremo (4 min 39 s), construcción de la documentación en los dos idiomas (19 s). La publicación en GitHub Pages se omite, como corresponde en una PR |
| Revisión de la traducción por muestreo | ✅ Inicio, Bocetos, Datos: textos de la interfaz en español con la traducción, cifras al estilo inglés, mismas secciones e imágenes |
| `uv run ruff check .`, `uv run ruff format --check .` | ✅ All checks passed; 261 archivos ya formateados |
| `uv run pytest` | ✅ 421 passed en 100,17 s (388 + las 33 nuevas) |
| `uvx pre-commit run --all-files` | ✅ Todos los hooks pasan |

## 5. Estado final

✅ Cerrado — rama `feat/paso-58`, PR [#95](https://github.com/SergioVelmay/InteriorAI/pull/95)
revisada y mergeada por el usuario después de la #94 (2026-12-08, commit `bde2add`). Comprobado en
la web publicada con Edge: `/InteriorAI/en/` responde y el selector conserva la página en los dos
sentidos (Bocetos, Composición, portadas, API REST, Licencia), sin errores de consola.

## 6. Pendiente / futuro

- B-129 (del Paso 57): los textos de la búsqueda de Zensical salen en inglés también en la web
  española.
- Paso 59: la versión 4.3.0.
