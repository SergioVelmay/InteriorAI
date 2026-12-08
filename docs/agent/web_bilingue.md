# La web en español e inglés (Paso 58)

La web pública se publica en dos idiomas con Zensical, que solo admite uno por construcción:

| Idioma | Configuración | Páginas | Se publica en |
|--------|---------------|---------|---------------|
| Español (el original) | `mkdocs.yml` | `docs/` (sin `agent/`, `pasos/` ni `en/`) | `/InteriorAI/` |
| Inglés | `mkdocs.en.yml` (hereda de `mkdocs.yml` con `INHERIT`) | `docs/en/` | `/InteriorAI/en/` |

- **Mismas rutas en los dos idiomas** (`docs/manual/bocetos.md` ↔ `docs/en/manual/bocetos.md`): el
  selector de idioma de la cabecera consulta el `sitemap.xml` del otro idioma y solo conserva la
  página si existe con la misma ruta. No se traducen los nombres de archivo.
- **Lo que no es texto se guarda una vez**, en `docs/`: capturas (`img/`, `manual/img/`), estilos,
  `javascripts/`, `referencia/openapi.json` y `referencia/swagger.html`. `tools/web.py` lo copia a
  `docs/en/` antes de construir; esas copias están en `.gitignore`. Si añades una carpeta o un
  archivo común, añádelo a `SHARED` en `tools/web.py`.
- `uv run --group docs python tools/web.py build` construye los dos idiomas como la CI;
  `... serve` los sirve juntos en `http://127.0.0.1:8000/InteriorAI/`.
- `tools/tests/test_web_i18n.py` comprueba que los dos idiomas tienen las mismas páginas, el mismo
  menú y que no falta ninguna imagen.
- En la raíz, `README.en.md`, `CONTRIBUTING.en.md` y `SECURITY.en.md` acompañan a sus originales.

**Regla:** todo cambio en una página de la web o en esos tres archivos se hace **en los dos
idiomas en el mismo cambio**. La bitácora (`docs/pasos/`), `docs/agent/` y el `CHANGELOG.md` solo
están en español.

## Cómo se traduce

- Inglés de Estados Unidos, claro y directo, con el mismo tono que el original. Se traduce todo el
  texto: títulos, tablas, pies de figura, textos alternativos de las imágenes, títulos de los avisos
  (`!!! warning "On Windows"`) y las etiquetas de los diagramas mermaid.
- **La interfaz de la aplicación está solo en español.** Sus textos (pestañas, botones, casillas,
  mensajes) se citan **en español, entre comillas angulares, seguidos de la traducción en cursiva
  entre paréntesis** la primera vez que salen en cada página: «Generar bocetos» (*Generate
  sketches*). Las siguientes veces basta con el texto en español entre comillas. Las capturas son
  las mismas.
- Los nombres de los proyectos de ejemplo se dejan en español; la primera vez, con la traducción:
  «Cocina Abierta para Manual de Usuario» (*Open Kitchen for the User Manual*).
- No se traducen: código, comandos, rutas, nombres de archivo, variables de entorno, valores de
  configuración, identificadores, roles (`PROMPT_ARCHITECT`…), URLs ni lo que la aplicación imprime
  literalmente. Los comentarios dentro de los bloques de código sí se traducen.
- Cifras al estilo inglés: `0,20 €` → `€0.20`, `1,5 MB` → `1.5 MB`, `92 %` → `92%`. Las fechas
  ISO (`2026-11-08`) se quedan igual.
- Los enlaces a otras páginas de la web se dejan con la misma ruta. Si llevan anclaje (`#...`), se
  cambia al del título traducido (en minúsculas, espacios a guiones, sin signos). Los enlaces a
  `README.md`, `CONTRIBUTING.md` y `SECURITY.md` del repositorio apuntan a sus versiones `.en.md`;
  el resto de enlaces al repositorio se dejan igual.
- La estructura no cambia: mismas secciones, en el mismo orden, mismas imágenes y mismos bloques
  `<div class="grid" markdown>` / `<figure markdown="span">`.

## Glosario

| Español | Inglés |
|---------|--------|
| boceto / bocetos | sketch / sketches |
| composición | composition |
| render final | final render |
| referencia / referencias | reference / references |
| ficha (de una referencia) | reference sheet |
| receta (de una referencia) | recipe |
| notas (al subir una referencia) | notes |
| indicaciones (al generar) | instructions |
| retoque / retocar (con máscara) | touch-up / touch up (with a mask) |
| máscara | mask |
| auditoría (geométrica) | (geometry) audit |
| esquema 3D (de SketchUp) | 3D schematic (from SketchUp) |
| superponer / superposición | overlay |
| fidelidad (al esquema 3D) | fidelity (to the 3D schematic) |
| encuadre / desplazamiento | framing / offset |
| tanda | batch |
| candidata(s) | candidate(s) |
| seleccionar / seleccionado | select / selected |
| descartar / descartados / recuperar | discard / discarded / restore |
| papelera | trash |
| portada (del proyecto) | cover (image) |
| otra versión | another version |
| panorámica | panoramic |
| apoyos (imágenes de apoyo) | supporting images |
| Costes IA / llamadas | AI costs / calls |
| simulación (modo `mock`) | simulation (`mock` mode) |
| interiorista | interior designer |
| supervisión humana / aprobación | human supervision / approval |
| pestaña | tab |
| desplegable / casilla | dropdown / checkbox |
