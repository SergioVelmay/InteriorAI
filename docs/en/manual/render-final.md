# 5. Final render

The final render turns the chosen composition into a **realistic photograph**. It is the last
stage: the tab unlocks once a composition is selected.

![Final render form](img/render-formulario.jpg)

## What the model receives

The photorealistic model receives **only the starting image and the prompt**: it doesn't see the
references. What is marked in the reference sheets reaches it described in the text, and the
composition already sets the space, the furniture and the materials. That is why the
**instructions are global changes**: the time of day, the lighting, the atmosphere or people in the
scene.

## Options

![Aspect ratio and resolution](img/render-proporcion.jpg)

| Option | Use |
|--------|-----|
| **«Proporción»** (*Aspect ratio*) | 16:9, 3:2, 1:1, 2:3 or 9:16. Defaults to 3:2, the same as the compositions |
| **«Resolución»** (*Resolution*) | Three sizes per aspect ratio, up to about 4 MP; changing the aspect ratio selects the largest (here, 2448 × 1632). The cost grows with the size |
| **«Indicaciones globales»** (*Global instructions*) | Optional: «de noche con las lámparas encendidas» (*at night with the lamps on*), «una pareja leyendo» (*a couple reading*)… |
| **«Generar con la composición seleccionada»** (*Generate with the selected composition*) | Starts from the chosen composition |
| **«Generar con el render final actual»** (*Generate with the current final render*) | Starts from the selected render, to change something while keeping the rest |

The **«Superponer esquema 3D original»** (*Overlay original 3D schematic*) and **«Superponer
esquema 3D corregido»** (*Overlay corrected 3D schematic*) checkboxes are also available below the
large render and are mutually exclusive. The measurement appears in **«Fidelidad al esquema 3D»**
(*Fidelity to the 3D schematic*), below the image title, just as in
[Sketches](bocetos.md#overlay-the-3d-schematic).

![A final render with the edges of the 3D schematic overlaid in red](img/render-superposicion.jpg)

Next to each button you can see the cost estimate, which changes with the resolution and the
starting image: at 4 MP, about €0.09 from a composition and €0.11 from another render.

## Day, sunset and night

In the example, three renders were generated **with the selected composition**, changing only the
instructions:

![Render instructions](img/render-indicaciones.jpg)

![Generating the render](img/render-procesando.jpg)

=== "Day"

    > De día, a media mañana: luz natural clara y neutra entrando por la terraza y la ventana,
    > cielo despejado y sombras suaves. Luces interiores apagadas.
    >
    > (*Daytime, mid-morning: clear, neutral natural light coming in through the terrace and the
    > window, clear sky and soft shadows. Indoor lights off.*)

    ![Daytime render](img/render-dia.jpg)

=== "Sunset"

    > Al atardecer, en la hora dorada: sol bajo y cálido entrando por la terraza, con sombras
    > largas sobre el suelo y reflejos dorados en la madera. Luces interiores apagadas.
    >
    > (*At sunset, during golden hour: low, warm sun coming in through the terrace, with long
    > shadows on the floor and golden reflections on the wood. Indoor lights off.*)

    ![Sunset render](img/render-atardecer.jpg)

    This one changed more than it should have: it lengthened the dining table and added a
    structure. It is normal for some generations not to turn out well; that is what
    **«Otra versión»** (*Another version*) is for (below).

=== "Night"

    > De noche: cielo azul oscuro y edificios con ventanas iluminadas al fondo. Dentro, luz cálida
    > de unos 2700 K: la tira LED bajo los muebles altos, la lámpara del comedor y la lámpara de
    > pie encendidas, con charcos de luz suaves y ambiente acogedor.
    >
    > (*At night: dark blue sky and buildings with lit windows in the background. Inside, warm
    > light of about 2700 K: the LED strip under the wall cabinets, the dining lamp and the floor
    > lamp on, with soft pools of light and a cozy atmosphere.*)

    ![Nighttime render](img/render-noche.jpg)

!!! note "If the AI times out"
    The first attempt at the night render exceeded the maximum wait time and ended with an error.
    **The application doesn't retry a timeout**, because the call may have been billed (in this
    case, Azure didn't charge for it): it stays in the cost log and you decide whether to run it
    again. The second attempt went fine.

## Another version

With a render selected in the gallery, **«Otra versión»** repeats the prompt, the starting image
and the resolution exactly as they were, with no new instructions: the model varies the result.

![Another version](img/render-otra-version-boton.jpg)

The other version of the sunset did keep the dining area:

![Another version of the sunset](img/render-otra-version.jpg)

![Traceability of the other version](img/render-otra-version-trazabilidad.jpg)

## From the current final render

**«Generar con el render final actual»** starts from the selected render instead of the
composition. It is useful for changing the format or a detail without losing what you have
achieved. In the example, with the daytime one selected, in **16:9** and with these instructions:

> Mismo momento del día y la misma luz. Recompón el encuadre en formato panorámico ampliando la
> vista a los lados con naturalidad.
>
> (*Same time of day and the same light. Recompose the framing in panoramic format, naturally
> extending the view to the sides.*)

![Panoramic from the daytime render](img/render-panoramica.jpg)

## Discard and restore

Renders you don't want to use are set aside with the X or with **«Descartar»** (*Discard*) and
restored from **«Descartados»** (*Discarded*), at the bottom of the tab, as with
[sketches](bocetos.md#discard-and-restore). This is how the sunset that changed the dining area
looks once discarded:

![The discarded sunset](img/render-descartados.jpg)

![Final render in the discarded dropdown](img/render-lista-descartados.jpg)

## The chosen render

![Final render gallery](img/render-galeria.jpg)

As in the other stages, **«Seleccionar»** (*Select*) chooses the final render; in the example, the
**night** one. It becomes the project's cover image in the **«Proyectos»** (*Projects*) gallery.

![What the AI understood in the night render](img/render-noche-trazabilidad.jpg)

The traceability shows how the AI kept everything from the composition (including the olive tree
from the touch-up and the bowl of oranges) and only changed the light. The only image sent is the
starting composition:

![Image sent to the photorealistic model](img/render-noche-enviadas.jpg)

The accumulated cost of the chain now adds up the whole path, from the references' recipes to the
render:

![Cost of the night render's chain](img/render-noche-coste.jpg)
