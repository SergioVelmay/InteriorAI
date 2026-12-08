# Interface

The interface is a [Gradio](https://www.gradio.app/) 6 application
([`frontend/ui/`](https://github.com/SergioVelmay/InteriorAI/tree/main/frontend/ui)), in
Spanish and with a dark theme. **It has no credentials**: it always writes through the API and
reads the images directly from the `data/` volume, mounted read-only.

## Tabs

| Tab | Module | What it does |
|-----|--------|--------------|
| «Proyectos» (*Projects*) | `tabs/projects.py` | Gallery with cover images, create, edit, project summary, AI calls and trash |
| «Referencias» (*References*) | `tabs/references.py` | Upload with notes, immediate analysis, reference sheet with checkboxes by group, save, analyze again |
| «Bocetos» (*Sketches*) · «Composición» (*Composition*) · «Render Final» (*Final Render*) | `tabs/studio.py` | The three stages of the studio, which unlock in order: each one requires a selected image in the previous one |
| «Costes IA» (*AI Costs*) | `tabs/costs.py` | Indicators, charts by role, day and project, call log (a row's details are hidden when clicking outside), CSV and prices |

The presentation logic (texts, thumbnails, tables) is split into view modules
(`views.py`, `studio_views.py`, `cost_views.py`) that are tested without opening the interface.

## Common behavior

- **Active project:** remembered in the browser (`gr.BrowserState`); by default, the most recently
  updated one. The header shows the project, the backend status and the AI mode
  («Simulación · sin coste», *Simulation · no cost*, or «Azure · con coste», *Azure · with cost*).
- **Cover image of each project:** the most advanced image that exists (selected final render,
  composition, sketch or the first reference). In «Proyectos» it is repeated **large above the
  sheet** of the active project (B-118), so you never lose track of which one you are looking at.
- **Estimate and confirmation:** every button with a cost shows an estimate, which is recalculated
  when the variants, quality or resolution change; in Azure mode, above €0.20 it asks for
  confirmation in a red box, which hides when clicked so you don't confirm
  twice.
- **Locked and dimmed buttons (B-110):** while «procesando» (*processing*) is shown in the visible
  tab, its buttons and thumbnails are disabled and its controls (checkboxes, options, sliders,
  dropdowns, text and the touch-up canvas) are dimmed; nothing responds, neither to the mouse nor
  to the keyboard (B-113);
  with a cost confirmation open, only «Confirmar (con coste)» (*Confirm (with cost)*) and
  «Cancelar» (*Cancel*) respond. The tabs, dropdowns and notices stay free. Choosing, creating or
  moving a project to the trash is locked while anything is running in any tab (B-111). Every
  disabled button looks dark gray, with dimmed text (`ui.locks.BUSY_LOCK_JS` and `theme.CSS`).
- **3D schematic (B-116):** below the large image, two checkboxes show in a separate view the
  edges of the base image over the image (`ui/geometry.py`, OpenCV), as is or correcting the
  framing offset. They are **mutually exclusive** and their measurement goes **below each
  checkbox**, not written over the image (B-119). The fidelity (schematic edges with an image edge
  within ±3 and ±8 px) also goes in the title and in the caption of each thumbnail.
- **Discards (B-109):** in «Bocetos», «Composición» and «Render final», an X on each candidate
  (except the selected one) and «Descartar» (*Discard*) next to «Seleccionar» (*Select*) move it to
  the «Descartados (n)» (*Discarded (n)*) dropdown, at the bottom of the tab, collapsed and only
  shown when there is at least one; its ✓ restores it.
  Gradio doesn't support buttons on thumbnails: `ui.thumb_actions` adds them and they click a
  hidden button per tab.
- **Text boxes (B-115):** the instructions, the touch-up change and the audit observations are
  cleared when sent successfully and are saved with the image (`indications`, in its traceability)
  or with the audit; on error or when canceling, they are kept.
  When switching projects all of them are cleared and «Usar la auditoría» (*Use the audit*) and
  «Usar el retoque» (*Use the touch-up*) are unchecked; when switching sketches, the observations.
  The options (quality, format, variants, aspect ratio and resolution) are kept.
- **Forms locked while working:** the new project form and the reference upload form are locked
  on the same click (in the browser, without waiting for the server) and unlocked when done, so
  that nothing typed in the meantime is lost when they are cleared.
- **Temporary uploads:** the image chosen for a reference is shown large before uploading it; its
  temporary copy (Gradio's, never in `data/`) is deleted when canceling, changing it or uploading
  it, and Gradio deletes those older than a day every hour.
- **Time forecast:** while the AI is working, «procesando | transcurrido/previsto» (*processing |
  elapsed/expected*) is shown. Gradio only knows the average of previous runs; InteriorAI seeds
  the forecast measured in real tests so that it shows from the very first time (`forecast.py`).
- **Traceability of each image:** what the AI understood, its doubts, the inputs, the prompt sent,
  the images sent to the model and the accumulated cost of the chain.

## Mask editor

The touch-up of a composition uses Gradio's `ImageEditor` with custom settings:

- Fixed red brush (no palette), eraser and size; the active tool is highlighted in white.
- The mouse wheel over the canvas scrolls the page (zoom stays on its buttons).
- The editor's value is only sent when generating (a hidden bridge button), and a new editor is
  created for each selected composition.

## Theme and texts

- Forced dark theme (zinc/slate) defined in `theme.py`, with custom CSS for thumbnails,
  galleries, tables and the editor.
- Gradio's internal texts are forced to Spanish regardless of the browser language
  (`launch(i18n=...)`).
- A single image scale: full-width views, galleries of 2 or 4 per row and thumbnails of
  1/4 or 1/6 of the width.
