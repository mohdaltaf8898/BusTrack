---
name: verify
description: Run BusTrack's full verification (typecheck, lint, the Vitest suite, a credential-free production build) and report pass or fail with the first failure's details. Use before declaring any change done, before committing, and whenever asked whether the project is healthy.
---
# Verify BusTrack

Run from the repository root, in this order. Stop at the first failure, fix it, and start again from step 1.

1. `npm run typecheck`
2. `npm run lint`
3. `npm test` (expect every file to pass; the suite has 137 tests and takes about 25 seconds)
4. `NEXT_PUBLIC_SUPABASE_URL=https://fake.supabase.co NEXT_PUBLIC_SUPABASE_ANON_KEY=fake-anon-key npm run build`
   Do not run this while `npm run dev` is up; they share `.next/`. On Windows PowerShell set the two variables with `$env:NAME = "value"` first.

For UI changes, also start the built app (`npm run start`) and open `/`, `/login` and `/dashboard` at 390px and 1280px: no horizontal overflow, provenance labels present ("Simulated", "Estimated", "No map position"), no body text under 12px, nothing hidden behind the bottom navigation or the Track sheet. If `scripts/browser/setup.sh` has been run on this machine, run the `/design-check` skill as well.

Report, in this order: the result of each of the four commands, the test count, the pages and widths you looked at, and anything you could not verify (for example the hosted Supabase project, email delivery, iPhone Safari, real GPS). Never report a step as passed that you did not run.
