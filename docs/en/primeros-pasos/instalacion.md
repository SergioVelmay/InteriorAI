# Installation

## With Docker (recommended)

```bash
git clone https://github.com/SergioVelmay/InteriorAI.git
cd InteriorAI
cp .env.example .env      # works as is in simulation mode (no cost, no credentials)
mkdir -p data             # your projects; never pushed to git
docker compose up --build -d
```

When it finishes, check that the containers are healthy:

```bash
docker compose ps         # data-init "Exited (0)"; backend and frontend "healthy"
```

| Service | Address |
|---------|---------|
| Interface | <http://127.0.0.1:7860> |
| API (Swagger) | <http://127.0.0.1:8000/docs> |
| Backend status | <http://127.0.0.1:8000/health> |

!!! info "Only on your computer"
    Ports are published only on `127.0.0.1`: the application cannot be reached from other
    computers on the network.

### On Linux

The containers run as user 1000. If yours is different, set it in `.env` so that it can write to
`data/`:

```dotenv
APP_UID=1001   # id -u
APP_GID=1001   # id -g
```

## Switching to Azure mode

1. Fill in the endpoint, the key and the deployments for each role in `.env`
   ([Configuration](configuracion.md)).
2. Set `AI_PROVIDER_MODE=azure`.
3. Restart the backend:

    ```bash
    docker compose up -d backend
    ```

The interface header will then show «Azure · con coste» (*Azure · with cost*).

## Upgrading to a new release

```bash
git pull
docker compose up --build -d
```

Data is migrated automatically at startup when its schema changes; before migrating, each project
keeps a copy of its `metadatos.json`. Check the notes for each release in
[Releases](../proyecto/versiones.md), especially if `.env` variables change.

## Useful commands

```bash
docker compose logs -f backend          # backend log
docker compose down                     # stop (data is kept)
docker compose exec backend python -m app.storage listar
docker compose exec backend python -m app.storage papelera listar
docker compose exec backend python -m app.storage papelera restaurar <entrada>
docker compose exec backend python -m app.storage papelera vaciar --dias 30   # asks you to type VACIAR
```

!!! warning "Emptying the trash is permanent"
    Deleting a project from the interface only moves it to `data/.papelera/` (it can be restored).
    Emptying the trash removes it forever.

## Common problems

| Symptom | What to do |
|---------|------------|
| The backend does not start in Azure mode | Check `docker compose logs backend`: if a required variable is missing, the message says which one |
| Warning about variables with old names | Since 3.0.0 the roles have new names: rename them as described in [Releases](../proyecto/versiones.md) |
| `Permission denied` on `data/` (Linux) | Set `APP_UID` and `APP_GID` to your user |
| Port 7860 or 8000 is in use | Change `FRONTEND_PORT` or `BACKEND_PORT` in `.env`, or free the port |
