# Design Thinking Lab final report

`BusTrack-Design-Thinking-Lab-Report.pdf` is the team's Design Thinking Lab
report laid out like the department's completed sample report (A4, Times New
Roman, 2 cm margins): cover with the institute logo, certificate, declaration,
acknowledgment, abstract, the "Sustainable Development Goals Mapped" icon
table, contents, chapters 1–9 with the format's standard headings (Objective /
Activities Performed (As Applicable) / … / Outcome of … Phase, each closing
with an "Evidence to be attached:" line). It is 25 pages long; chapters run
on from one another as in the sample, and there are no annexures. Front matter pages
are numbered in roman numerals and the chapters in arabic numerals, and the
contents page carries those numbers. `BusTrack-Design-Thinking-Lab-Report.docx`
is the same report as an editable Word file.

The text lives in `scripts/report/content.py`; `scripts/report/build.py`
turns it into both files. Facts about the prototype come from this
repository; the design-thinking sessions come from the team's ProtoFest 2026
presentation. Figures come from `docs/figures/`, the prototype screenshots in
`screenshots/` were captured from a credential-free production build with
`scripts/browser/screenshot.cjs`, and `test-run.txt` is the Vitest output
kept as the record of the automated run quoted in Chapter 7. `assets/` holds the institute logo and the 17 SDG
icons used on the cover and the SDG page (taken from the department's sample
report).

## Regenerating

```bash
pip install python-docx pymupdf pillow qrcode
mkdir -p .cache/report && (cd .cache/report && npm init -y >/dev/null && npm install @fontsource/tinos @fontsource/cousine)
bash scripts/browser/setup.sh                                   # headless Chromium for the PDF
export LD_LIBRARY_PATH="$PWD/.cache/browser/libs/lib:/tmp"
python3 scripts/report/build.py
```

To refresh the screenshots, build and start the app without credentials and run
`SHOT_VIEWPORT=1 SHOT_SCALE=2 node scripts/browser/screenshot.cjs http://localhost:3000 docs/report/screenshots home@390 ... driver@390!driver admin@1280!admin`,
then `python3 scripts/figures/optimize.py docs/report/screenshots/*.png`.

## Before submitting

- Sections written from the presentation's summary rather than from session
  records: the interview summary (Chapter 2), the idea evaluation scores
  (Table 4.1) and the testing narrative (Chapter 7). Check them against the
  team's activity sheets and photographs, and attach those sheets as the
  "Evidence to be attached" lines require.
- The Word contents list carries the PDF page numbers; after editing in Word
  the page breaks may move, so check them before printing.
