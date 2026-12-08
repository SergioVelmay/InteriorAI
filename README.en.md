# InteriorAI

[Español](README.md) · **English**

[![CI](https://github.com/SergioVelmay/InteriorAI/actions/workflows/ci.yml/badge.svg)](https://github.com/SergioVelmay/InteriorAI/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)

AI-assisted interior design studio with **human supervision at every stage**
(Human-in-the-Loop). From your references (views of the room, SketchUp screenshots, floor plans,
furniture and inspiration) it generates sketches, a faithful composition and a realistic photograph
of each room. **Nothing moves forward without your choice**, and every action with a cost shows it
beforehand.

Built with FastAPI, Gradio and Azure AI Foundry. Version **4.2.0** ([CHANGELOG](CHANGELOG.md), in
Spanish).

📖 **Documentation:** <https://sergiovelmay.github.io/InteriorAI/en/> (installation, configuration,
user manual and technical reference).

## How it works

```mermaid
flowchart LR
    R[References<br/>recipe and sheet<br/>REFERENCE_ANALYST] -->|what you check| B[Sketches<br/>FAST_DRAFT_MAKER]
    B -->|you pick one| A{{Optional audit<br/>GEOMETRY_AUDITOR}}
    B -->|you pick one| C[Composition<br/>COMPOSITION_BUILDER]
    A -.->|corrections| C
    C -.->|touch-up with a mask| C
    C -->|you pick one| F[Final render<br/>REALISTIC_RENDERER]
    F -.->|another version or global changes| F
```

1. **References:** you upload each image with your notes ("keep the sofa", "with these
   measurements"…) and the AI analyzes it right away: a **recipe** with what is useful in the image
   in 12 groups (objects, colors, materials, perspective, geometry, lighting…), with measurements
   and their source. In the **reference sheet** you check what you want to use; only what is
   checked counts.
2. **Sketches:** quick explorations based on the active references (the one that sets the
   perspective is the base image). You pick one.
3. **Composition:** turns the sketch into a faithful image, helped by an optional **audit**
   against the perspective and geometry references (and your observations) and by **touch-ups with
   a mask**: you paint an area and describe the change. You pick one.
4. **Final render:** the realistic photograph, with global changes in free text (night, lighting,
   mood, people), aspect ratio and resolution up to 4 MP, and «otra versión» (*another version*)
   with the same prompt.
5. **Automatic prompts:** for each generation, the PROMPT_ARCHITECT writes the prompt from the
   actual inputs and explains what it has understood and its doubts.
6. **AI costs:** every call is logged with its cost; the «Costes IA» (*AI Costs*) tab shows the
   spending by role, day and project, and each image shows how much it cost to get to it.

### Walkthrough

A real case, from start to finish: customizing a kitchen open to the living room. Each screenshot
is a full tab, with its sections expanded.

<details>
<summary><strong>«Proyectos»</strong> (<em>Projects</em>): gallery, summary with spending by role and AI calls</summary>

![Proyectos tab](docs/img/01-proyectos.jpg)
</details>

<details>
<summary><strong>«Referencias»</strong> (<em>References</em>): the image, your notes and the reference sheet with what is used</summary>

![Referencias tab](docs/img/02-referencias.jpg)
</details>

<details>
<summary><strong>«Bocetos»</strong> (<em>Sketches</em>): what is sent, the variants and the chosen sketch with its prompt</summary>

![Bocetos tab](docs/img/03-bocetos.jpg)
</details>

<details>
<summary><strong>«Composición»</strong> (<em>Composition</em>): sketch audit, touch-up with a mask and the chosen composition</summary>

![Composición tab: audit and touch-up](docs/img/04-A-composicion.jpg)

![Composición tab: creating the composition and the chosen one](docs/img/04-B-composicion.jpg)
</details>

<details>
<summary><strong>«Render Final»</strong> (<em>Final Render</em>): the realistic photograph and what it cost to get to it</summary>

![Render Final tab](docs/img/05-render-final.jpg)
</details>

<details>
<summary><strong>«Costes IA»</strong> (<em>AI Costs</em>): spending by role, day and project, call log and prices</summary>

![Costes IA tab](docs/img/06-costes.jpg)
</details>

### AI roles

The code never uses model names: each task is a **role** and its deployment is configured in
`.env` (`DEPLOYMENT_ROLE_*`), along with its reasoning effort (`<ROL>_REASONING_EFFORT`).

| Role | Task |
|------|------|
| `REFERENCE_ANALYST` | Recipe for each reference (once per image) |
| `PROMPT_ARCHITECT` | Prompt for each generation, with what it has understood and its doubts |
| `FAST_DRAFT_MAKER` | Batches of sketches based on the active references |
| `COMPOSITION_BUILDER` | Faithful composition and touch-ups with a mask (the only one with a mask) |
| `REALISTIC_RENDERER` | Realistic photograph and global changes, without a mask |
| `GEOMETRY_AUDITOR` | Audit of the sketch against the references of the space |

### Approximate costs

Estimated with the list prices in `config/pricing.yaml` and rounded up to the cent, as the
application shows them: the amount billed in Azure Cost Management comes in lower. Measured in the
real tests of 4.0.0:

| Action | Approximate cost |
|--------|------------------|
| Recipe for a reference | €0.03-0.07 |
| Automatic prompt for a generation | €0.01 |
| 4 sketches at medium quality (3-6 input images) | €0.20-0.25 |
| Composition or touch-up (4-6 input images) | €0.06-0.08 |
| Final render at 4 MP | €0.09 from a composition; €0.11 from another render |
| Sketch audit | €0.14-0.27 (`medium` reasoning) |

In the sketch models, the input images weigh more than the generated ones. In `azure` mode,
actions over €0.20 ask for a second confirmation click next to the button.

## Architecture

```mermaid
flowchart LR
    U[Browser] -->|127.0.0.1:7860| F[Frontend<br/>Gradio]
    F -->|REST API| B[Backend<br/>FastAPI]
    B -->|by role| AZ[Azure AI Foundry]
    B -->|sole writer| D[(data/<br/>studio_shared_data)]
    F -.->|read-only| D
```

- **Backend** (FastAPI, async): the only way to write to `data/` (atomic JSON and a lock per
  project) and the only way to the AI (`FoundryClient`, with cost telemetry). `mock` mode without
  credentials.
- **Frontend** (Gradio, dark theme): no credentials; it reads the images from the volume as
  read-only and writes through the API.
- **Data:** one folder per project (`metadatos.json`, references, render history and telemetry in
  `costes_telemetria.jsonl`). Deletion is soft: it moves to `data/.papelera/`.

More technical detail in [AGENTS.md](AGENTS.md) (in Spanish) and [docs/agent/](docs/agent/) (in
Spanish); the history of the project, step by step, in [docs/pasos/](docs/pasos/README.md) (in
Spanish).

## Getting started

Requirements: Docker Desktop (or Docker Engine + Compose v2).

```bash
git clone https://github.com/SergioVelmay/InteriorAI.git && cd InteriorAI
cp .env.example .env      # works as is in mock mode (no cost, no credentials)
mkdir -p data             # your projects; never pushed to git
docker compose up --build -d
```

| Service | URL |
|---------|-----|
| Interface | http://127.0.0.1:7860 |
| API (Swagger) | http://127.0.0.1:8000/docs |

To use Azure, fill in the endpoint, the key and the deployment for each role in `.env` and set
`AI_PROVIDER_MODE=azure`; then run `docker compose up -d backend`. On Linux, if your user is not
1000, adjust `APP_UID`/`APP_GID` (`id -u`, `id -g`).

**Upgrading from 2.x:** 3.0.0 renames the roles and their `.env` variables
(`DEPLOYMENT_ROLE_*`, `*_REASONING_EFFORT`, `GEOMETRY_AUDITOR_TIMEOUT_S`). Rename them according to
this table; if any still has its old name, the application warns at startup and does not use it:

| Before (up to 2.0.0) | From 3.0.0 on |
|----------------------|---------------|
| `PROMPT_ENGINEER` | `PROMPT_ARCHITECT` |
| `FAST_DRAFT` | `FAST_DRAFT_MAKER` |
| `STRUCTURAL_COMPOSER` | `COMPOSITION_BUILDER` |
| `PHOTOREALISTIC_RENDERER` | `REALISTIC_RENDERER` |
| `GEOMETRIC_AUDITOR` | `GEOMETRY_AUDITOR` |
| `REFERENCE_ANALYST` | (unchanged) |

**Upgrading from 4.0.0:** no changes to the `.env` and no migration; discards use a new status
(`descartado`) that 4.0.0 does not read. **Upgrading from 3.x:** the data is migrated automatically
to the v3 schema at startup (each project keeps a copy in `metadatos.v2.json`). The v1 images stay
in their galleries as standalone images, without their brief. `PROMPT_ARCHITECT_TIMEOUT_S` is new
and optional (300 s by default). **Upgrading from 1.0.0:** upgrade to 3.0.0 first (4.0.0 no longer
reads that data).

The containers run without privileges, with a read-only file system, no capabilities and with
memory and CPU limits; the ports only listen on `127.0.0.1`.

### Maintenance

```bash
docker compose exec backend python -m app.storage listar
docker compose exec backend python -m app.storage papelera listar
docker compose exec backend python -m app.storage papelera restaurar <entrada>
docker compose exec backend python -m app.storage papelera vaciar --dias 30   # asks for confirmation
```

## Development

Requirements: [uv](https://docs.astral.sh/uv/) (it installs Python 3.11).

```bash
uv sync
uvx pre-commit install    # gitleaks, blocking of .env and data/, ruff
uv run pytest             # tests (mock mode)
uv run ruff check . && uv run ruff format --check .
```

End-to-end tests with the app running in mock mode (they create «E2E …» projects and move them to
the trash when they finish):

```bash
postman collection run postman/interiorai.postman_collection.json \
  -e postman/local.postman_environment.json --working-dir postman
uv run --group e2e playwright install chromium   # once
uv run --group e2e pytest e2e                    # or --browser-channel msedge
```

On every Pull Request, the CI (GitHub Actions) runs lint, tests, gitleaks over the whole history,
the image builds, the Postman collection (with newman) and the Playwright tests, always in mock
mode and without secrets. `main` only accepts changes through a Pull Request with the CI green.

## Contributing

Bug reports, ideas and Pull Requests are welcome: read the [contributing
guide](CONTRIBUTING.en.md) and the [code of conduct](CODE_OF_CONDUCT.md) (in Spanish).

## Security

Public repository: secrets only live in `.env` (never versioned). How to report a vulnerability:
[SECURITY.en.md](SECURITY.en.md).

## License

[MIT](LICENSE) © 2026 Sergio Velasco
