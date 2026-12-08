---
hide:
  - navigation
---

# InteriorAI

**AI-assisted interior design studio with human supervision at every stage.** From your
references (views of the room, SketchUp captures, floor plans, furniture and inspiration),
InteriorAI generates sketches, a faithful composition and a realistic photograph of each room.
**Nothing moves forward without your choice**, and every action with a cost shows it to you first.

!!! note "Language"
    The application's interface is in Spanish only. In this documentation, interface labels are
    quoted in Spanish, followed by their English translation: «Generar bocetos» (*Generate
    sketches*).

![Nighttime final render of a kitchen open to the living room, generated with InteriorAI (the manual's case)](img/portada-render-final.jpg)

Free software (MIT license), built with FastAPI, Gradio and Azure AI Foundry. It runs on your
computer with Docker and has a **no-cost simulation** mode so you can try it without credentials.

<div class="grid cards" markdown>

-   :material-rocket-launch: **Getting started**

    ---

    Install InteriorAI with Docker, try it in simulation and connect it to your Azure AI Foundry.

    [:octicons-arrow-right-24: Installation](primeros-pasos/instalacion.md)

-   :material-book-open-variant: **User manual**

    ---

    A complete case, from the references to the final render, with every tab and every option.

    [:octicons-arrow-right-24: Manual](manual/index.md)

-   :material-api: **Technical reference**

    ---

    Architecture, REST API with Swagger, data model, AI roles and costs.

    [:octicons-arrow-right-24: Reference](referencia/index.md)

-   :material-tag-multiple: **Releases**

    ---

    What each release brings and how to upgrade from previous ones.

    [:octicons-arrow-right-24: Releases](proyecto/versiones.md)

</div>

## How it works

```mermaid
flowchart LR
    R[References<br/>recipe and sheet] -->|what you check| B[Sketches]
    B -->|you choose one| A{{Audit<br/>optional}}
    B -->|you choose one| C[Composition]
    A -.->|corrections| C
    C -.->|touch-up with a mask| C
    C -->|you choose one| F[Final render]
    F -.->|another version or global changes| F
```

1. **References.** You upload each image with your notes ("keep the sofa", "with these
   measurements"…) and the AI analyzes it: a **recipe** with what is useful in the image in 12
   groups (objects, colors, materials, perspective, geometry, light…), with measurements and their
   source. In the **reference sheet** you check what you want to use; only what is checked counts.
2. **Sketches.** Quick explorations based on the active references. You choose one.
3. **Composition.** Turns the sketch into a faithful image, with an optional **audit** against the
   references of the space and **touch-ups with a mask**: you paint an area and describe the
   change. You choose one.
4. **Final render.** The realistic photograph, with global changes in free text (night,
   lighting, mood, people), aspect ratio and resolution up to 4 MP.
5. **Automatic prompts.** For each generation, the AI writes the prompt from the actual inputs
   and explains to you what it has understood.
6. **Costs.** Every call is logged with its cost: by role, day and project, plus what it cost to
   reach each image.

## Principles

- **Human supervision (Human-in-the-Loop).** Each stage starts from the image you choose in the
  previous one; the AI never selects for you.
- **No cost surprises.** Every button with a cost shows an estimate and, above €0.20, asks for a
  second confirmation click.
- **Your data is yours.** Everything is stored on your computer (`data/`); deletion is soft and
  goes through a trash.
- **Secure by default.** Unprivileged containers, ports only on `127.0.0.1` and secrets only in
  your `.env`.
