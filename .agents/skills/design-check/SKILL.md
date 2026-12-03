---
name: design-check
description: Audit BusTrack's rendered pages with the Impeccable detector and full-page screenshots in a headless Chromium, then fix findings according to DESIGN.md. Use after visual changes, when asked to review UI quality, or when a page looks off at phone width.
---
# Design check

## One-time setup (Linux or macOS, Node 22)
`bash scripts/browser/setup.sh` installs playwright-core, a headless Chromium and the Impeccable CLI under the gitignored `.cache/`. On Linux export `LD_LIBRARY_PATH="$PWD/.cache/browser/libs/lib:/tmp"` before running the scripts. Nothing is installed into the project's `package.json`; keep it that way (an `npm install` from a folder without its own `package.json` lands in the project).

## Procedure
1. Build and serve without credentials:
   `NEXT_PUBLIC_SUPABASE_URL=https://fake.supabase.co NEXT_PUBLIC_SUPABASE_ANON_KEY=fake-anon-key npm run build && npm run start`
2. Scan: `node scripts/browser/impeccable-scan.cjs http://localhost:3000` runs the default set (home, login, dashboard, routes, track, notifications at 390px and some at 1280px). Name pages to narrow it, for example `home@390 dashboard@1280 track@390 profile@390`. Signed-in pages use a seeded fake session; Supabase, tiles and OSRM are intercepted.
3. Screenshots: `node scripts/browser/screenshot.cjs http://localhost:3000 .cache/shots home@390 login@390 dashboard@390 track@390`, then open the PNGs and read them like a user would. The script also prints horizontal overflow per page; it must be 0px.
4. Fix findings by the rules in `DESIGN.md` ("Skills review" section) and `.agents/rules/design.md`: contrast at least 4.5:1, no text under 12px, at most about 80 characters per line, no nested cards, no kicker labels, no occluded text, no icon tiles stacked on headings. The only accepted inline waiver is the Leaflet tooltip triangle in `app/globals.css`.
5. Re-run until the scan prints `0 of N pages have primary findings`, then run `/verify`.

## Tool quirks
- Impeccable's direct URL mode times out in sandboxes; the script drives it over CDP and launches one browser per page because the detector closes the browser it attaches to. `--viewport` is not allowed with `--cdp`. Findings print to stderr and exit status 2 means findings.
- The detector reads `DESIGN.md` for the project's declared fonts and colours, so keep that file accurate when tokens change.
