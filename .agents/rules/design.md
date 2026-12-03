---
trigger: glob
description: "Visual, motion and copy rules for BusTrack UI files, condensed from DESIGN.md"
globs: "app/**/*.tsx, app/**/*.css, components/**/*.tsx, tailwind.config.ts, lib/motion.ts, lib/gestures.ts"
---
# BusTrack UI rules

`DESIGN.md` explains the reasoning; these are the checks to apply while editing.

## Type and colour
- Overpass only (`--font-app`), self-hosted from `app/fonts/` through `next/font/local` in `app/layout.tsx`. Do not add Google Fonts or Inter. If the woff2 is ever regenerated, run `python3 scripts/fonts/patch-overpass.py`: the upstream file renders the middle dot at zero width.
- Headings semibold with tight tracking; body 14–16px; secondary text 12px; 11px only for numeric badges and the bottom-navigation labels. Numbers that change (ETAs, clock times, counts, percentages) use `tabular-nums`.
- Colours come from `app/tokens.css` through Tailwind (`brand-*`, `navy-*`, `slate-*`). `slate.500` is overridden to `#5f6e84` so it clears 4.5:1; never use `text-slate-400` for text; the unread badge is `bg-red-600`. Emerald, amber and rose mean state, never decoration.
- `h1`–`h3` get `text-wrap: balance` and `p`/`li` get `text-wrap: pretty` globally. Cap explanatory paragraphs around `max-w-[60ch]` or `max-w-md` so lines stay under 80 characters on desktop.

## Layout and surfaces
- One frame per surface: no card inside a card. Inside a `Card`, group with hairlines (`border-t border-slate-100 pt-4`), tinted rows or spacing. `Alert` is tinted and borderless; the Leaflet map is an inset panel (`rounded-2xl bg-[#eaf1f8]`), not a bordered card; `EmptyState` is a plain icon plus two paragraphs.
- Glass (`.glass`, `.glass-strong`, `.glass-dark`, `.glass-edge`; `Card tone="glass"`, `Button variant="glass"`) is for chrome that floats over something: headers, bottom navigation, sheets, map chips, the sign-in card. Never on plain canvas and never to encode state. The `.glass*` classes live in the Tailwind components layer, so any `bg-*` utility overrides them. An ancestor with `opacity < 1`, a `filter` or a mask becomes the backdrop root and kills the blur, which is why the CSS entrances use `animation-fill-mode: backwards`.
- Mobile first: 320–390px must have no horizontal overflow; principal tap targets are at least 44px; phones get the bottom navigation and `safe-bottom`. Leaflet controls and chips move up by `--map-inset-b` when a sheet covers the map; never hide the attribution.

## Copy
- Plain, active sentences. No eyebrow or kicker labels, no all caps, no stat strips, no single accent-coloured words in headlines, no "→" or arrow icons on buttons and links, no middle dots as separators in prose (use commas or sentences), no em-dash runs, no "actually", "truly" or "honest" self-description, no "not X but Y" framing.
- Provenance words are mandatory and tested: "Simulated", "Estimated", "Inferred geometry", "No map position", "Last known position", "Schematic, not to scale", "2025–26".
- One name per action through a flow: "Create a student account", "Sign in", "Select route", "Track".
- Ellipsis is "…", ranges use "–", every time, date, distance and ETA string comes from `lib/format.ts` (Asia/Kolkata, 12-hour clock).

## Motion and gestures
- `motion` under `LazyMotion strict`: import `m` from `motion/react` (never `motion.*`); durations, easings and springs come from `lib/motion.ts` (`DURATION`, `EASE_OUT`, `SPRING`, `TAP_SOFT`). Hovers run 150–300ms with `transition-colors` or `transition-transform`, never `transition-all`.
- Reduced motion is honoured three ways and all must stay: `MotionConfig reducedMotion="user"`, `useReducedMotion()` guards in JS, and the CSS media query that zeroes the keyframes.
- LCP content (hero headline, auth card) enters with CSS keyframes (`animate-word-rise`, `animate-rise`) so it is visible before hydration; never give it an inline `opacity: 0` initial state. The hero headline words are clipped in `span.overflow-hidden` elements and the spaces must sit between those spans (a test enforces it).
- Scroll-triggered reveals exist only for the hero entrance and the route-timeline draw; section text and card grids render immediately. Count-up is only for ETA digits and alert counts.
- Gestures: `SwipeRow` (swipe actions), `DragSheet` (absolute inside the map container; publishes its peek height), `PullToRefresh`, swipeable route cards. Every gesture has a button or keyboard equivalent. No `drag="y"` on scroll containers; drag handlers keep a `dragging` ref plus an `onClickCapture` guard; overlays portal to `body`; `layoutId` values come from `useId()`; `SwipeRow` foregrounds stay opaque.

## Leaflet
- One `LiveMap` per page, SVG renderer (`preferCanvas: false`; the canvas renderer races on teardown). Numbered stop markers, a college marker, a bus marker with bearing. When tiles fail, the schematic fallback appears with an explicit "tiles unavailable" message. The tooltip arrow in `app/globals.css` is a CSS triangle and carries an inline Impeccable waiver; it is the only accepted one.

## Before you finish a UI change
1. `npm test` (copy assertions) and the credential-free build.
2. Look at 390px and 1280px, with and without reduced motion.
3. If a headless Chromium is available, run the `/design-check` skill and get to zero primary findings.
