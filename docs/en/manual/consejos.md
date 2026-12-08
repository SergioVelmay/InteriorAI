# Tips

What worked best in the manual's case, stage by stage.

## The project description

The AI reads it **in every generation**. Write it like a brief for an interior designer:

- what space it is and where you want to see it from;
- the colors and materials you are already sure about;
- which reference each thing comes from («las medidas salen del modelo 3D», *the measurements come
  from the 3D model*);
- what you **don't** want («sin el desayunador», *without the breakfast bar*).

## The notes for each reference

The notes decide what is analyzed and what is checked in the reference sheet. They work best like
this:

- **One intent per reference.** «Quédate solo con…» (*Keep only…*) is more useful than a
  description of the image.
- **Also say what to ignore.** «No uses su punto de vista ni sus colores» (*Don't use its viewpoint
  or its colors*) keeps a schematic 3D model or a photo of another home from creeping into the
  result.
- **Name what gets in the way.** In the case, the breakfast bar in the SketchUp model was removed
  in three places: the notes of the two images of the model («ignora el desayunador», *ignore the
  breakfast bar*), the project description and the manual audit. It did not appear in any sketch.
- **Write down the measurements you know.** A measurement in the notes or in a dimension in the
  image is used as exact; the AI **does not invent measurements**. Whatever is not stated is left
  without a measurement, and an estimated measurement is always marked as such.

## What to check in the reference sheets

- **Only what is checked counts.** Review the reference sheet after the analysis and uncheck
  whatever contradicts other references (in the case, the white kitchen in the rendering).
- **Only one image with the perspective checked**: the one with the view you want. If several
  check it, the base is the first active one.
- **Discard what is not needed.** A reference with nothing checked is not sent; if another one
  already provides the same thing, discard it instead of duplicating.

## The 3D schematic view

If you start from a SketchUp model, **which view you export it from changes the result**, and quite
a lot. Image models reinterpret the framing: they always straighten the verticals and always widen
the shot (the scene comes out at 68–85% of its size). The more forced your perspective, the more
they have to reinterpret and the further the result ends up from the schematic.

Export the view as if it were a **standard interior photograph**:

- **Two vanishing points**, with straight verticals. A high-angle, three-point view will get
  straightened by the model anyway.
- **Normal focal length, not wide-angle.** Comparing the same scene, at 60 mm the fidelity was
  48–53%, and with an equivalent wide angle (50° vertical field of view, about 26 mm) it dropped to
  42–43%.
- **Frame what matters to you.** Since the model widens the shot, a framing somewhat tighter than
  you want ends up closer to what you are after.

Even so, don't expect an exact match: no framing fully prevents the scene from coming out somewhat
smaller and shifted. To see it, use the two comparisons you have below the large image.

## The instructions

| Stage | What they are for | Example from the case |
|-------|-------------------|-----------------------|
| Sketches | Steering the batch: light, atmosphere, what is missing or superfluous | «Salón sobrio, con el sofá y la alfombra en tonos arena y gris cálido» (*Understated living room, with the sofa and rug in sand and warm gray tones*) |
| Composition | Specific changes to furniture, colors and materials | «Cambia las sillas mostaza por sillas de madera de roble con asiento tapizado en gris antracita» (*Replace the mustard chairs with oak wood chairs with seats upholstered in anthracite gray*) |
| Touch-up | What must appear in the painted area, with its size and material | «Un olivo de 1,5 m de alto, en una maceta cilíndrica de cerámica gris antracita mate» (*A 1.5 m tall olive tree, in a cylindrical matte anthracite gray ceramic pot*) |
| Final render | Global changes: time of day, light, atmosphere, people | «De noche: cielo azul oscuro… luz cálida de unos 2700 K» (*At night: dark blue sky… warm light of about 2700 K*) |

- **Be specific about colors and materials** and relate them to what is already there: «en negro
  mate en lugar de dorado» (*in matte black instead of gold*) works better than «lámparas
  modernas» (*modern lamps*).
- **End with what must not change** when the change is small: «No cambies nada más» (*Don't change
  anything else*).
- **Read «Lo que ha entendido la IA» (*What the AI understood*) and the questions** for each image:
  if something is not clear, clarify it in the instructions for the next generation.

## Choosing well at each stage

- **Each stage starts from what you select** in the previous one: don't continue with a sketch you
  are not convinced by; generate another batch.
- **The audit** pays off when the sketch drifts away from the real space (measurements, layout,
  fixed elements). For changes of style or furniture, instructions are enough.
- **Touch up with a margin** and one area at a time. For changes across the whole image, generate
  without a touch-up.
- **«Otra versión»** (*Another version*) is the cheapest way to try your luck with a render that is
  almost right.

## Keeping spending under control

- Try the app in **simulation mode** (`AI_PROVIDER_MODE=mock`): same screens, no
  cost.
- **Medium quality** for sketches and compositions is a good balance; start with **4
  variants**.
- Look at the **estimate** next to each button: above €0.20 the app asks for confirmation.
- Review **«Costes IA»** (*AI costs*) from time to time and compare with Azure Cost Management.

For reference, the full case (6 references, 8 sketches, one audit, 3 compositions and 5
renders) was estimated at **€1.57**; Azure billed about €1.40.
