---
name: db-migration
description: Add a Supabase schema change to BusTrack safely with a new timestamped SQL migration, PGlite test coverage, type and API updates, documentation, and the separate one-time hosted apply step. Use whenever tables, columns, policies, functions or grants need to change.
---
# Add a database migration

1. Create `supabase/migrations/<YYYYMMDDHHMMSS>_bustrack_<topic>.sql` using the current UTC time. Make it idempotent (`if not exists`, `create or replace`, `drop policy if exists` before `create policy`), include RLS policies and grants for every new object, and never modify an existing migration file.
2. If the change needs seed data, edit `data/lords-routes-2025-26.json` or `scripts/generate_seed.py` and run `python3 scripts/generate_seed.py`. The seed stays insert-only; it must not overwrite or delete existing rows.
3. Extend `tests/sql-migrations.test.ts`, which loads every migration plus the seed into PGlite: assert the new table, column, policy or function behaves as intended, including the negative case (for example a student cannot do it, a driver cannot write for another bus).
4. Update `lib/types.ts`, `lib/backend-mapping.ts` and any route handler or client query that reads or writes the new shape, with input validation in `lib/validation.ts`. Keep the GPS invariants from `.agents/rules/data-auth-api.md` intact.
5. Run `/verify`.
6. Document the file in `docs/SETUP.md` section 1 (the ordered list of migrations) and, if deployment steps change, in `docs/DEPLOYMENT.md`.
7. Applying to the hosted project (ref `tshpnbrulzjuhkjuexep`) is a separate, explicit step for a human or an authorised session: run only the single new file, once, in the Supabase SQL editor or with `supabase db push`, and confirm the result. Never re-run earlier migrations or the seed on the hosted project, and never run anything destructive without a backup and explicit approval.
