# AI and costs

## Roles instead of models

The code never uses model names: each task is a **role**, and the `.env` maps each role to an
Azure AI Foundry deployment (`DEPLOYMENT_ROLE_*`). Changing models means changing the `.env` (and
its price in `config/pricing.yaml`), without touching the code.

| Role | API type | Task |
|------|----------|------|
| `REFERENCE_ANALYST` | Responses (text with vision) | Recipe of each reference, in 12 groups, with measurements and their source |
| `PROMPT_ARCHITECT` | Responses | Prompt for each generation with its actual inputs; explains what it understood |
| `GEOMETRY_AUDITOR` | Responses with reasoning | Audit of the sketch against the references of the space |
| `FAST_DRAFT_MAKER` | Images (editing) | Sketches in batches |
| `COMPOSITION_BUILDER` | Images (editing with a mask) | Composition and touch-ups; the **only** role with a mask |
| `REALISTIC_RENDERER` | Provider API | Realistic photography: receives only the starting image and the prompt |

| Surface | Path |
|---------|------|
| Responses | `{endpoint}/openai/v1/responses` (structured output with a strict JSON schema) |
| Images | `{endpoint}/openai/v1/images/edits` |
| Renderer provider | `{endpoint}{AZURE_FOUNDRY_RENDERER_PATH}?api-version=preview` (one image per request, up to 4 MP, no mask) |

## The AI client

Every call goes through a `FoundryClient`
([`backend/app/foundry/`](https://github.com/SergioVelmay/InteriorAI/tree/main/backend/app/foundry)):

- **`AzureFoundryClient`** in `azure` mode, **`MockFoundryClient`** in `mock` mode (simulated
  texts and images, approximate tokens, no network).
- Always wrapped in a **telemetry** client that measures latency, tokens (input, cached, output,
  reasoning), images and megapixels, estimates the cost and saves it in the project. Failed calls
  are recorded too.
- Validates that each role only does what it can (e.g. masks only in `COMPOSITION_BUILDER`).

### Retries and timeouts

| Situation | Behavior |
|-----------|----------|
| 429 (quota) or 503 (unavailable) | Retried, honoring `Retry-After`, up to `AZURE_FOUNDRY_MAX_RETRIES` |
| **Timeout** | **Never retried**: Azure may have completed and billed the work even though the response never arrived |
| Incomplete response (output cap) | Error 502; what was billed is recorded |
| Content blocked by the filter | Error 422 |

Timeouts: `AZURE_FOUNDRY_TIMEOUT_S` (120 s) in general, `PROMPT_ARCHITECT_TIMEOUT_S` (300 s) and
`GEOMETRY_AUDITOR_TIMEOUT_S` (900 s). Reasoning for the text roles is configured per role
(`<ROLE>_REASONING_EFFORT`) and is billed as output.

## Prompts

### System prompts

They live in
[`backend/app/pipelines/prompts/`](https://github.com/SergioVelmay/InteriorAI/tree/main/backend/app/pipelines/prompts),
in Markdown, and can be edited without touching the code. Each image stores the **version**
(content hash) of the prompt that generated it.

| File | Role | Use |
|------|------|-----|
| `reference_analyst.md` | `REFERENCE_ANALYST` | The recipe of a reference |
| `prompt_bocetos.md` | `PROMPT_ARCHITECT` | Prompt for the sketches |
| `prompt_composicion.md` | `PROMPT_ARCHITECT` | Prompt for the composition and the touch-ups |
| `prompt_render_final.md` | `PROMPT_ARCHITECT` | Prompt for the final render |
| `prompt_criterios.md` | `PROMPT_ARCHITECT` | Shared criteria: measurements (market standard if missing), open questions resolved as an interior designer would, left-to-right layout, final review |
| `auditor_espacio.md` | `GEOMETRY_AUDITOR` | The audit against the references of the space |

### Automatic prompt for each generation

In each generation, the `PROMPT_ARCHITECT` receives:

- the project description;
- the images the image model will receive, numbered and with their role (base image, starting
  image, supporting image);
- for each active reference, the summary of its analysis, your notes, **what is checked** and,
  for those sent as an image, **what is not checked** (to tell the model what not to take);
- the history of the starting image (what was understood at each stage and the touch-ups
  requested) and the stage's previous generations, with their open questions;
- your instructions, the output format and, if applicable, the corrections from the audit or the
  area of the touch-up.

It returns the prompt (in English), what it understood and its open questions (in Spanish), which
the interface shows with each image.

## Cost calculation

Each call is estimated with the prices in `config/pricing.yaml` (in euros):

| Price type | Charged per | Example role |
|------------|-------------|--------------|
| `tokens` | Million tokens: input, cached input, cache write and output (with a *long* price if the input exceeds the threshold) | Text roles |
| `image_tokens` | Million tokens: input text, input image and output | Sketches and composition |
| `megapixels` | First megapixel, additional megapixels and megapixels of the reference images | Final render |

It is estimated with the list prices as they are, with no adjustment factor: the bill comes out
somewhat lower (because of the exchange rate), and it is better to see less spending in Azure than
expected than the other way around. In the final render, the megapixel is the binary one
(2²⁰ px) and each reference image counts the megapixels of its actual size. A failed call only
counts the tokens the provider reports (an incomplete response is billed); a timeout is recorded
at €0.

The exact amount is saved in the telemetry. The interface shows the estimates and the summaries
(indicators, charts, alerts, chain cost) **rounded up to the cent**, and the call log, its
details, the CSV and the API, with the exact amount. It is an **estimate**: the billed figure is
the one in Azure Cost Management.

### Chain cost

Each image shows what it cost to get to it: it adds up, by `request_id`, the full batches of its
chain (with their automatic prompt), the touch-ups, the audits and the recipes of the references
sent as an image. Discarded branches do not count; simulated calls are shown separately.

### Alerts and confirmations

- In Azure mode, every action over €0.20 (already rounded up to the cent) asks for a second
  confirmation click.
- The header shows an alert when the actual spending of a project or the total exceeds
  `COST_ALERT_PROJECT_EUR` or `COST_ALERT_TOTAL_EUR`.
