# BusTrack: instructions for coding agents

Read this file before changing anything. `DESIGN.md` (visual system) and `docs/` (setup, auth, email, GPS, security, testing, deployment) hold the detail; this file holds the rules that must not be re-litigated. Scoped rules live in `.agents/rules/` (loaded when you touch matching files) and step-by-step procedures in `.agents/skills/` (`/verify`, `/design-check`, `/db-migration`).

## What this is

A mobile-first web app that tells students of Lords Institute of Engineering and Technology, Hyderabad, which college bus route serves their stop and roughly when it arrives. The published 2025–26 pickup list (16 routes, 154 stops) is real. Vehicle positions, ETAs and alerts are **simulated** unless an authorised driver is sharing device GPS through the validated API. The product's whole credibility rests on never blurring that line.

`/` is the only public page. `/login`, `/signup`, `/auth/callback`, `/auth/set-password` are the auth screens. Everything under `app/(app)/` (`/dashboard`, `/track`, `/routes`, `/notifications`, `/bus-details`, `/profile`, `/driver`, `/admin`) requires a Supabase session via `components/require-auth.tsx`. Roles (`student` | `driver` | `admin`) come from `public.profiles` and are re-checked server-side on every privileged API call.

## Non-negotiables

1. **Label provenance in text, always.** Simulated positions, estimated times, inferred (OSRM/OpenStreetMap) geometry, stops without coordinates, stale or last-known locations and schematic fallbacks must say so in words next to the data, not only by colour or icon. Never describe anything as "live" or "real-time" unless `dataMode === "live"` from a driver's device.
2. **Published times are historical.** Stop order and times come from the 2025–26 document (`data/lords-routes-2025-26.json`). They are not a timetable promise; keep the "confirm with the transport office" caveats. 37 stops have no reliable coordinates: say so ("No map position", "pending"), never invent latitude/longitude. "The routes are the same as 25–26" confirms the route list only, not coordinates, times or a traced path.
3. **GPS privacy.** Only an authorised, assigned driver with an active trip and sharing switched on can publish a location, and only through `/api/locations` (server-validated: role, assignment, trip, timestamp age, Hyderabad service area, distance from a *verified* route corridor, re-checked under row locks). Opening a student page must never request or obtain a driver's GPS. Do not weaken `lib/server/*`, RLS or the migrations.
4. **No demo mode, no credential-free fallback, no role shortcuts.** Sign-up is public but can only ever create a `student`. Never add a way to choose a role in the browser or trust `user_metadata` for it.
5. **Secrets stay server-side.** `SUPABASE_SERVICE_ROLE_KEY` is server-only: never `NEXT_PUBLIC_`, never committed, never printed in chat or logs. `.env.local` is gitignored. Never fabricate credentials, vehicle records, driver identities, phone numbers or working SMS/WhatsApp; contacts stay placeholders (`transport.office@example.edu`, `+91 XXXXX XXXXX`) until the transport office confirms them.
6. **Preserve what works.** Backend, auth flow, schemas, API contracts and route data are not rewritten casually. Schema changes are new timestamped files in `supabase/migrations/`; the hosted project already has every existing migration and the seed applied, so never re-run them, never reseed, never delete rows automatically.
7. **No paid services, no casual dependencies.** Public OSRM and OSM tiles have no SLA; keep the schematic and straight-line fallbacks working. Add an npm package only with a clear reason and a pinned, compatible version.
8. **Ship tested work, not plans.** Inspect the code before changing it, make the change, run the checks below, fix what breaks (including tests that assert on copy you changed), then report what was verified and what was not.

## Stack

Next.js 15.5 (App Router), React 19, TypeScript 5.8 (strict), Tailwind CSS 3.4, Motion 14 (`motion`, loaded through `LazyMotion strict`), Lucide icons, Leaflet 1.9 with OpenStreetMap tiles, Supabase JS 2.57 (Postgres, Auth, Realtime), Vitest 4 with Testing Library and PGlite for SQL tests. Node 22 (20.9+ and 24 accepted). Hosted on Vercel.

## Commands

```bash
npm ci                     # install; the lockfile is authoritative
npm run dev                # http://localhost:3000 (needs .env.local, see docs/SETUP.md)
npm run typecheck          # tsc --noEmit
npm run lint               # next lint
npm test                   # vitest run (137 tests, about 25 s)
npm run build              # production build
npm run check              # typecheck + test + build
# production build without credentials (use this in CI and agent sessions):
NEXT_PUBLIC_SUPABASE_URL=https://fake.supabase.co NEXT_PUBLIC_SUPABASE_ANON_KEY=fake-anon-key npm run build
```

Never run `next build` while `next dev` is running; they share `.next/`. Restart `npm run start` after rebuilding.

## Map of the repo

