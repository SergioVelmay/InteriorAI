# 1. Projects

A project is **one space in the home**: a kitchen, a living room, a bedroom… Everything else
(references, sketches, compositions, renders and costs) hangs from it.

![«Proyectos» tab when opening the app](img/proyectos-galeria.jpg)

The «Proyectos» (*Projects*) tab has two columns:

- **On the left**, the project gallery. Each project shows its most advanced image as its cover
  (the selected final render, if there is one) and the date of its last change. Clicking one
  makes it the **active project** (the header shows it) and the other tabs work
  with it. The app remembers it in your browser.
- **On the right**, the **active project's cover, large**, and below it, its summary and its
  details. That way, with many projects, you always see which project's details you are reading
  even if its card is far away, at the end of the gallery.

## Create a project

Expand **«Nuevo proyecto»** (*New project*), below the gallery:

<div class="grid" markdown>

![Empty form](img/proyectos-nuevo-vacio.jpg)

![Filled-in form](img/proyectos-nuevo-relleno.jpg)

</div>

- **«Nombre»** (*Name*): how you will recognize it in the gallery.
- **«Descripción»** (*Description*): the design intent, in your own words. **It matters:** the AI
  reads it in every generation as the project's context. Explain what space it is, what you want
  to achieve, the materials and colors you are sure about and what you don't want.

In the manual's case:

> Cocina abierta al salón-comedor de un piso de obra nueva. Queremos ver la cocina terminada desde
> el punto de vista general del salón: muebles bajos y columna del frigorífico en gris antracita
> mate, muebles altos y salpicadero de madera de roble y encimeras de piedra negra. Paredes
> cálidas, suelo de madera clara y mucha luz natural desde la terraza.
>
> Las medidas y la distribución del frente de la cocina salen del modelo 3D de SketchUp, sin el
> desayunador. El salón y el comedor se amueblan con piezas cuyos colores y materiales combinen
> con los de la cocina.

In English:

> *Kitchen open to the living-dining room of a newly built apartment. We want to see the finished
> kitchen from the overall viewpoint of the living room: base cabinets and fridge column in matte
> anthracite gray, wall cabinets and backsplash in oak wood, and black stone countertops. Warm
> walls, light wood floor and plenty of natural light from the terrace.*
>
> *The measurements and layout of the kitchen front come from the SketchUp 3D model, without the
> breakfast bar. The living and dining rooms are furnished with pieces whose colors and materials
> match those of the kitchen.*

Click **«Crear proyecto»** (*Create project*): it appears in the gallery and becomes active. While
it is being created, the button reads «Creando…» (*Creating…*) and the form is locked; afterwards
it is cleared for the next one.

![Newly created project](img/proyectos-creado.jpg)

## Edit and move to the trash

Below the summary you can change the **«Nombre»** and the **«Descripción»**; they are not saved
until you click **«Guardar cambios»** (*Save changes*).

**«Mover a la papelera»** (*Move to trash*) asks for confirmation before doing anything:

![Trash confirmation](img/proyectos-papelera.jpg){ width="480" }

Deletion is soft: the project moves to `data/.papelera/` and can be restored
([Installation › Useful commands](../primeros-pasos/instalacion.md#useful-commands)).

## The summary

<div class="grid" markdown>

![Project summary](img/proyectos-resumen.jpg)

![Project AI calls](img/proyectos-llamadas.jpg)

</div>

Above the summary is the project's cover, the same image as its card but at the full
width of the column.

The summary counts the references (and how many are active), the images generated at each
stage, whether a final render has been selected and the project's **estimated actual spend**, by
role. Below it, **«Llamadas de IA»** (*AI calls*) expands the project's calls, from most recent to
oldest.

This is how the tab looks at the end of the case, with the night render as its cover:

![«Proyectos» at the end of the case](img/proyectos-final.jpg)
