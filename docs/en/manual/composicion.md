# 4. Composition

The composition **faithfully materializes the chosen sketch**: it corrects the geometry using the
references of the space, adjusts the furniture and materials, and supports **touch-ups to a single
area**. The tab unlocks once a sketch is selected.

![Composición (Composition) tab](img/composicion-inicio.jpg)

It has two optional collapsible sections, **«Auditoría»** (*Audit*) and **«Retoque»**
(*Touch-up*), and the **«Crear composición»** (*Create composition*) section. The audit section
opens on its own if the selected sketch already has one.

As with sketches, compositions you don't want to use are set aside with the X or with
**«Descartar»** (*Discard*) and restored from **«Descartados»** (*Discarded*) ([Discard and
restore](bocetos.md#discard-and-restore)).

## Sketch audit (optional)

The `GEOMETRY_AUDITOR` compares the sketch with **all active references marked for perspective
or geometry** and checks what is marked in the reference sheets. It is optional, and it is the most
expensive action (about €0.15-0.25): use it when the sketch doesn't respect the space well.

![Audit before running it](img/composicion-auditoria-vacia.jpg)

At the top you can see the images being compared. In **«Auditoría manual»** (*Manual audit*) you
can write what you have noticed yourself or what you want it to check. In the example:

> Comprueba que la cocina siga la distribución del modelo 3D (cinco módulos bajos y la columna del
> frigorífico a la derecha) y que no aparezca ningún desayunador.
>
> (*Check that the kitchen follows the layout of the 3D model (five base units and the fridge
> column on the right) and that no breakfast bar appears.*)

When you click **«Auditar con IA»** (*Audit with AI*), it asks for confirmation because of its cost:

![Audit confirmation](img/composicion-auditoria-confirmacion.jpg)

After about a minute the report arrives, including your observations («Tus observaciones»,
*Your observations*); the text box is cleared. The observations belong to that sketch: when you
select another one, the box starts empty.

![Audit report](img/composicion-auditoria-informe.jpg)

- **Verdict and score** (here, «No conforme · 78/100», *Non-compliant · 78/100*), with its cost
  and the references compared.
- **Summary**, **checks** by aspect (framing, proportions, furniture, fixed elements, materials and
  color, lighting) and **deviations** with their severity.
- **Proposed corrections**, in English, ready for the composition.

In the example it confirmed that there is no breakfast bar and that the fridge is on the right, but
it detected that the stretch between the oven and the fridge didn't add up to five 60 cm units.

## Create the composition

![Create composition](img/composicion-crear.jpg)

| Part | Use |
|------|-----|
| **«Apoyos que se envían»** (*Supporting images sent*) | The active references the model will receive along with the starting image (up to 12) |
| **«Calidad»** (*Quality*) and **«Formato»** (*Format*) | As in sketches |
| **«Usar la auditoría»** (*Use the audit*) | Adds the corrections from the last AI audit and your observations to the prompt |
| **«Usar el retoque»** (*Use the touch-up*) | Applies the touch-up from the **«Retoque»** section (see below); only with **«Generar con la composición actual»** |
| **«Indicaciones»** (*Instructions*) | Changes you want in this composition |
| **«Usar el boceto»** (*Use the sketch*) / **«Usar la composición actual»** (*Use the current composition*) and **«Usar el esquema 3D»** (*Use the 3D schematic*) | Below each button, with their thumbnails: they choose which images the model receives. You can generate with the starting image, with the 3D schematic only (the reference marked for perspective) or with both. With the schematic only, the schematic itself is what gets edited, and the geometry is respected more closely |
| **«Generar con el boceto seleccionado»** (*Generate with the selected sketch*) | Starts from the chosen sketch |
| **«Generar con la composición actual»** (*Generate with the current composition*) | Starts from the selected composition, to keep improving it |

The geometric overlay has two checkboxes, **«Superponer esquema 3D original»** (*Overlay original
3D schematic*) and **«Superponer esquema 3D corregido»** (*Overlay corrected 3D schematic*), which
are mutually exclusive. The measurement appears in **«Fidelidad al esquema 3D»** (*Fidelity to the
3D schematic*), below the image title; the corrected one adds the framing offset.

![A composition with the edges of the 3D schematic overlaid in red](img/composicion-superposicion.jpg)

In the example, the first composition was generated **with the selected sketch** and **using the
audit**, with these instructions so that the living and dining areas match the kitchen:

> Cambia las sillas mostaza del comedor por sillas de madera de roble con asiento tapizado en gris
> antracita, y la mesa de vidrio por una mesa de roble con patas metálicas negras mate. Sofá en
> tejido gris cálido claro, alfombra de lana en tonos arena y las dos lámparas (la de pie y la del
> comedor) en negro mate en lugar de dorado. Quita los objetos del mueble bajo del salón.
>
> (*Replace the mustard dining chairs with oak wood chairs with seats upholstered in anthracite
> gray, and the glass table with an oak table with matte black metal legs. Sofa in a light warm
> gray fabric, a wool rug in sand tones, and both lamps (the floor lamp and the dining lamp) in
> matte black instead of gold. Remove the objects from the low cabinet in the living room.*)

![First composition](img/composicion-primera.jpg)

The kitchen corrects what the audit pointed out, and the furniture changes color and material as
requested. Its traceability explains it:

![What the AI understood in the composition](img/composicion-trazabilidad.jpg)

## Touch-up with a mask

The touch-up changes **only one area** of the selected composition: you paint it and describe the
change. The rest of the image is preserved. It is the tool for adding, removing or changing a
specific element.

![Touch-up section](img/composicion-retoque-vacio.jpg)

### The editor

| Tool | Use |
|------|-----|
| **«Pincel»** (*Brush*) | Paints the area to be changed in red |
| **«Goma»** (*Eraser*) | Erases part of what you painted |
| **«Tamaño»** (*Size*) (circles) | Thickness of the brush or eraser |
| **«Acercar»** (*Zoom in*) and **«Alejar»** (*Zoom out*) | Image zoom; the mouse wheel scrolls the page |
| **«Mano»** (*Hand*) | Moves the zoomed-in image (only when zoomed) |
| **«Deshacer»** (*Undo*), **«Rehacer»** (*Redo*), **«Borrar todo»** (*Clear all*) | Act on the strokes |

![Brush size](img/composicion-retoque-tamano.jpg)

Paint **with some margin**: the new element must fit inside the area. In the example, the area
next to the terrace window, behind the end of the sofa, was painted:

![Painted area](img/composicion-retoque-zona.jpg)

The change is described in **«Cambio en la zona pintada»** (*Change in the painted area*):

> Una planta de interior grande, un olivo de 1,5 m de alto, en una maceta cilíndrica de cerámica
> gris antracita mate, apoyada en el suelo entre los dos ventanales, detrás del extremo del sofá.
>
> (*A large indoor plant, an olive tree 1.5 m tall, in a cylindrical matte anthracite gray ceramic
> pot, standing on the floor between the two windows, behind the end of the sofa.*)

Then check **«Usar el retoque»** and click **«Generar con la composición actual»**:

!!! warning "Instructions with the touch-up"
    With the touch-up, the instructions **only act inside the painted area**. For changes to the
    rest of the image, generate without the touch-up.

![Applying the touch-up](img/composicion-retocando.jpg)

The `COMPOSITION_BUILDER` edits the area with the mask and returns the full image as a new
composition marked as «retoque» (*touch-up*):

![Touch-up result](img/composicion-retoque-resultado.jpg)

![What the AI understood in the touch-up](img/composicion-retoque-trazabilidad.jpg)

The **mask** appears among the images sent to the model (white: touched-up area):

![Images sent in the touch-up](img/composicion-retoque-enviadas.jpg)

## Keep improving: with the current composition

With the touch-up selected, another composition was generated **with the current composition**,
without a touch-up, with a small instruction: «Añade sobre la mesa del comedor un único cuenco bajo
de cerámica gris mate con unas pocas naranjas. No cambies nada más.» (*Add a single low matte gray
ceramic bowl with a few oranges on the dining table. Don't change anything else.*) Everything was
preserved, including the olive tree from the touch-up, because the AI knows the **history** of the
starting image:

![Final composition](img/composicion-final.jpg)

![Composition gallery](img/composicion-galeria.jpg)

![Composition set aside in the discarded dropdown](img/composicion-descartados.jpg)

This is the composition selected for the final render. Its chain (recipes, sketch, audit,
compositions and touch-up) cost:

![Cost of the final composition's chain](img/composicion-final-coste.jpg)
