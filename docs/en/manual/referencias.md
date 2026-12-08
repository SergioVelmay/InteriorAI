# 2. References

References are **all the images the design starts from**: views or screenshots of the
space, SketchUp 3D models, floor plans, photos of furniture, of materials or of settings that
inspire you. The AI analyzes each one and you decide what is used from it.

![«Referencias» tab with no images](img/referencias-vacio.jpg)

## Upload a reference with notes

In **«Subir una referencia»** (*Upload a reference*) you choose the image (PNG, JPEG or WebP) and
write **notes**: what you want from that image. The chosen image is shown large right above the
notes, so you have it in front of you while you write them. The notes guide the analysis: what to
look at, what to prioritize and what to ignore.

![Uploading a reference with notes](img/referencias-subir.jpg){ width="560" }

**«Cancelar»** (*Cancel*) clears the image and the notes without uploading anything. When you click
**«Subir y analizar»** (*Upload and analyze*), the `REFERENCE_ANALYST` analyzes the image (30 to 60
seconds; about €0.03–0.07); meanwhile the form is locked, and when it finishes the reference
appears in the gallery:

![Analyzing the reference](img/referencias-analizando.jpg)

### The case's 6 references and their notes

| Image | Notes |
|-------|-------|
| Rendering of the living-dining room with furniture | «Esta es la vista principal del proyecto: quédate con el punto de vista y la perspectiva general del salón-comedor con la cocina al fondo, y con su mobiliario y decoración (sofá, mesa de comedor, sillas, alfombra, lámparas) como punto de partida del amueblamiento.» (*This is the main view of the project: keep the viewpoint and the overall perspective of the living-dining room with the kitchen in the background, and its furniture and decor (sofa, dining table, chairs, rug, lamps) as the starting point for the furnishing.*) |
| SketchUp 3D model with dimensions | «Modelo 3D esquemático de SketchUp: quédate solo con las medidas y la distribución de los muebles y electrodomésticos del frente de la cocina. Ignora por completo el desayunador que está delante del cuerpo principal. No uses su punto de vista ni sus colores.» (*Schematic SketchUp 3D model: keep only the measurements and layout of the cabinets and appliances of the kitchen front. Completely ignore the breakfast bar in front of the main unit. Don't use its viewpoint or its colors.*) |
| The same model, colored by type of cabinet | «Quédate solo con la distribución y la modulación de los muebles del frente de la cocina. Ignora el desayunador que está delante del cuerpo principal y los colores de marcado.» (*Keep only the layout and modules of the kitchen front cabinets. Ignore the breakfast bar in front of the main unit and the marking colors.*) |
| Real kitchen (front view) | «Quédate con los colores y materiales: muebles bajos gris antracita mate, muebles altos y salpicadero de madera de roble y encimera de piedra negra. No uses su distribución.» (*Keep the colors and materials: matte anthracite gray base cabinets, oak wood wall cabinets and backsplash, and black stone countertop. Don't use its layout.*) |
| Real kitchen (another angle) | «Otra foto de la misma cocina de referencia, desde otro ángulo.» (*Another photo of the same reference kitchen, from another angle.*) |
| Photo of the empty apartment | «Quédate con los materiales de paredes, suelo y techo, las carpinterías de las ventanas, la cortina y el estor, las vistas exteriores y la barandilla de la terraza. No uses su punto de vista.» (*Keep the materials of the walls, floor and ceiling, the window frames, the curtain and the roller blind, the outside views and the terrace railing. Don't use its viewpoint.*) |

![The 6 references in the gallery](img/referencias-galeria.jpg)

Each thumbnail shows the image size, whether it is **«activa»** (*active*) or **«descartada»**
(*discarded*) and how many elements it has checked.

## The recipe and the reference sheet

When you select a reference, it is shown on the right, in its own proportions, with its notes and
its **reference sheet**:

![A selected reference](img/referencias-cabecera.jpg)

The analysis produces a **recipe**: a summary of what the image is and what it contributes, and
everything useful it contains, sorted into **12 groups** (objects and furniture; decor; colors;
materials; architectural elements; style; lighting; perspective and point of view; measurements
and geometry; atmosphere; photography; other). Each element can carry its **measurements** and
their source: written in your notes, read from a dimension in the image or **estimated** (always
approximate).

The **reference sheet** is the recipe with checkboxes: **only what is checked counts**. The
analysis already checks what your notes ask for; you review it.

![Reference sheet of the rendering](img/referencias-ficha-infografia.jpg)

- Check or uncheck **individual elements**, or a **whole group** with its checkbox.
- **«Marcar todo»** (*Check all*) and **«Desmarcar todo»** (*Uncheck all*) change the whole form
  at once.
- Hover over an element to see its details and its measurements.
- Changes **are not saved until you click «Guardar ficha»** (*Save reference sheet*).

In the case, in the rendering the white kitchen, its fittings and the countertop accessories were
unchecked (the kitchen will be anthracite and oak), and the atmosphere «interior luminoso y
acogedor» (*bright and cozy interior*) was checked:

![Edited reference sheet of the rendering](img/referencias-ficha-editada.jpg){ width="560" }

??? example "The reference sheets of the case's other references"

    === "3D model with dimensions"

        Only modules, countertop, fridge column and layout. The analysis did not even
        include the breakfast bar, as the notes asked.

        ![Reference sheet of the 3D model](img/referencias-ficha-cotas.jpg)

    === "Real kitchen"

        Colors and materials; the light under the wall cabinets was also checked, useful for the
        night render.

        ![Reference sheet of the reference kitchen](img/referencias-ficha-cocina.jpg)

    === "Empty apartment"

        Walls, floor, ceiling, window frames, curtain, roller blind, railing and views.

        ![Reference sheet of the empty apartment](img/referencias-ficha-espacio.jpg)

### What role each reference plays

- **The base image for the sketches** is the first active reference with something checked in
  **«Perspectiva y punto de vista»** (*Perspective and point of view*): the sketches are drawn on
  it. In the case, only the rendering has the perspective checked, so all the sketches start from
  its view.
- **The other active ones go as supporting images** (up to 12, first those that check perspective
  or geometry): the image model sees them, but only takes what is checked. What is **not** checked
  in each one is explicitly pointed out to it so it doesn't copy it.

## Active or discarded

A reference **with nothing checked is discarded**: it is kept, but not used. In the case, the
second photo of the kitchen was left discarded (its notes didn't ask for anything):

![A discarded reference](img/referencias-descartada.jpg){ width="560" }

**«Marcar todo»** checks all its elements in the form (without saving):

![Check all](img/referencias-marcar-todo.jpg){ width="560" }

## Analyze again with other notes

If the analysis doesn't capture what you need, change the **notes** and click **«Volver a analizar
con estas notas»** (*Analyze again with these notes*): the recipe is redone and the reference sheet
is saved with what the new notes ask for (it is another AI call). **«Guardar notas»** (*Save
notes*) only saves the text, without analyzing.

![Analyzing again](img/referencias-reanalizando.jpg)

With the note «Quédate solo con la iluminación lineal bajo los muebles altos» (*Keep only the
linear lighting under the wall cabinets*), the reference became active with that single element
checked:

![Reference analyzed again](img/referencias-reanalizada.jpg){ width="560" }

In the case it was discarded again (**«Desmarcar todo»** and **«Guardar ficha»**): the other photo
of the kitchen already provided that light.
