# Configuration

All the configuration is in the `.env` file at the root of the repository. Start from the
`.env.example` template, which has every variable commented:

```bash
cp .env.example .env
```

!!! danger "The `.env` is never pushed to git"
    It contains your Azure key. It is in `.gitignore` and the repository has checks that prevent
    pushing it; even so, do not share it or paste it into issues.

After changing the `.env`, restart the backend: `docker compose up -d backend`. To check the
configuration (with the key masked), from a development environment: `uv run python -m
shared`.

## AI mode

| Variable | Values | Use |
|----------|--------|-----|
| `AI_PROVIDER_MODE` | `mock` · `azure` | `mock`: simulation with no credentials and no cost. `azure`: Azure AI Foundry, with cost |

## Azure AI Foundry

| Variable | Use |
|----------|-----|
| `AZURE_FOUNDRY_ENDPOINT` | Only the resource host, without a path: `https://<tu-recurso>.services.ai.azure.com` |
| `AZURE_FOUNDRY_API_KEY` | Resource key |
| `AZURE_FOUNDRY_RENDERER_PATH` | Path of the photorealistic renderer (provider API) |
| `AZURE_FOUNDRY_RENDERER_ENDPOINT` | Optional: renderer host if it is in another resource |
| `AZURE_FOUNDRY_TIMEOUT_S` · `AZURE_FOUNDRY_MAX_RETRIES` | Maximum wait time and retries (only when the quota is exhausted or the service is unavailable; **a timeout is never retried**, because Azure may have charged for it) |

## AI roles and deployments

The code never uses model names: each task is a **role**, and in the `.env` you map each role to
a deployment in your resource.

| Role | Variable | Task | Type |
|------|----------|------|------|
| `REFERENCE_ANALYST` | `DEPLOYMENT_ROLE_REFERENCE_ANALYST` | Recipe for each reference (once per image) | Text with vision |
| `PROMPT_ARCHITECT` | `DEPLOYMENT_ROLE_PROMPT_ARCHITECT` | Prompt for each generation, with what it has understood and its doubts | Text with vision |
| `GEOMETRY_AUDITOR` | `DEPLOYMENT_ROLE_GEOMETRY_AUDITOR` | Audit of the sketch against the references of the space | Text with vision and reasoning |
| `FAST_DRAFT_MAKER` | `DEPLOYMENT_ROLE_FAST_DRAFT_MAKER` | Sketches in batches | Image editing |
| `COMPOSITION_BUILDER` | `DEPLOYMENT_ROLE_COMPOSITION_BUILDER` | Faithful composition and touch-ups with a mask | Image editing with a mask |
| `REALISTIC_RENDERER` | `DEPLOYMENT_ROLE_REALISTIC_RENDERER` | Realistic photograph and global changes | Photorealistic image |

### Reasoning and timeouts of the text roles

| Variable | Default | Use |
|----------|---------|-----|
| `PROMPT_ARCHITECT_REASONING_EFFORT` | `medium` | `low`, `medium` or `high`. With `high` the prompts are more precise and still cost cents |
| `PROMPT_ARCHITECT_TIMEOUT_S` | `300` | With `high` it can reason for more than a minute |
| `REFERENCE_ANALYST_REASONING_EFFORT` | `medium` | Effort of the reference analysis |
| `GEOMETRY_AUDITOR_REASONING_EFFORT` | `medium` | Also accepts `max` (more expensive and slower) |
| `GEOMETRY_AUDITOR_TIMEOUT_S` | `900` | Audits with reasoning take minutes |

Reasoning is billed as model output.

## Costs

### Price table

The prices of each deployment are in `config/pricing.yaml`, in euros. They are used to
**estimate** the cost of each call; the billed amount is the one in Azure Cost Management. You can
edit it without rebuilding the image: it is mounted read-only and restarting the backend is
enough. The keys are the names of your deployments.

### Spending alerts

| Variable | Default | Use |
|----------|---------|-----|
| `COST_ALERT_PROJECT_EUR` | `3` | Actual spending of a project above which the interface warns you |
| `COST_ALERT_TOTAL_EUR` | `10` | Total actual spending above which it warns you |

They only warn: they never block. In addition, in Azure mode, every action over **€0.20** asks for
a second confirmation click next to the button.

### Approximate costs

Measured in real tests with list prices and rounded up to the cent, as the application shows them
(the Azure bill comes in lower):

| Action | Approximate cost |
|--------|------------------|
| Recipe for a reference | €0.03-0.07 |
| Automatic prompt for a generation | €0.01 |
| 4 sketches at medium quality | €0.20-0.25 |
| Composition or touch-up | €0.06-0.08 |
| Final render at 4 MP | €0.09 from a composition; €0.11 from another render |
| Sketch audit | €0.14-0.27 |

## Storage, network and containers

| Variable | Default | Use |
|----------|---------|-----|
| `MAX_UPLOAD_MB` | `25` | Maximum size of each uploaded image |
| `BACKEND_PORT` · `FRONTEND_PORT` | `8000` · `7860` | Ports published on `127.0.0.1` |
| `APP_UID` · `APP_GID` | `1000` | Container user and owner of `data/` (Linux) |
| `LOG_LEVEL` | `INFO` | Log level |

`DATA_DIR`, `PRICING_FILE`, `BACKEND_HOST` and `BACKEND_URL` are internal container paths and
addresses: there is no need to change them with Docker.
