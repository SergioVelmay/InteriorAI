"""Web pública en español e inglés (Paso 58).

    uv run --group docs python tools/web.py build   # los dos idiomas en site/, como la CI
    uv run --group docs python tools/web.py serve   # y además los sirve en el puerto 8000

En Zensical cada construcción tiene un solo idioma: el español sale de mkdocs.yml (docs/ → site/)
y el inglés de mkdocs.en.yml (docs/en/ → site/en/). Las dos webs tienen las mismas rutas, así que
el selector de idioma conserva la página. Lo que no es texto (capturas, estilos, el script y el
Swagger con su openapi.json) se guarda una sola vez en docs/ y se copia a docs/en/ antes de
construir; esas copias no se versionan (.gitignore).
"""

from __future__ import annotations

import argparse
import contextlib
import functools
import http.server
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DOCS_EN = DOCS / "en"
SITE = ROOT / "site"
BASE_PATH = "/InteriorAI/"  # la ruta de GitHub Pages (site_url)

# Lo que comparten los dos idiomas, relativo a docs/ (carpetas enteras o archivos sueltos).
SHARED = (
    "img",
    "manual/img",
    "javascripts",
    "stylesheets",
    "referencia/openapi.json",
    "referencia/swagger.html",
)


def sync_shared() -> None:
    """Copia a docs/en/ lo que comparten los dos idiomas, reemplazando la copia anterior."""
    for relative in SHARED:
        source, target = DOCS / relative, DOCS_EN / relative
        if source.is_dir():
            shutil.rmtree(target, ignore_errors=True)
            shutil.copytree(source, target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)


def build() -> None:
    sync_shared()
    shutil.rmtree(SITE, ignore_errors=True)
    for config in ("mkdocs.yml", "mkdocs.en.yml"):  # el inglés después: va dentro de site/
        print(f"== {config}", flush=True)
        subprocess.run(  # noqa: S603 - argumentos fijos, sin shell
            [sys.executable, "-m", "zensical", "build", "--strict", "-f", config],
            cwd=ROOT,
            check=True,
        )


class _Handler(http.server.SimpleHTTPRequestHandler):
    """Sirve site/ bajo /InteriorAI/, como GitHub Pages."""

    def translate_path(self, path: str) -> str:
        if path.startswith(BASE_PATH):
            path = "/" + path[len(BASE_PATH) :]
        elif path.rstrip("/") == BASE_PATH.rstrip("/"):
            path = "/"
        return super().translate_path(path)


def serve(port: int) -> None:
    build()
    handler = functools.partial(_Handler, directory=str(SITE))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Web en http://127.0.0.1:{port}{BASE_PATH} (Ctrl+C para parar)", flush=True)
        with contextlib.suppress(KeyboardInterrupt):
            server.serve_forever()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build", help="construir los dos idiomas en site/")
    serve_parser = commands.add_parser("serve", help="construir y servir en local")
    serve_parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.command == "build":
        build()
    else:
        serve(args.port)


if __name__ == "__main__":
    main()
