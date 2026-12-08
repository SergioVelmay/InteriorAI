# REST API

The backend exposes a REST API at `/api/v1` (plus `GET /health` without the prefix). It is the
one the interface uses and the one you can use to integrate InteriorAI or automate tasks.

!!! tip "Try it on your machine"
    With the application running, the interactive Swagger ("Try it out") is at
    <http://127.0.0.1:8000/docs>. The one on this page is for reference only: the website has no
    backend to call.

## Conventions

| Topic | Convention |
|-------|------------|
| Paths and fields | In English (`/projects/{project_id}/renders/drafts`); enum values and texts, in Spanish (`"boceto"`, `"seleccionado"`) |
| Identifiers | UUIDs in every path (protects against malicious paths) |
| Errors | Always `{"detail": "<message in Spanish>"}`, with the status code from the table below |
| `X-Request-ID` | Every response carries it (if you send a valid one, it is kept). It links the request to its AI calls in the telemetry |
| Cost | Responses from endpoints that call the AI include `cost_eur` (estimated cost of that request) and `request_id` |
| Uploads | Multipart (`file`) or Base64 (`/base64`). The type is detected from the content (PNG, JPEG or WebP), with a size limit (`MAX_UPLOAD_MB`) and an 80 MP limit. A file already in the project returns 409 (unless `?allow_duplicate=true`) |
| Deletion | Soft: projects and images are moved to the trash |

### Error codes

| Code | When |
|------|------|
| 400 | Operation not supported by the AI role (e.g. a mask on the renderer) |
| 404 | Project, image or render does not exist |
| 409 | Transition not allowed (e.g. generating the composition from a sketch that is not selected) or duplicate file |
| 413 | Request or image too large |
| 415 | File that is not a supported image or is corrupted |
| 422 | Request validation, or input not valid for the stage; content blocked by the Azure filter |
| 429 | Azure quota exhausted (after retrying) |
| 500 | Corrupted data in `data/` (the details, only in the log) |
| 502 | Azure error or AI response that does not match the schema |
| 504 | AI timeout (never retried) |

## Endpoints by group

=== "Projects and assets"

    | Method | Path | Use |
    |--------|------|-----|
    | `GET` | `/health` | Status: version, AI mode and whether `data/` is writable (503 if not) |
    | `GET` · `POST` | `/api/v1/projects` | List (most recent first) · create |
    | `GET` · `PATCH` · `DELETE` | `/api/v1/projects/{project_id}` | Get · edit name and description · move to the trash |
    | `POST` | `/api/v1/projects/{project_id}/assets/{kind}` | Upload a reference (`kind=referencia`) |
    | `POST` | `/api/v1/projects/{project_id}/assets/{kind}/base64` | Upload in Base64 |
    | `GET` | `/api/v1/projects/{project_id}/assets` | List (`?kind=`) |
    | `GET` · `PATCH` · `DELETE` | `/api/v1/projects/{project_id}/assets/{asset_id}` | Get · edit its notes · move to the trash |
    | `GET` | `/api/v1/projects/{project_id}/assets/{asset_id}/content` | Download the image |
    | `GET` | `/api/v1/asset-kinds` | Supported image kinds |

=== "References"

    | Method | Path | Use |
    |--------|------|-----|
    | `POST` | `/api/v1/projects/{project_id}/assets/{asset_id}/analyze` | Recipe of a reference with its notes (on upload, or again with other notes) |
    | `POST` | `/api/v1/projects/{project_id}/references/index` | Analyze in bulk the references without a recipe (`force` for all of them) |
    | `PUT` | `/api/v1/projects/{project_id}/assets/{asset_id}/sheet` | Save the reference sheet: the checked elements (`"grupo:índice"`); empty = discarded |

=== "Renders"

    | Method | Path | Use |
    |--------|------|-----|
    | `POST` | `/api/v1/projects/{project_id}/renders/drafts` | Sketches (1-8 variants) from the active references |
    | `POST` | `/api/v1/projects/{project_id}/renders/compositions` | Composition from the selected sketch or the current composition (`source`), optionally with the audit (`use_audit`) |
    | `POST` | `/api/v1/projects/{project_id}/renders/final` | Final render from the selected composition or the current final render; `variant_of` repeats one («Otra versión», *Another version*) |
    | `GET` | `/api/v1/projects/{project_id}/renders` | History (`?stage=boceto\|composicion\|render_final`) |
    | `POST` | `/api/v1/projects/{project_id}/renders/{render_id}/select` | Select (the stage's previous one is no longer selected) |
    | `POST` | `/api/v1/projects/{project_id}/renders/{render_id}/discard` | Discard a candidate (not the selected one: 409) |
    | `POST` | `/api/v1/projects/{project_id}/renders/{render_id}/restore` | Restore a discarded one |
    | `POST` | `/api/v1/projects/{project_id}/renders/{render_id}/audit` | Audit against the references of the space, with remarks |
    | `POST` | `/api/v1/projects/{project_id}/renders/{render_id}/inpaint` | Touch up an area of a composition (mask + instruction) |
    | `GET` | `/api/v1/projects/{project_id}/renders/{render_id}/inpaint/{file}` | Mask of a touch-up |

=== "Costs"

    | Method | Path | Use |
    |--------|------|-----|
    | `GET` | `/api/v1/projects/{project_id}/costs` | Project spending: totals and breakdowns by role, day and deployment, and the latest calls |
    | `GET` | `/api/v1/costs` | The same for all projects |
    | `GET` | `/api/v1/costs/alerts` | Actual spending against the alert thresholds |
    | `GET` | `/api/v1/projects/{project_id}/renders/{render_id}/cost` | Accumulated cost of the chain that leads to an image |
    | `GET` | `/api/v1/pricing` | Current price table |

## Example: from a project to the sketches

```bash
API=http://127.0.0.1:8000/api/v1

# 1. Create the project
curl -s -X POST $API/projects -H "Content-Type: application/json" \
  -d '{"name": "Salón", "description": "Bright Nordic-style living room"}'

# 2. Upload a reference and analyze it (costs money in azure mode)
curl -s -X POST $API/projects/<id>/assets/referencia -F "file=@vista.png"
curl -s -X POST $API/projects/<id>/assets/<asset_id>/analyze \
  -H "Content-Type: application/json" -d '{"notes": "Keep the point of view"}'

# 3. Generate 4 sketches at medium quality
curl -s -X POST $API/projects/<id>/renders/drafts \
  -H "Content-Type: application/json" -d '{"n": 4, "quality": "medium"}'
```

!!! warning "On Windows"
    In Git Bash, `curl -d` with accented characters may send the text with the wrong encoding:
    use the Swagger, Postman or a script.

The repository's Postman collection
([`postman/`](https://github.com/SergioVelmay/InteriorAI/tree/main/postman)) walks through the
API's full flow.

## Swagger

Full OpenAPI schema, with all the request and response models
([download `openapi.json`](openapi.json)). Its descriptions are in Spanish, as they come from the
code.

<iframe id="iai-swagger" src="swagger.html" title="InteriorAI API Swagger"></iframe>
