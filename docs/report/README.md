# Design Thinking Lab final report

`BusTrack-Design-Thinking-Lab-Report.docx` is the editable submission copy of
the team's Design Thinking Lab report in the department's "Final Report
Format 26-27" (cover, certificate, declaration, acknowledgement, abstract with
SDG mapping, contents, nine phase chapters, conclusion, references and
annexures). `BusTrack-Design-Thinking-Lab-Report.pdf` is the same report
rendered for printing, with roman page numbers for the front matter and
arabic numbers for the chapters.

The text lives in `scripts/report/content.py`; `scripts/report/build.py`
turns it into both files. Facts about the prototype come from this
repository; the design-thinking sessions come from the team's ProtoFest 2026
presentation. Figures come from `docs/figures/`, the prototype screenshots in
`screenshots/` were captured from a credential-free production build with
`scripts/browser/screenshot.cjs`, and `test-run.txt` is the Vitest output
reproduced in Annexure B.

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

- Paste the institute logo on the cover page (the format has one above the
  department line).
- Sections written from the presentation's summary rather than from session
  records: the interview guide and observation record (Annexure A), the idea
  evaluation scores (Table 4.1) and the testing narrative (Chapter 7, Annexure
  B.4). Check them against the team's activity sheets and photographs, and
  attach those sheets as the format requires.
- The Word contents list carries the PDF page numbers; after editing in Word,
  right-click it and choose "Update Field".
