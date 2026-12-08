# Paso 57 — La web con Zensical (B-103)

## 1. Objetivo

Material for MkDocs deja de mantenerse el 5 de mayo de 2027 (B-103). Se migra la web pública a
Zensical, su sucesor del mismo equipo, **sin cambiar lo que ve el lector**: el mismo aspecto, las
mismas páginas y URLs, el Swagger de la API, el visor de imágenes y los diagramas. Es el primer
paso de la versión 4.3.0. El Paso 58 la hará bilingüe (B-128) y el Paso 59 publicará la versión.

## 2. Decisiones tomadas

Decisiones del usuario (2026-12-08), sobre el análisis previo en el chat:

| Tema | Decisión |
|------|----------|
| Alcance | Dos pasos separados: primero la migración (este) y después la web en español e inglés (Paso 58); al final, la versión 4.3.0 (Paso 59) |
| Swagger | Swagger UI desde jsDelivr con la versión fijada y hash de integridad (SRI), con el mismo aspecto que antes. No se guarda en el repositorio: `swagger-ui-bundle.js` pasa de 1 MB y el pre-commit lo rechaza. Se descartó Redoc porque cambia el aspecto |

Decisiones técnicas de este paso:

| Tema | Decisión | Por qué |
|------|----------|---------|
| Configuración | Se mantiene `mkdocs.yml`, que Zensical lee tal cual | Zensical admite `INHERIT` en YAML y no en `zensical.toml`: en el Paso 58, la configuración inglesa heredará de esta y solo redefinirá lo propio del idioma |
| Aspecto | `theme.variant: classic` | Por defecto Zensical usa la variante `modern`, con otra tipografía y otra cabecera; `classic` conserva el aspecto de Material y `extra.css` |
| Etiquetas `!!python/name` | Sustituidas por cadenas (`zensical.extensions.emoji.twemoji`, `pymdownx.superfences.fence_code_format`) | Zensical las resuelve desde cadenas; así sobra el `--unsafe` de `check-yaml` en el pre-commit |
| Plugins | `search` y `glightbox` sin opciones | Zensical los integra e ignora `lang`, `zoomable` y `draggable` |
| Swagger | `docs/referencia/swagger.html` en un iframe, más `docs/javascripts/swagger.js` | Zensical no ejecuta plugins de terceros: **`swagger-ui-tag` se ignora en silencio y la sección quedaba vacía sin que el modo estricto avisara**. El iframe aísla los estilos de Swagger de los de la web, como hacía el plugin. El script ajusta la altura al contenido y pasa la clase `dark-mode` (que trae el CSS oficial de Swagger UI) según el tema de la web |
| Configuración de Swagger | La misma que tenía el plugin: `docExpansion: none`, filtro, sin «Try it out» (`supportedSubmitMethods: []`), tema `monokai` | Solo de consulta: la web no tiene backend |
| Versión de Swagger UI | 5.36.0 (2026-11-23) | La última, con más de dos semanas publicada |
| Dependencia | `zensical>=0.1.5,<0.2` | Zensical está en 0.x y cambia cada semana: las subidas de versión menor se prueban a mano |

## 3. Implementación

