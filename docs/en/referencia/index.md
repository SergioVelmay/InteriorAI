# Technical reference

How InteriorAI is built on the inside, for anyone who wants to integrate it, audit it or
understand its design decisions.

<div class="grid cards" markdown>

-   :material-sitemap: **[Architecture](arquitectura.md)**

    ---

    Containers, the flow of a generation and design principles.

-   :material-api: **[REST API](api.md)**

    ---

    Conventions, endpoints by group and the full Swagger.

-   :material-database: **[Data and storage](datos.md)**

    ---

    Data model, the `data/` folder, atomic writes, trash and migrations.

-   :material-robot: **[AI and costs](ia-y-costes.md)**

    ---

    Roles, Azure AI Foundry, automatic prompts, telemetry and cost calculation.

-   :material-monitor-dashboard: **[Interface](interfaz.md)**

    ---

    The Gradio application: tabs, theme, mask editor and estimates.

</div>

To contribute to the code, see [Development](../desarrollo/index.md).

## In one sentence

A **FastAPI backend** is the only component that writes to `data/` and the only one that calls
the AI (by role, never by model name, and always measuring the cost); a **Gradio interface**
without credentials reads the images from the volume and writes through the API; each design
stage starts from the image that **the user** chose in the previous one.
