# Getting started

InteriorAI runs on your computer with **Docker**: one container with the API (backend) and
another with the web interface (frontend). Your projects are stored in the repository's `data/`
folder.

## Two operating modes

=== "Simulation (mock)"

    This is the default mode. **It needs no credentials and has no cost**: the AI's images and
    texts are simulated (colored frames with the text "MOCK"). It is useful for getting to know the
    application, trying out the workflow and developing.

    ```dotenv
    AI_PROVIDER_MODE=mock
    ```

=== "Azure AI Foundry"

    The real AI, with **pay-per-use cost** on your Azure subscription. You need an Azure AI
    Foundry resource with one deployment for each role (see [Configuration](configuracion.md)).

    ```dotenv
    AI_PROVIDER_MODE=azure
    ```

    The interface always shows it in the header («Azure · con coste» (*Azure · with cost*)), and
    every button with a cost shows an estimate before you click it.

## What you need

| To | You need |
|----|----------|
| Use the application | [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Docker Engine with Compose v2) and Git |
| Generate with the real AI | An Azure subscription with an **Azure AI Foundry** resource and the deployments for each role |
| Develop | [uv](https://docs.astral.sh/uv/) (installs Python 3.11) |

## Next step

1. [Install InteriorAI](instalacion.md) and open it at `http://127.0.0.1:7860`.
2. If you are going to use Azure, [configure your `.env`](configuracion.md).
3. Follow the [user manual](../manual/index.md) with a complete case.