- `app/page.tsx`, `components/home/*`: public homepage. `app/login`, `app/signup`, `app/auth/*`, `components/auth/*`: auth screens.
- `app/(app)/*`: signed-in screens inside `components/app-shell.tsx`. `app/api/*`: route handlers (`locations`, `trips`, `admin`, `road-route`, `config`).
- `state/app-provider.tsx`, `lib/app-reducer.ts`, `lib/selectors.ts`: client state (selected route and stop, session, backend data, Realtime, simulation tick).
- `lib/geo.ts`, `lib/eta.ts`, `lib/simulation.ts`, `lib/road-routing.ts`, `lib/route-builder.ts`: geometry, estimates, simulated movement. `lib/server/*`: token verification, GPS validation, rate limiting for the API.
- `data/lords-routes-2025-26.json` → `data/routes.ts`: the catalogue. `scripts/generate_seed.py` regenerates `supabase/seed.sql` from it.
- `components/ui/*`: primitives (`Button`, `Card`, `Badge`, `Alert`, `EmptyState`, `Dialog`, `Sheet`, `DragSheet`, `Tabs`, form controls). `components/motion/*`, `lib/motion.ts`, `lib/gestures.ts`: motion and gesture layer. `components/maps/*`: Leaflet map and schematic fallback.
- `app/tokens.css`, `tailwind.config.ts`, `app/globals.css`, `app/fonts/`: design tokens, Tailwind mapping, global CSS, self-hosted Overpass.
- `supabase/migrations/*.sql`, `supabase/seed.sql`: schema, RLS, trip functions, GPS guard. `tests/sql-migrations.test.ts` runs them in PGlite.
- `tests/*`: Vitest suites; `tests/setup.ts` holds the jsdom shims. `scripts/browser/*`: headless design checks. `scripts/figures/`: generates the report figures in `docs/figures/` (wireframes, block diagram, tracking path, proposed hardware). `scripts/fonts/patch-overpass.py`: regenerates the font file. `docs/*`, `DESIGN.md`: documentation.

## Conventions

- **Design.** `DESIGN.md` is the source of truth and `.agents/rules/design.md` summarises it. In short: a quiet, honest utility; Overpass type; brand blue on white with navy ink; no eyebrow labels, stat strips, accent-coloured headline words, arrows on buttons or middle-dot meta strings; no body text under 12px; one frame per surface; glass only for chrome; motion is one orchestrated moment with reduced motion honoured; mobile first with no horizontal overflow at 320–390px.
- **Code.** `@/` imports, `cn()` from `lib/utils.ts` for class merging, Tailwind utilities over custom CSS, Lucide icons (never emoji), dates and numbers through `lib/format.ts`, copy in plain active voice. Client components declare `"use client"`. Motion components import `m` from `motion/react`, never `motion.*`, because of `LazyMotion strict`.
- **Tests.** Add or update tests with every behaviour or copy change. Components that use `next/navigation` need `vi.mock("next/navigation", ...)` with `useRouter`, `usePathname` and `useSearchParams` (see `tests/public-homepage.test.tsx`).
- **Git.** Small, descriptive commits. Current work is on branch `arena/bdba7ed6-bustrack`, which is what production is deployed from; `main` still holds only the initial commit. Never rewrite history.
- **Tooling that lives in the repo.** `.vscode/` (extensions, settings, debug configs), `.agents/` (these rules and skills), `scripts/browser/` (Impeccable scan and screenshots; binaries install into the gitignored `.cache/`).

## Environment and deployment

- `.env.local`: `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY` (server only), `NEXT_PUBLIC_SITE_URL`. Without them the app serves only the homepage and auth screens and `/api/config` reports `unconfigured`.
- Hosted Supabase project ref `tshpnbrulzjuhkjuexep`: schema and seed applied, email confirmation on, Google provider enabled, custom SMTP through Brevo, redirect allow-list includes `http://localhost:3000/**`.
- Vercel project `bustrack` (team `altaf12`), production `https://bustrack-eight.vercel.app`; environment variables are set in Vercel for production. See `docs/DEPLOYMENT.md`. Deployment is authorised; spending money is not.

## Known open issues

- Confirmation and reset emails through Brevo SMTP have not been confirmed delivering. The diagnosis and fixes are in `docs/EMAIL.md`; the app already shows a specific "mail relay refused" message when GoTrue fails to send.
- Real device GPS, hosted Realtime and iPhone Safari rendering have not been verified end to end (`docs/REAL_GPS.md`, `docs/VERIFICATION.md`). The API rate limiter is in-memory, so it is per instance.
- `main` on GitHub has not been updated with the branch work.

## Definition of done

`npm run typecheck`, `npm run lint`, `npm test` and the credential-free `npm run build` pass; no horizontal overflow at 390px; provenance labels intact; docs and tests updated with the change; nothing secret in the diff; the report says what was and was not verified.
