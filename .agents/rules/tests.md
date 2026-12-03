---
trigger: glob
description: "How BusTrack's Vitest suites are structured and the jsdom and PGlite gotchas"
globs: "tests/**, vitest.config.ts"
---
# BusTrack test rules

- Vitest 4 with jsdom, Testing Library and `@testing-library/jest-dom`. `tests/setup.ts` installs an immediate `IntersectionObserver` (Motion in-view), a `ResizeObserver` stub and `window.matchMedia`; extend the shims there, not per test file.
- Components that use `next/navigation` need `vi.mock("next/navigation", ...)` returning `useRouter`, `usePathname` and `useSearchParams`. Screens that read the session mock `@/state/app-provider` or render inside `AppProvider`; `tests/support/session.ts` builds a fake Supabase session.
- Tests assert on user-facing copy on purpose (provenance labels, headline, placeholder contacts, TGSRTC attribution). When copy changes, change the test in the same commit and keep its intent, for example "states plainly that positions are not live".
- `tests/sql-migrations.test.ts` runs the real SQL in PGlite: schema, RLS behaviour (a student cannot promote themself; the database owner can bootstrap roles by design) and trip functions. Add cases for new SQL.
- The security suites (`api-security`, `gps-corridor`, `location-read`, `auth-role`, `trip-transitions`) encode the GPS and role invariants; a change that makes them fail is almost certainly wrong, so fix the change, not the test.
- `tests/design-tokens.test.ts` and `tests/motion-components.test.tsx` guard the design system and reduced-motion behaviour; `tests/public-homepage.test.tsx` guards the headline word clipping and the absence of stat tiles, eyebrows and accent words.
- Run `npx vitest run tests/<file>` while iterating and the whole `npm test` (about 25 s) before finishing. Never leave `.only` in a committed test.
