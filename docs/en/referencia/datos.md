# Data and storage

Everything InteriorAI creates lives in the `data/` folder on your computer. Only the backend writes
to it. The models are defined with Pydantic in
[`shared/src/shared/models.py`](https://github.com/SergioVelmay/InteriorAI/blob/main/shared/src/shared/models.py)
and reject any unknown field.

## Data model

```mermaid
erDiagram
    PROJECT ||--o{ ASSET : contains
    PROJECT ||--o{ RENDER : contains
    ASSET ||--o| SHEET : "recipe and reference sheet (references)"
    RENDER ||--o| AUTOMATIC_PROMPT : "what the AI understood"
    RENDER ||--o{ AUDIT : "audits"
    RENDER ||--o| TOUCH_UP : "if it is a touch-up"
    RENDER }o--|| RENDER : "starts from (previous stage)"
    RENDER }o--o{ ASSET : "inputs sent"
    PROJECT ||--o{ AI_CALL : "telemetry"
```

| Model | What it is | Main fields |
|-------|------------|-------------|
| `ProjectMetadata` | A project (one space in the house) | `id`, `name`, `description` (the design context), `assets`, `renders`, `schema_version` |
| `Asset` | An image in the project: an uploaded **reference** or a generated **render** | `kind` (`referencia` or `render`), original name, type, size, `sha256`, pixels, `description` (your notes), `sheet` |
| `ReferenceSheet` | The **recipe** of a reference and what you checked in its **reference sheet** | `recipe`, `selected` (`"grupo:índice"`), the notes it was analyzed with, the deployment and the request |
| `ReferenceRecipe` | What is useful in the image, in 12 fixed groups | `summary` and a list of `RecipeElement` per group |
| `RecipeElement` | An "ingredient" | `label`, `detail`, `dimensions_cm`, `dimensions_source` (`nota_usuario`, `cota_imagen`, `estimada` or `ninguna`) |
| `RenderRecord` | A generated image, with all its traceability | `stage`, `status`, `role`, `deployment`, exact `prompt`, `prompt_info`, `prompt_version`, `indications` (what the user wrote), `input_asset_ids`, `parent_render_id`, `size`, `quality`, `cost_eur`, `audits`, `inpaint`, `request_id` |
| `StagePrompt` | What the PROMPT_ARCHITECT wrote | `prompt` (in English), `interpretation` and `open_questions` (in Spanish) |
| `RenderAudit` | An audit of the image | `report` (verdict, score, checks, deviations and corrections), compared references, your remarks, cost |
| `RenderInpaint` | A touch-up with a mask | touched-up image, instruction, mask file and painted fraction |
| `TelemetryRecord` | A call to the AI | role, deployment, operation, status, latency, tokens, images, megapixels, estimated cost, `simulated`, `request_id` |

### The 12 recipe groups

Objects and furniture · Decor, textiles and plants · Colors and palette · Materials, textures and
finishes · Architectural elements (floors, walls, ceilings, doors and windows) · Style and design
references · Lighting · Perspective and point of view · Measurements and geometry of the space ·
Mood and atmosphere · Photography and image treatment · Other.

A reference is **active** if something is checked in its reference sheet; only active ones are
used in the design. The one with the perspective checked is the **base image** for the sketches.

### Stages and statuses

| Stage (`stage`) | Role | Starts from |
|-----------------|------|-------------|
| `boceto` | `FAST_DRAFT_MAKER` | The reference with the perspective and the supporting images |
| `composicion` | `COMPOSITION_BUILDER` | The selected sketch or the selected composition |
| `render_final` | `REALISTIC_RENDERER` | The selected composition or the selected final render |

Each image is `generado`, `seleccionado` or `descartado` (generated, selected or discarded), with
**only one selected per stage**: when you select another one, the previous one goes back to
`generado`. A candidate (not the selected one) can be discarded and restored: it is not deleted,
but it cannot be selected, touched up, audited or repeated until it is restored, and the
`PROMPT_ARCHITECT` does not see it among the previous generations. Only the user changes these
statuses.

## The `data/` folder

```text
data/
├── proyectos.json              # project index (repairs itself on startup)
├── .locks/                     # inter-process locks
├── .papelera/                  # deleted projects and images (recoverable)
└── <project id>/
    ├── metadatos.json          # the full project (ProjectMetadata)
    ├── metadatos.v2.json       # copy taken before the last schema migration
    ├── costes_telemetria.jsonl # one line per AI call
    ├── referencias/            # uploaded images: <id>.<ext>
    └── renders_historico/      # generated images: <id>.png, <id>.json, <id>-mascara.png
```

- Files are saved under their UUID; the original name is only in the metadata.
- Each render has, next to the image, an `<id>.json` file with its traceability, and touch-ups
  also have their mask.
- `proyectos.json` can always be rebuilt from the `metadatos.json` files
  (`python -m app.storage reindexar`).

## Safe writes

- **Atomic:** each JSON is written to a temp file, flushed to disk (`fsync`) and swapped in with
  `os.replace`. A power cut leaves either the old file or the new one, never a half-written one.
- **Per-project lock** (`asyncio.Lock` + `filelock`), always in the order project → index.
- **Telemetry is append-only** (`costes_telemetria.jsonl`): a line cut off at the end by a power
  cut is ignored when reading.
- **When a project is created**, `metadatos.json` is written last: its presence marks the project
  as complete.

## Trash

Deleting a project moves it to `.papelera/<id>-<timestamp>`; deleting an image, to
`.papelera/<id>/<timestamp>-<file>`. Whole projects are restored (an existing one is never
overwritten) and emptying the trash is permanent:

```bash
docker compose exec backend python -m app.storage papelera listar
docker compose exec backend python -m app.storage papelera restaurar <entrada>
docker compose exec backend python -m app.storage papelera vaciar --dias 30
```

## Migrations

When the schema of `metadatos.json` changes, the backend migrates each project **on startup** and
**when restoring it from the trash**, with a copy of the original taken beforehand. It is
repeatable: if it is interrupted, the next startup completes it.

| Schema | Version | Changes |
|--------|---------|---------|
| 3 | 4.0.0 | Drops v1 compatibility: v1 images are left loose, without a brief (copy: `metadatos.v2.json`) |
| 2 | 2.0.0 | References with a recipe and a reference sheet, automatic prompts, one selected image per stage |
| 1 | 1.0.0 | No longer read: upgrade with 3.0.0 first |
