# 6. AI costs

Every AI call is logged with its **estimated** cost based on list prices. This tab summarizes it,
for the active project or for all of them.

![Costes IA (AI costs) tab for the example project](img/costes-proyecto.jpg)

!!! info "Estimated, not billed"
    The spending is **real** (it doesn't include the simulated calls of mock mode), but
    **estimated** with the prices in `config/pricing.yaml`. The billed amount is in Azure Cost
    Management.

## Scope and indicators

**«Alcance»** (*Scope*) chooses between the **active project** and **all projects**;
**«Actualizar»** (*Refresh*) reads the log again.

![Indicators](img/costes-indicadores.jpg)

| Indicator | What it counts |
|-----------|----------------|
| **«Coste estimado»** (*Estimated cost*) | The sum of the calls, in euros |
| **«Llamadas»** (*Calls*) | All AI calls, including those that ended in error |
| **«Errores»** (*Errors*) | The calls that failed |
| **«Imágenes»** (*Images*) | The images generated |
| **«Megapíxeles»** (*Megapixels*) | The total size of the images generated |
| **«Latencia media»** (*Average latency*) | How long a call takes on average |

In the example: **€1.57** across 29 calls, with 1 error and 16 images. The indicators, charts and
notices show amounts rounded up to the cent; the call log and its details use 4 decimal places, to
reconcile them with Azure (the screenshots are from before 4.0.0, with 4 decimal places
everywhere).

## Charts

Each role has its own color, the same in every chart; the legend shows each role's current
deployment.

<div class="grid" markdown>

![Cost by role](img/costes-por-rol.jpg)

![Cost by day](img/costes-por-dia.jpg)

</div>

- **«Coste por rol»** (*Cost by role*): in the example, the most expensive items were the sketches
  (`FAST_DRAFT_MAKER`) and the renders (`REALISTIC_RENDERER`); the `PROMPT_ARCHITECT` costs almost
  nothing.
- **«Coste por día»** (*Cost by day*): each day's spending, stacked by role.
- **«Coste por proyecto»** (*Cost by project*) (only with **«Todos los proyectos»**, *All
  projects*): each project's spending, stacked by role.

Hovering over a bar shows its exact cost and its number of calls.

## Call log

![Call log](img/costes-registro.jpg)

One row per call, from newest to oldest: date, role, deployment, status, cost, latency, input and
output tokens, and generated and reference megapixels. The **«Rol»** (*Role*) and **«Estado»**
(*Status*) filters narrow down the table; **«Descargar CSV»** (*Download CSV*) downloads what is
filtered, with all the columns (including those the table doesn't show).

With the **«Estado: error»** (*Status: error*) filter, the night render attempt that timed out
appears:

![Calls with errors](img/costes-registro-errores.jpg)

Selecting a row shows the **call details**: operation and error, the cost breakdown by rate, the
tokens (including cached and reasoning tokens), the images, the latency and the request
identifiers. A click outside the log (or on another tab) hides it; a click inside the details
doesn't, so you can copy their data.

![Details of a call](img/costes-detalle.jpg)

!!! warning "Calls with errors"
    They are listed at €0, except for any tokens the model managed to consume (e.g. an incomplete
    response, which is charged). A timeout returns nothing and Azure hasn't charged for one so far
    (not even the one in this example, which still shows €0.013 in the screenshot), but it could:
    that is why the application **never retries a timeout** on its own.

## Current prices

**«Precios vigentes»** (*Current prices*) shows the rates for each deployment used in the
estimate: per million tokens (text, image, cached and output) or per megapixel.

![Current prices](img/costes-precios.jpg)

## All projects

With **«Todos los proyectos»**, the indicators and charts add up all projects, the **«Coste por
proyecto»** chart appears and the log adds the **«Proyecto»** (*Project*) column:

![Costs of all projects](img/costes-todos.jpg)

![Cost by project](img/costes-por-proyecto.jpg)
