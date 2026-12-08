# Testing and CI

All tests run in **simulation mode**: they need no credentials and generate no cost.

## Unit and integration tests

```bash
uv run pytest
```

| Folder | What it tests |
|--------|---------------|
| `shared/tests/` | Configuration, roles, models and common rules |
| `backend/tests/` | End-to-end API with a spy AI client, storage, migrations, trash, telemetry, prices, Azure clients (with a simulated transport) and prompts |
| `frontend/tests/` | Views, tabs and the API client, without opening the browser |

## API: Postman collection

With the application running in simulation mode:

```bash
postman collection run postman/interiorai.postman_collection.json \
  -e postman/local.postman_environment.json --working-dir postman
```

It goes through the complete API workflow: projects, references, reference sheets, sketches,
composition, audit, touch-up, final render, costs and trash.

## Interface: Playwright

With the application running in simulation mode:

```bash
uv run --group e2e playwright install chromium   # once
uv run --group e2e pytest e2e                    # or --browser-channel msedge
```

They create «E2E …» projects and move them to the trash when they finish. They refuse to run if
the backend is not in simulation mode.

## Checks before each commit

`uvx pre-commit install` enables these checks:

| Check | Purpose |
|-------|---------|
| gitleaks | Make sure no secret slips through |
| Block `.env` and `data/` | Make sure the local configuration and the user's data are never pushed |
| ruff (lint and format) | Style and common errors |
| Large files (> 1 MB), conflicts, YAML, TOML, JSON, private keys, line endings | Repository hygiene |

## Continuous integration

GitHub Actions ([`.github/workflows/`](https://github.com/SergioVelmay/InteriorAI/tree/main/.github/workflows))
on every Pull Request and on `main`:

| Job | What it does |
|-----|--------------|
| Lint and tests | `ruff check`, `ruff format --check` and `pytest` |
| gitleaks (whole history) | Looks for secrets in every commit |
| Docker and end to end | Builds the images, starts the application in simulation, runs the Postman collection (newman) and the Playwright tests |
| Documentation | Builds this website in strict mode and, on `main`, publishes it on GitHub Pages |

`main` is protected: it only accepts changes through Pull Requests, with the first three jobs
green and the branch up to date. Dependabot proposes updates for Python, GitHub Actions and the
Docker images; actions are pinned by their SHA.
