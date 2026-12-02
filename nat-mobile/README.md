# NAT · Primitive question screens (mobile)

Clickable mobile prototypes for the NAT assessment portal redesign: MCQ, MMCQ, Listening, Speaking, Textual and Fill in the blank.

They sit beside the Topin SEB Exit PIN app and don't touch it. Vite copies `public/` as-is, so once deployed they're served at `/nat-mobile/`.

## Structure

- `public/nat-mobile/index.html`: home page listing every screen
- `public/nat-mobile/<screen>/index.html`: one full-screen page per question type
- `nat-mobile/src/*.dc.html`: source of each screen (template + logic)
- `nat-mobile/build.py`: turns a source file into its standalone page

## Making changes

1. Edit the source in `nat-mobile/src/` (e.g. `Main.dc.html`).
2. Rebuild the page from the repo root:

   ```
   python3 nat-mobile/build.py nat-mobile/src/Main.dc.html public/nat-mobile/mcq/index.html
   ```

   Source → page: `Main → mcq`, `MMCQ → mmcq`, `Listening → listening`, `Speaking → speaking`, `Textual → textual`, `FillBlank → fill-blank`.
3. Commit and push; the deploy picks it up.

On any screen, tapping the Brightpath logo goes back to the screen list (`/nat-mobile/`).

## Design rules

- Wavekit Design System, Topin-Tech theme: brand #3166DF, text #171717 / #525252, borders #D4D4D4 / #E5E5E5, font Manrope.
- No text below 14px. CTA borders are always 1px.
- Buttons 40px tall, radius 8. Phone width 390.
- Answers save only on Save & Next (no API call per tap).
- Tiles: current = light blue + 2px blue border; saved = light green; marked = light amber with flag.
- Timer chip stays grey; only the icon colour changes (green > 20 min, orange 20–10, red ≤ 10).
