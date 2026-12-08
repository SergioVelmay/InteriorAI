# Operations and tools

Backend command-line commands. With Docker, run them inside the container
(`docker compose exec backend …`); in development, from `backend/` with `uv run`.

## Storage

```bash
python -m app.storage listar                                   # projects in the index
python -m app.storage ver <id>                                 # metadatos.json of a project
python -m app.storage crear "Nombre" --descripcion "Salón"     # empty project
python -m app.storage reindexar                                # rebuilds proyectos.json
python -m app.storage papelera listar
python -m app.storage papelera restaurar <entrada>
python -m app.storage papelera vaciar [--dias N]               # PERMANENT: asks you to type VACIAR
```

All of them accept `--data-dir DIR` to work on another data folder.

## Simulated telemetry

Generates simulated calls (no cost) with their telemetry, useful for testing the «Costes IA»
(*AI costs*) tab:

```bash
python -m app.telemetry simular <id> --llamadas 6
```

It only works in simulation mode. Costs can be checked in the interface or through the API
(`GET /api/v1/projects/<id>/costs`).

## Checking the connection to Azure

`app.foundry.smoke` makes a minimal real call per role to verify the `.env`, the deployments and
the prices. **It has a cost**: it requires `AI_PROVIDER_MODE=azure` and asks you to confirm each
call (`s`).

```bash
docker compose exec backend python -m app.foundry.smoke --role FAST_DRAFT_MAKER
# without --role, all roles; --out for the report folder
```

It leaves a report (`informe.json`) with the response, the tokens, the latency and the estimated
cost of each call.

## Configuration

To review the loaded configuration (the key is masked) and warnings such as variables with old
names:

```bash
uv run python -m shared
```

## API schema

```bash
cd backend && uv run python -m app.openapi   # docs/referencia/openapi.json
```
