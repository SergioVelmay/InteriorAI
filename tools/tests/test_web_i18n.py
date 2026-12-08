"""La web en español e inglés (Paso 58): los dos idiomas deben ir a la par.

Las páginas inglesas viven en docs/en/ con las mismas rutas que las españolas (el selector de
idioma solo conserva la página si existe con la misma ruta) y lo que no es texto se copia de
docs/ al construir (tools/web.py). Estas pruebas no construyen la web: eso lo hace la CI con
`tools/web.py build`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
DOCS_EN = DOCS / "en"
NOT_WEB = ("agent", "pasos", "en")  # fuera de la web española (mkdocs.yml, exclude_docs)

sys.path.insert(0, str(ROOT / "tools"))
import web  # noqa: E402

# Enlaces e imágenes Markdown relativos (sin esquema ni anclaje puro): ](destino) o ](destino#x)
LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s#]+)(?:#[^)\s]*)?\)")
HTML_SRC = re.compile(r"""\b(?:src|href)="(?!https?://|#)([^"#]+)""")


def _pages(root: Path, skip: tuple[str, ...] = ()) -> set[str]:
    return {
        path.relative_to(root).as_posix()
        for path in root.rglob("*.md")
        if path.relative_to(root).parts[0] not in skip
    }


def _nav_files(nav: list) -> list[str]:
    files: list[str] = []
    for item in nav:
        value = next(iter(item.values())) if isinstance(item, dict) else item
        files.extend(_nav_files(value) if isinstance(value, list) else [value])
    return files


def _config(name: str) -> dict:
    return yaml.safe_load((ROOT / name).read_text(encoding="utf-8"))


def test_same_pages_in_both_languages() -> None:
    spanish, english = _pages(DOCS, NOT_WEB), _pages(DOCS_EN)
    assert spanish == english, (
        f"Solo en español: {sorted(spanish - english)}; solo en inglés: {sorted(english - spanish)}"
    )


def test_same_menu_in_both_languages() -> None:
    spanish = _nav_files(_config("mkdocs.yml")["nav"])
    english = _nav_files(_config("mkdocs.en.yml")["nav"])
    assert spanish == english
    assert set(spanish) == _pages(DOCS, NOT_WEB)


def test_english_config_inherits_and_switches_language() -> None:
    english = _config("mkdocs.en.yml")
    assert english["INHERIT"] == "mkdocs.yml"
    assert english["docs_dir"] == "docs/en"
    assert english["site_dir"] == "site/en"
    assert english["theme"]["language"] == "en"
    alternate = {
        entry["lang"]: entry["link"] for entry in _config("mkdocs.yml")["extra"]["alternate"]
    }
    assert alternate == {"es": "/InteriorAI/", "en": "/InteriorAI/en/"}


@pytest.mark.parametrize("page", sorted(_pages(DOCS_EN)))
def test_english_links_and_images_exist(page: str) -> None:
    """Cada destino relativo existe: una página inglesa o algo común que se copia de docs/."""
    text = (DOCS_EN / page).read_text(encoding="utf-8")
    shared = tuple(web.SHARED)
    missing = []
    for target in LINK.findall(text) + HTML_SRC.findall(text):
        resolved = ((DOCS_EN / page).parent / target).resolve()
        if not resolved.is_relative_to(DOCS_EN.resolve()):
            missing.append(target)  # fuera de la web: debe ser un enlace absoluto
            continue
        relative = resolved.relative_to(DOCS_EN.resolve()).as_posix()
        if (DOCS_EN / relative).exists() and relative.endswith(".md"):
            continue
        if relative.startswith(shared) and (DOCS / relative).exists():
            continue
        missing.append(target)
    assert not missing, f"{page}: enlaces sin destino {missing}"


@pytest.mark.parametrize("name", ["README", "CONTRIBUTING", "SECURITY"])
def test_root_documents_in_both_languages(name: str) -> None:
    spanish = (ROOT / f"{name}.md").read_text(encoding="utf-8")
    english = (ROOT / f"{name}.en.md").read_text(encoding="utf-8")
    assert f"[English]({name}.en.md)" in spanish
    assert f"[Español]({name}.md)" in english


def test_shared_assets_exist() -> None:
    for relative in web.SHARED:
        assert (DOCS / relative).exists(), relative
