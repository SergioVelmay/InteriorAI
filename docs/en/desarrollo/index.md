# Development

How to set up the environment, the project's conventions and how changes are integrated.

## Environment

Requirements: [uv](https://docs.astral.sh/uv/) (installs Python 3.11) and, for the interface
tests, Docker.

```bash
git clone https://github.com/SergioVelmay/InteriorAI.git && cd InteriorAI
uv sync                      # workspace: shared, backend and frontend
uvx pre-commit install       # checks before each commit
uv run pytest                # tests (always in simulation mode)
```

The repository is a uv *workspace* with three packages:

| Package | Path | Contents |
|---------|------|----------|
| `interiorai-shared` | `shared/` | Configuration, roles, domain models and common rules |
| `interiorai-backend` | `backend/` | FastAPI API (`app`) |
| `interiorai-frontend` | `frontend/` | Gradio interface (`ui`) |

Separate dependency groups: `dev` (tests and ruff, by default), `e2e` (Playwright) and `docs`
(this website).

### Running without Docker

```bash
# Backend in simulation (http://127.0.0.1:8000/docs)
cd backend && AI_PROVIDER_MODE=mock DATA_DIR=/tmp/interiorai/data \
  PRICING_FILE=../config/pricing.yaml uv run uvicorn --factory app.main:create_app --port 8000

# Interface against that backend (http://127.0.0.1:7860)
cd frontend && BACKEND_URL=http://127.0.0.1:8000 DATA_DIR=/tmp/interiorai/data uv run python -m ui
```

With Docker, `docker compose watch` rebuilds when `backend/`, `frontend/` or `shared/` change.

## Conventions

| Topic | Convention |
|-------|------------|
| Language | Python 3.11 with mandatory type annotations; Pydantic v2 for models and validation |
| Async | End to end in the backend: no blocking I/O in the event loop |
| Style | `ruff` (lint and format), 100-character lines: `uv run ruff check . --fix` and `uv run ruff format .` |
| Human language | Identifiers in English; interface texts, documentation and commit messages in Spanish |
| Tests | Next to each package (`*/tests/`), without `__init__.py` and with file names unique across the whole repository |
| Commits | `tipo: descripción` (`feat`, `fix`, `docs`, `chore`, `test`, `refactor`) |
| Secrets | Only in `.env` (never versioned), read with Pydantic Settings and masked |
| AI | Always by role and through `FoundryClient`; everything must work in `mock` mode |
| Data | Every write to `data/` goes through the project repository (atomic and with locking) |

The complete rules, also intended for AI agents, are in
[`AGENTS.md`](https://github.com/SergioVelmay/InteriorAI/blob/main/AGENTS.md).

## Workflow

1. Each change is a **step** with its own `feat/paso-NN` branch and its document in the
   [step log](https://github.com/SergioVelmay/InteriorAI/tree/main/docs/pasos) (goal,
   decisions, implementation, validation); anything deferred goes to the
   [backlog](https://github.com/SergioVelmay/InteriorAI/blob/main/docs/pasos/BACKLOG.md).
2. Pull Request to `main`, with the [CI](pruebas.md#continuous-integration) green (required) and
   the branch up to date.
3. Review and merge. When publishing a release: CHANGELOG, version in the `pyproject.toml` files,
   tag and Release.

If you change the API, regenerate its schema for this documentation:

```bash
cd backend && uv run python -m app.openapi   # writes docs/referencia/openapi.json
```

A test fails if you forget.

## Documentation

This website is built with [Zensical](https://zensical.org/), the successor to Material for
MkDocs, and is published automatically on GitHub Pages when changes are merged into `main`. It
comes in two languages, each with its own build: Spanish comes from
[`docs/`](https://github.com/SergioVelmay/InteriorAI/tree/main/docs) and `mkdocs.yml`, and English
from `docs/en/` and `mkdocs.en.yml`, which inherits from the former. Pages have the same paths in
both, so the language selector opens the same page. Screenshots, styles and the Swagger are stored
once in `docs/`, and `tools/web.py` copies them to the English site at build time.

```bash
uv run --group docs python tools/web.py build   # both languages, what the CI checks
uv run --group docs python tools/web.py serve   # both languages at http://127.0.0.1:8000/InteriorAI/
uv run --group docs zensical serve              # Spanish only, with live reload while editing
```

Every change to the website is made in both languages: a test checks that they have the same
pages, the same menu and no missing images.

The Swagger in [REST API](../referencia/api.md) is `docs/referencia/swagger.html`, loaded in an
iframe: Swagger UI comes from jsDelivr with a pinned version and its integrity hash.
