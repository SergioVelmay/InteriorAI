# Architecture

## Containers

```mermaid
flowchart LR
    U[Browser] -->|127.0.0.1:7860| F[Frontend<br/>Gradio]
    F -->|REST API /api/v1| B[Backend<br/>FastAPI]
    B -->|by role| AZ[Azure AI Foundry]
    B -->|sole writer| D[(data/)]
    F -.->|read-only| D
```

| Container | Technology | Responsibility |
|-----------|------------|----------------|
| `backend` | Python 3.11, FastAPI (async) | REST API, storage, AI calls, cost telemetry. The only one with credentials and the only one that writes to `data/` |
| `frontend` | Python 3.11, Gradio 6 | Spanish-language web interface with a dark theme. No credentials; reads the images in `data/` as read-only and writes through the API |
| `data-init` | The backend image, with no network | Gives ownership of `data/` to the containers' user (`APP_UID`) and exits; the backend starts afterwards |

All three share the `studio_shared_data` volume, mounted at `./data`. Ports are only published on
`127.0.0.1`.

## The journey of a generation

This is how, for example, «Generar bocetos» (*Generate sketches*) works:

```mermaid
sequenceDiagram
    participant Usuario as User
    participant UI as Gradio interface
    participant API as FastAPI API
    participant PA as PROMPT_ARCHITECT
    participant IM as Image model
    participant D as Data
    Usuario->>UI: Clicks «Generar bocetos» (Generate sketches)
    UI->>UI: Cost estimate (and confirmation if high)
    UI->>API: POST /renders/drafts
    API->>D: Reads the project and the reference sheets
    API->>PA: Context + images (what to take and not take from each)
    PA-->>API: Prompt, what it understood and open questions
    API->>IM: Base image + supporting images + prompt
    IM-->>API: Variants
    API->>D: Saves images, traceability and telemetry (atomic write)
    API-->>UI: Renders + estimated actual cost
    UI-->>Usuario: Gallery (the user picks one)
```

1. The interface shows an **estimate** before you click and, in Azure mode, asks for a second
   click if it exceeds €0.20.
2. The backend gathers the **actual inputs**: the base image (the reference with the perspective
   checked), up to 12 supporting images (those of the space first) and what is checked in each
   reference sheet.
3. The **PROMPT_ARCHITECT** writes the prompt for that generation, with the history of the
   starting image and the stage's previous generations, and returns what it understood and its
   open questions.
4. The **image model** of the stage's role generates the variants.
5. Everything is saved with traceability: inputs, prompt, system prompt version, cost and the
   request (`X-Request-ID`) that triggered it. No image is left selected: **the user chooses**.

## Design principles

| Principle | How it is enforced |
|-----------|--------------------|
| **Human supervision** | State transitions (selecting an image) only happen through a user action (`app/hitl/`). Each stage requires the image selected in the previous one |
| **Single path to the AI** | Every call goes through `FoundryClient`, wrapped in a telemetry client that records tokens, images, latency and estimated cost |
| **Roles, not models** | The code only knows roles (`PROMPT_ARCHITECT`, `FAST_DRAFT_MAKER`…); the deployment for each one is in the `.env` |
| **Single writer to `data/`** | Only the backend writes, with atomic writes (temp file + `fsync` + `os.replace`) under a per-project lock |
| **No cost surprises** | An estimate before every action, confirmation above €0.20, spending alerts, and a timeout is never retried (it may have been billed) |
| **Works without credentials** | Full `mock` mode: the tests, the CI and the end-to-end tests do not call Azure |
| **Least privilege** | Unprivileged user (uid 1000), read-only file system, no capabilities, memory and CPU limits |
| **No made-up measurements** | Whatever is not on record goes to `null`; an estimated measurement is flagged as such; in prompts, standard market measurements are always marked as approximate |

## Code structure

| Path | Contents |
|------|----------|
| `shared/src/shared/` | Shared code: configuration (`settings.py`), roles (`roles.py`), domain models (`models.py`), rules for what each generation receives (`supports.py`) and sizes (`sizes.py`) |
| `backend/app/api/` | Endpoints (`v1/`), dependencies, errors, uploads and middleware |
| `backend/app/storage/` | Project repository, atomic writes, locks, trash, migrations and CLI |
| `backend/app/foundry/` | AI clients: Azure, simulation, types, errors and the real test (`smoke`) |
| `backend/app/pipelines/` | Reference analysis, automatic prompt, image stages, masks, audit and system prompts (`prompts/*.md`) |
| `backend/app/telemetry/` | Telemetry client, prices, cost summaries and cost of a chain |
| `backend/app/hitl/` | State transitions that only the user triggers |
| `frontend/ui/` | Gradio application: tabs, views, theme, API client and estimates |
| `config/pricing.yaml` | Deployment prices (no secrets) |
| `postman/` · `e2e/` | API tests (Postman) and interface tests (Playwright) |
