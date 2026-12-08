# User manual

This manual walks through **every tab and option** in InteriorAI using a real case, built from
scratch in the app with Azure AI: **«Cocina Abierta para Manual de Usuario»** (*Open Kitchen for
the User Manual*), a kitchen open to the living-dining room of a newly built apartment.

!!! note "The interface is in Spanish"
    The application's interface is only available in Spanish. This manual quotes its labels in
    Spanish, followed by the English translation the first time they appear on each page, and the
    screenshots show the Spanish interface.

![Final night render of the manual's case](img/caso-render-noche.jpg)

## The case in four images

<div class="grid" markdown>

<figure markdown="span">
  ![Selected sketch](img/caso-boceto.jpg)
  <figcaption>1. Selected sketch: the living room view with the anthracite and oak kitchen</figcaption>
</figure>

<figure markdown="span">
  ![Composition with the audit](img/caso-composicion.jpg)
  <figcaption>2. Composition: furniture that matches the kitchen</figcaption>
</figure>

<figure markdown="span">
  ![Touch-up with a mask](img/caso-retoque.jpg)
  <figcaption>3. Touch-up: a potted olive tree, painting only its area</figcaption>
</figure>

<figure markdown="span">
  ![Final daytime render](img/caso-render-dia.jpg)
  <figcaption>4. Final render: the photorealistic image (here, by day)</figcaption>
</figure>

</div>

## What was requested

The goal was to see the finished kitchen from the overall viewpoint of the living room, with:

- **the perspective and furniture** of a commercial rendering of the living-dining room;
- **the measurements and layout** of the kitchen front from a SketchUp 3D model, without the
  breakfast bar that appears in the model;
- **the colors and materials** of a real reference kitchen: anthracite gray, oak and black
  stone;
- **the materials of the space** (walls, floor, ceiling, windows, curtain, roller blind, views and
  railing) from a photograph of the empty apartment;
- in the composition, changing the living and dining room furniture to match the kitchen
  and, with a touch-up, **adding a potted plant**;
- a final render **by day**, another **at sunset** and another **at night**, which is the one
  selected.

## Walkthrough

| Step | Tab | What you do |
|------|-----|-------------|
| 1 | [«Proyectos»](proyectos.md) (*Projects*) | Create the project and describe the design intent |
| 2 | [«Referencias»](referencias.md) (*References*) | Upload the 6 images with notes, review their reference sheets and check what is used |
| 3 | [«Bocetos»](bocetos.md) (*Sketches*) | Two batches of 4 sketches (the second with instructions) and select one |
| 4 | [«Composición»](composicion.md) (*Composition*) | Audit of the sketch, composition with furniture changes and touch-up with a mask |
| 5 | [«Render final»](render-final.md) (*Final render*) | Day, sunset and night; another version and a panoramic |
| 6 | [«Costes IA»](costes.md) (*AI costs*) | Review what it cost and the details of each call |
| | [Tips](consejos.md) | How to write notes and instructions and what to check in the reference sheets |

## What it cost

The case was estimated at **€1.57** across 29 AI calls; Azure billed about **€1.40**. The
estimate uses list prices and rounds up to the cent, so the bill always comes in
below it:

| Role | Calls | Estimated cost | What for |
|------|-------|----------------|----------|
| `REFERENCE_ANALYST` | 7 | €0.21 | The recipes of the 6 references and one new analysis |
| `PROMPT_ARCHITECT` | 10 | €0.03 | One prompt per generation |
| `FAST_DRAFT_MAKER` | 2 | €0.49 | Two batches of 4 sketches |
| `GEOMETRY_AUDITOR` | 1 | €0.27 | The audit of the sketch |
| `COMPOSITION_BUILDER` | 3 | €0.21 | Composition, touch-up and another composition |
| `REALISTIC_RENDERER` | 6 | €0.39 | Five final renders and one attempt that timed out |

!!! info "While the app is working"
    While «procesando» (*processing*) is shown (the AI is generating, a reference is being analyzed
    or an image is loading), that tab's buttons and controls are grayed out and do not respond, so
    nothing is launched twice and no options are changed halfway; with a cost confirmation open,
    only «Confirmar» (*Confirm*) and «Cancelar» (*Cancel*) respond. You can switch tabs and open or
    close sections in the meantime, but not switch projects: the «Proyectos» gallery waits until
    it finishes.

!!! tip "What you write, for each image"
    The instructions, the change for a touch-up and the audit remarks are cleared once
    sent successfully (if something fails or you cancel, they stay so you can retry) and are saved
    with the image or the audit. When you switch projects, all those boxes start empty and
    «Usar la auditoría» (*Use the audit*) and «Usar el retoque» (*Use the touch-up*) start
    unchecked; quality, format and the other options are kept.

!!! tip "Before you start"
    If you don't have the app running yet, follow [Installation](../primeros-pasos/instalacion.md).
    You can go through the manual in **simulation mode**, at no cost: the images will be colored
    frames, but all the screens and options are the same.
