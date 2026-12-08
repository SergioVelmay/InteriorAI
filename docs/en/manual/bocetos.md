# 3. Sketches

Sketches are **quick explorations** of the space based on the active references: they help you
decide the overall composition, the colors and the materials before refining. The tab
unlocks as soon as there is at least one active reference.

![«Bocetos» tab before generating](img/bocetos-vacio.jpg)

## What the model receives

At the top you see the **active references** that will be sent, in order: first the **base
image** (the one with the perspective checked) and then the supporting images. If there were more
than fit, the extra ones would appear with their caption in red.

![References that are sent](img/bocetos-referencias.jpg)

## Options

![Sketch options](img/bocetos-formulario.jpg)

| Option | Use |
|--------|-----|
| **«Calidad»** (*Quality*) | Low, medium or high. Medium is a good balance; high takes longer and costs more |
| **«Formato»** (*Format*) | Landscape 3:2 (1536 × 1024), square or portrait |
| **«Variantes»** (*Variants*) | From 1 to 8 images per batch (4 by default): all with the same prompt, the model varies the result |
| **«Indicaciones»** (*Instructions*) | What you want in this batch, in free text (optional). When you generate, the box is cleared and what you wrote stays with each image («Tus indicaciones» (*Your instructions*), in its traceability) |

Next to the button you see the **cost estimate**, which changes with the variants and the quality.
In Azure mode, if it exceeds €0.20, the button asks for a **confirmation** in red before calling
the AI:

![Cost confirmation](img/bocetos-confirmacion.jpg)

![Confirmation for a batch of 8 variants](img/bocetos-ocho-variantes.jpg)

**«Cancelar»** (*Cancel*) has no cost. While the AI is working, «procesando» (*processing*) is
shown with the elapsed and the expected time:

![Generating sketches](img/bocetos-procesando.jpg)

## What happens when you generate

1. The `PROMPT_ARCHITECT` writes the prompt for that batch with everything above: the project
   description, the role of each image, what is checked (and not checked) in each reference sheet
   and your instructions.
2. The `FAST_DRAFT_MAKER` generates the variants.
3. They appear in the gallery, **unselected**: you choose.

In the case, two batches of 4 were made at medium quality (about €0.24 each): the first without
instructions and the second with these:

![Instructions for the second batch](img/bocetos-indicaciones.jpg)

![The two batches in the gallery](img/bocetos-galeria.jpg)

## Select a sketch

Clicking a thumbnail shows it large, in its own proportions, with its data line (status,
size, quality, cost and date). **«Seleccionar»** (*Select*) chooses it: it is the one the
composition will use. There is only **one selected per stage**; when you select another, the
previous one is no longer selected.

![The selected sketch](img/bocetos-elegido.jpg)

## Overlay the 3D schematic

If the base image is a 3D schematic (for example, from SketchUp, with black edges), below the
large image you have two comparisons, with the opacity you choose:

- **«Superponer esquema 3D original»** (*Overlay original 3D schematic*): its edges, in red, as
  they are over the image.
- **«Superponer esquema 3D corregido»** (*Overlay corrected 3D schematic*): the same edges shifted
  to fit as well as possible, useful when the model has moved the whole scene.

The two are **mutually exclusive**: checking one unchecks the other, so only one comparison is
shown at a time. The measurement appears in **«Fidelidad al esquema 3D»** (*Fidelity to the 3D
schematic*), below the title: with no checkbox checked or with «original» it shows the fidelity as
is; with «corregido» (*corrected*) it adds how much the framing has been shifted. When you uncheck
the active one, the original measurement comes back.

Each image also shows its **fidelity to the schematic**: the share of its edges that match within
±3 and ±8 px (in the thumbnail caption, the ±8 px one), useful for picking the most faithful one in
a batch. It works the same way in «Composición» (*Composition*) and «Render final» (*Final
render*).

![A sketch with the 3D schematic edges overlaid in red](img/bocetos-superposicion.jpg)

## Discard and restore

So that the candidates you are not convinced by don't get in the way, move them to
«Descartados» (*Discarded*). Nothing is deleted: what they cost is still in «Costes IA» (*AI
costs*) and you can restore them.

- The **×** on each thumbnail discards it. The selected one has no ×.
- **«Descartar»** (*Discard*), next to **«Seleccionar»**, discards the one shown large. With the
  selected one, only **«Seleccionada ●»** (*Selected ●*) remains, grayed out.

![Candidates with the × to discard them](img/bocetos-descartar.jpg)

![«Seleccionar» and «Descartar» on the large image](img/bocetos-visor-descartar.jpg)

Discarded images go to the **«Descartados (n)»** dropdown, at the end of the tab, collapsed; it
only appears if there are any. They don't open large there: their **✓** returns them to the
candidates, in their place, and from there they can be viewed and selected.

![Discarded dropdown with the ✓ to restore them](img/bocetos-descartados.jpg)

A discarded image is not used: it cannot be selected, touched up, audited or repeated with «Otra
versión» (*Another version*) without restoring it first, and the AI does not take it into account
as a previous generation when writing the prompts. «Composición» and «Render final» work the same
way.

## The traceability of each image

Below the image is everything that explains it:

![What the AI understood and the prompt sent](img/bocetos-trazabilidad.jpg)

- **«Tus indicaciones»** (*Your instructions*): what you wrote for that generation, verbatim.
- **«Lo que ha entendido la IA»** (*What the AI understood*): how it interpreted your references,
  notes and instructions, and the decisions it made. Here, for example, that it made the kitchen
  «sin desayunador» (*without breakfast bar*) and that, with no countertop height written, it uses
  «aproximadamente 90 cm como medida habitual» (*approximately 90 cm as the usual measurement*).
- **«Dudas»** (*Questions*): if there are any, what is worth clarifying in the instructions for the
  next generation.
- **«Entradas»** (*Inputs*): the images sent and the deployment that generated the image.
- **«Prompt enviado al modelo de imagen»** (*Prompt sent to the image model*), in English,
  verbatim.

![Images sent to the model](img/bocetos-imagenes-enviadas.jpg)

![Cumulative cost of the chain](img/bocetos-coste-cadena.jpg)

The **«Coste acumulado de la cadena»** (*Cumulative cost of the chain*) adds up everything it cost
to get to that image: the recipes of the references it used, the prompt and the batch that
generated it (without the discarded branches).
