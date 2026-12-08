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

   Source → page: `Main → mcq`, `MCQCode → mcq-code`, `MCQImage → mcq-image`, `DesktopC → desktop-3`, `MCQSingle → mcq-single`, `DesktopSingle → desktop-single`, `MCQTimer → mcq-timer`, `DesktopTimer → desktop-timer`, `MCQAllDone → mcq-all-done`, `DesktopAllDone → desktop-all-done`; `desktop-flow/` = complete desktop prototype (multi / single × normal / 5 min / all answered) with a floating switcher, `MMCQ → mmcq`, `Listening → listening`, `Speaking → speaking`, `Textual → textual`, `FillBlank → fill-blank`.
3. Commit and push; the deploy picks it up.

On any screen, tapping the Brightpath logo goes back to the screen list (`/nat-mobile/`).

## Design rules

- TF Design System (Figma file SsE894RCUm67aXGd7bbisC): Tailwind palette, primary blue-600 #2563EB (hover #1D4ED8), text slate-900 #0F172A / slate-700 #334155 / slate-600 #475569, borders slate-300 #CBD5E1 / slate-200 #E2E8F0, font Inter.
- Buttons: Medium 36px (header), Large 44px (footer and sheets), radius 8; primary shadow inset 0 -1px 0 rgba(0,0,0,.2), 0 1px 0 rgba(0,0,0,.08).
- No text below 14px. CTA borders are always 1px.
- Phone width: designed for 360 minimum, stretches up to 480.
- Answers save only on Save & Next (no API call per tap).
- Tiles: current = light blue + 2px blue border; saved = light green; marked = light amber with flag.
- Timer chip stays grey; only the icon colour changes (green > 20 min, orange 20–10, red ≤ 10).
