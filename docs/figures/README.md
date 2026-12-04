# Report figures

Diagrams for project reports, slides and reviews. Each figure exists as a
PNG (2x, for Word, Google Docs and slides) and a PDF (vector with embedded
fonts, for LaTeX and print). They are generated from code in
`scripts/figures/`, so a label change is a one-line edit followed by a
re-render, and nothing in them is hand-drawn guesswork: screen labels,
table names, API routes and validation steps are taken from the source.

| File | What it shows | Use it for |
| --- | --- | --- |
| `wireframe-student-flow.png` / `.pdf` | Low-fidelity sketch of the public homepage, sign-in, student home, Track and Routes screens at phone width, with flow arrows and notes on the provenance labels. | "Wireframe / app sketch" section, student journey |
| `wireframe-operations.png` / `.pdf` | Alerts, bus details, driver dashboard and profile at phone width, plus the admin workspace as a desktop window. | "Wireframe / app sketch" section, operations and roles |
| `block-diagram-system.png` / `.pdf` | System block diagram: browser clients, the Next.js application on Vercel (pages, client state, server route handlers), Supabase (Auth, Postgres with RLS, Realtime), the two public map services, the mail and identity providers, and where the 2025–26 route data enters. | "Block diagram" or "System architecture" section |
| `tracking-pipeline.png` / `.pdf` | The live-tracking signal path drawn as a circuit: the driver's phone, the eight server-side checks as switches in series, the SQL store, Realtime fan-out, the source selector between live and simulated positions, the ETA engine and the labels students see. | "Circuit" or "Data flow" section for a software project |
| `hardware-tracker-proposed.png` / `.pdf` | Wiring diagram for an optional fixed on-bus tracker (ESP32 + NEO-6M GPS + SIM800L, power and level shifting), stamped **PROPOSAL · NOT BUILT**, with the server change it would require. | Only if the report discusses a hardware option. BusTrack reads positions from the assigned driver's phone; nothing in this figure exists in the prototype. |

## Regenerating

```bash
bash scripts/browser/setup.sh                      # once per machine: headless Chromium under .cache/
mkdir -p .cache/figures && (cd .cache/figures && npm init -y >/dev/null && npm install roughjs@4.6.6 @fontsource/balsamiq-sans@5.3.0)
pip install pillow                                 # optional: palette-optimises the PNGs
export LD_LIBRARY_PATH="$PWD/.cache/browser/libs/lib:/tmp"
node scripts/figures/render.cjs                    # all figures
node scripts/figures/render.cjs tracking-pipeline  # one figure
FIGURE_SVG=1 node scripts/figures/render.cjs       # also write editable SVGs (fonts embedded for browsers)
```

`scripts/figures/lib.js` holds the drawing helpers (technical boxes and
arrows in Overpass; rough.js sketch primitives in Balsamiq Sans for the
wireframes). Each file in `scripts/figures/src/` describes one figure.
The sketch look is deterministic: rough.js is seeded, so re-rendering an
unchanged figure produces the same strokes.

## Conventions the figures follow

- Simulated, estimated and inferred data is labelled in words, as in the app.
- Contacts are placeholders (`transport.office@example.edu`, `+91 XXXXX XXXXX`).
- Route and stop names in the wireframes are illustrative; the real catalogue
  is `data/lords-routes-2025-26.json`.
- The hardware figure is indicative wiring for a report; pin functions and
  current limits must be checked against the module datasheets before anything
  is built.