| Archivo | Cambio |
|---------|--------|
| `mkdocs.yml` | Comandos de Zensical en la cabecera, `variant: classic`, `extra_javascript`, `search` y `glightbox` sin opciones, fuera `swagger-ui-tag` y cadenas en lugar de `!!python/name` |
| `docs/referencia/swagger.html` | Nuevo: Swagger UI 5.36.0 desde jsDelivr con SRI, solo de consulta |
| `docs/javascripts/swagger.js` | Nuevo: altura del iframe con `ResizeObserver` y tema con `MutationObserver` sobre `data-md-color-scheme` |
| `docs/referencia/api.md` | `<swagger-ui>` → `<iframe id="iai-swagger" src="swagger.html">`. La ruta es relativa al archivo fuente, como los enlaces Markdown: Zensical la reescribe |
| `docs/stylesheets/extra.css` | Iframe a todo el ancho y sin borde |
| `pyproject.toml`, `uv.lock` | Grupo `docs`: solo `zensical`. Salen `mkdocs-material`, `mkdocs-glightbox`, `mkdocs-swagger-ui-tag` y sus dependencias, entre ellas `beautifulsoup4` y `soupsieve` (B-127) |
| `.github/workflows/docs.yml` | `zensical build --strict`; fuera `NO_MKDOCS_2_WARNING` |
| `.pre-commit-config.yaml` | `check-yaml` sin `--unsafe` |
| `CLAUDE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore`, `.github/pull_request_template.md`, `docs/agent/flujo_de_trabajo.md`, `docs/desarrollo/index.md` | Comandos y nombre de la herramienta |
| `CHANGELOG.md` | «Sin publicar»: la web con Zensical |
| `docs/pasos/BACKLOG.md` | B-103 con destino el Paso 57; nuevas B-128 (web bilingüe) y B-129 (textos de la búsqueda en inglés) |

## 4. Validación

Todo en local, sin coste (la web no llama a la IA).

| Comprobación | Resultado |
|--------------|-----------|
| Web actual con Zensical 0.1.5, sin tocar nada (análisis previo) | ✅ `zensical build --strict`: «No issues found» en 0,8 s; `agent/` y `pasos/` siguen fuera. Única rotura: la etiqueta `<swagger-ui>` sale tal cual en el HTML, con la sección vacía |
| `uv run --group docs zensical build --strict` | ✅ «No issues found», 0,7–1,3 s |
| Recorrido en Edge con Playwright sobre `zensical serve` (claro y oscuro) | ✅ Swagger: 7 grupos, 32 endpoints, ningún botón «Try it out». Con todo desplegado, el iframe mide lo mismo que su contenido (2715 px): no recorta ni deja barra propia. Sigue al botón de tema (`dark-mode` 0 → 1). Bocetos: 16 imágenes con visor, que abre. Arquitectura: los diagramas mermaid se dibujan. Búsqueda (Ctrl+K): 44 resultados para «render». **0 errores de consola** en 8 páginas, en claro y en oscuro |
| Aspecto | ✅ Capturas de Inicio, Arquitectura y API REST con el aspecto de Material (`classic`) |
| `uv run ruff check .`, `uv run ruff format --check .` | ✅ All checks passed; 228 archivos ya formateados |
| `uv run pytest` | ✅ 388 passed en 102,32 s |
| `uvx pre-commit run --all-files` | ✅ Todos los hooks pasan, también `check-yaml` ya sin `--unsafe` |
| CI de la PR #94 | ✅ Lint y tests (50 s), gitleaks de todo el historial (6 s), Docker y extremo a extremo (4 min 12 s), construcción de la documentación (19 s). La publicación en GitHub Pages se omite, como corresponde en una PR |

Limitación conocida, anotada como B-129: el cuadro de búsqueda nuevo de Zensical 0.1.5 trae algunos
textos fijos en inglés («Search», «44 results», «No results», «Loading search…»). No usa las
traducciones del tema, así que no se pueden configurar.

## 5. Estado final

✅ Cerrado — rama `feat/paso-57`, PR [#94](https://github.com/SergioVelmay/InteriorAI/pull/94)
revisada y mergeada por el usuario (2026-12-08, commit `f320679`). Tras el merge, la web publicada
en GitHub Pages sirve el Swagger nuevo (`referencia/swagger.html`, 200) y, comprobado con Edge,
muestra los 32 endpoints con el iframe a la altura de su contenido.

## 6. Pendiente / futuro

- B-129: textos de la búsqueda en inglés hasta que Zensical los traduzca (revisar con cada
  actualización).
- B-128: la web en español e inglés (Paso 58).
