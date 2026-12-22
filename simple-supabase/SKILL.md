---
name: simple-supabase
description: Guide the user through a secure Supabase setup, including project, schema, row level security, keys, auth, and environment variables. Use when the user asks to set up, audit, or secure Supabase, or asks about RLS or key exposure. Not for ordinary queries in app code.
metadata:
  author: denniemok
  version: "1.6.1"
license: MIT
---

# Simple Supabase

Guide the user through setting up or auditing Supabase for an app. The user makes the dashboard changes. Give them one section at a time with the exact paths and values, wait for them to confirm, and verify when you can. If the dashboard or a command differs from this file, follow the official docs and say so. Never ask for keys, passwords, or tokens, and never print them.

## 1. Gather facts

Read the repo first (README, `.env.example`, existing SQL, client and server code), then ask only what is missing:

- What the data is, and who should read or write it
- Whether the browser talks to Supabase directly, or only a server does
- Whether users sign in, and whether sign-up is open or invite only
- Whether Supabase is required, or the app should still run without it

## 2. Project

1. Create the project in the dashboard and choose the region closest to the users or the server.
2. In the creation options:
   - Turn on Automatic RLS, so new tables get row level security enabled by default. It only applies to tables created afterwards, so still enable RLS on any existing table (section 5). It adds `public.rls_auto_enable()`, a `security definer` function that `anon` and `authenticated` hold execute on, which the Security Advisor flags, so revoke it. Leave the function itself alone, since Supabase manages it and the event trigger does not need the grant:

     ```sql
     revoke execute on function public.rls_auto_enable() from public, anon, authenticated;
     ```
   - Turn on the Data API, which `supabase-js` and the REST API need. Only leave it off if the app talks to Postgres directly through a connection string and never uses `supabase-js`.
   - Leave automatic exposure of new tables off (the Data API option that grants new tables to the API roles). Each table then needs explicit grants (section 5), so nothing is reachable by accident.
3. Free projects pause after about a week of inactivity, so note that for low-traffic apps.
4. Find the URL under Integrations, Data API, and the keys under Settings, API Keys.

## 3. Keys

| Key | Use | Exposure |
|-----|-----|----------|
| Publishable (`sb_publishable_...`) | Browser client, limited by RLS | Public, safe in the client bundle |
| Secret (`sb_secret_...`) | Trusted server only, bypasses RLS | Never in the client, never in the repo |

- Any variable with a client prefix (`VITE_`, `NEXT_PUBLIC_`, `PUBLIC_`) ends up in the browser. The secret key must never have one.
- Name variables by where they run, for example `SUPABASE_SECRET_KEY` on the server and `VITE_SUPABASE_PUBLISHABLE_KEY` in the frontend.
- Keep `.env.example` in sync with placeholder values, and keep real `.env` files out of git.
- The legacy `anon` and `service_role` JWT keys do the same jobs but are being retired, and they can no longer be rotated. Use the new keys, and once nothing uses the legacy ones, disable them. Creating new keys does not disable them.
- The new secret key is not a JWT. Calls from `pg_net` or Database Webhooks must send it in the `apikey` header, not `Authorization: Bearer`. An Edge Function called with it needs `verify_jwt = false` and must check the key in its own code.
- Use a separate secret key per backend, so a leak means replacing one. If one leaks, create a new key, update every deployment that used it, then delete the old one.

Which key does the work depends on the architecture:

- Client only (no backend): the browser uses the publishable key. Signed-in requests carry the user's token and run as `authenticated`, so RLS policies are the whole authorization layer.
- With a backend: prefer forwarding the user's token to Supabase, so queries run as `authenticated` and RLS still applies if server code misses a check. Keep the secret key for work that must cross users, such as cron jobs, admin tools, and webhooks.
- If the backend uses the secret key for everything, RLS is bypassed and all authorization lives in server code. Every query must scope itself to the current user. Still keep RLS on with no policies, and no `anon` or `authenticated` grants, so a leaked publishable key cannot skip the server.

## 4. Schema

- Keep the schema in a SQL file in the repo, such as `supabase/schema.sql`, and run it in the SQL editor.
- Make it safe to re-run: `create table if not exists`, `create index if not exists`.
- Add checks and constraints (`not null`, `check (... in (...))`), and indexes on columns you filter or sort by.
- Use `timestamptz` for times, and `jsonb` for flexible state.
- Once the project holds real data, change the schema through migrations (`supabase migration new`). Never edit one that has been applied, add a new one. Regenerate the TypeScript types (`supabase gen types`) after each.
- Wrap the per-table safety steps (enable RLS, then the revokes and grants of section 5 for who talks to the table) in one helper function and call it for every new table, so no table is missed.

## 5. Row level security

- Enable RLS on every table in the `public` schema, even with Automatic RLS on: `alter table public.<table> enable row level security;` It is harmless to repeat, and it keeps the schema file safe when run on another project.
- With RLS on and no policy, the publishable key and user tokens can read and write nothing. That is the safe default for tables only the secret key touches, since it bypasses RLS.
- Add a policy only when requests with the publishable key or a user's token must reach a table (from the browser, or from a backend that forwards the token), and scope it to the user, for example `using ((select auth.uid()) = user_id)`.
- Never write `using (true)` on a table with private data.

Grants decide which roles can touch a table at all, and RLS decides which rows. With automatic exposure off, grant only the role that actually reaches each table, in the schema file next to the table. Pick by who talks to the table:

```sql
-- Requests carry the user's token, from the browser or a forwarding backend (RLS policies scope the rows):
revoke all on public.<table> from anon;
grant select, insert, update, delete on public.<table> to authenticated;

-- Only the server touches it, with the secret key (browser uses the publishable key for auth only):
revoke all on public.<table> from anon, authenticated;
grant select, insert, update, delete on public.<table> to service_role;
```

- Grant `anon` only for data that is meant to be public, and only `select`. The table also needs a `select` policy for `anon`, or RLS returns no rows.
- Grant `service_role` only on tables that server code reaches with the secret key. It bypasses RLS, so an unused grant only widens the damage if the key leaks. The dashboard Table Editor and SQL editor run as `postgres`, so they work without it.
- Grant only the actions the app uses, for example skip `delete` if rows are never deleted.
- With automatic exposure on, `anon` and `authenticated` get every table, and RLS with no policy is the only thing stopping them. That works, but one table with RLS off is then fully readable with the public key. Explicit grants add a second layer.

RLS only protects tables. The publishable key is public (it sits in the bundle when it is in a `NEXT_PUBLIC_` or `VITE_` variable), so anything in an exposed schema that it can reach is public too:

- Views run with their owner's rights by default, so a view can bypass the RLS of the tables under it. Create views with `security_invoker = true`, or keep them out of the exposed schema.
- Materialized views have no RLS at all. Keep them out of the exposed schema.
- Functions in `public` can be called through the API. A `security definer` function runs with its owner's rights and can bypass RLS, so avoid it unless needed, and set `search_path = ''` on it.
- Postgres grants execute on every new function to `PUBLIC`, which includes `anon`. Revoking from `anon` alone does nothing, so revoke from `public` too, then grant back only the role that should call it:

  ```sql
  revoke execute on function public.<fn>() from public, anon, authenticated;
  grant execute on function public.<fn>() to authenticated;  -- only if the browser calls it

  -- Stop functions created later from being callable by everyone.
  -- The first line must not say "in schema", or it has no effect:
  alter default privileges revoke execute on functions from public;
  alter default privileges in schema public revoke execute on functions from anon, authenticated;
  ```

  The first line covers functions in every schema, so grant execute on each RLS helper to the roles whose queries use it.

### Exposed and private schemas

A schema is exposed when it is listed under Exposed schemas in the Data API settings. Only exposed schemas are reachable through the Data API. `private` is just a convention, any unexposed schema works the same way.

- Policies, triggers, and other SQL can still use objects in a private schema, for example `using ((select private.is_admin()))`. The policy runs as the caller, so grant `authenticated` usage on the schema and execute on that helper.
- Place objects by who calls them:

  | Object | Schema |
  |--------|--------|
  | Tables, views, and RPC functions the browser queries | `public`, with RLS, `security_invoker` views, and `security invoker` functions |
  | RLS helpers, trigger functions | `private` |
  | `security definer` functions | `private`, with `search_path = ''` |
  | Internal tables (audit logs, job queues) | `private` |

- A `security_invoker` view in `public` over a table in `private` runs as the caller, so grant `select` on the table to `authenticated`. The view itself does not need `usage` on the schema. The table is still not reachable through the API, since its schema is not exposed.
- The secret key bypasses RLS, not exposure. Through the Data API it cannot reach an unexposed schema. A server that needs a private schema either connects to Postgres directly, or keeps those tables in a separate schema, such as `internal`, that is exposed and granted to `service_role` only:

  ```sql
  grant usage on schema internal to service_role;
  grant all on all tables in schema internal to service_role;
  alter default privileges in schema internal grant all on tables to service_role;
  revoke all on schema internal from anon, authenticated;
  ```

  Then call it with `supabase.schema('internal').from('<table>')`. Once exposed, only the grants protect it, so do not skip the revoke. Leave `private` unexposed, since RLS helpers there need grants to `authenticated`.

## 6. Auth

- Create users under Authentication, Users, or enable the sign-in methods the app needs.
- For an invite-only app, turn off public sign-ups.
- Verify the user's token on the server, and check their role or an email allowlist there. Never trust a client-side check alone.
- Set the site URL and redirect URLs under Authentication, URL Configuration, for every environment.

For roles (admin, editor, and so on), keep them in a roles table keyed by `user_id`, or in `app_metadata` set by the server. Use both layers:

- Server: decide which actions a user may take, and enforce business rules (plan limits, who can invite).
- RLS: decide which rows a user may touch, as the last line of defense. A policy can read the roles table, as long as users have a select grant and a policy to read their own row in it:

  ```sql
  using (exists (
    select 1 from public.user_roles
    where user_id = (select auth.uid()) and role = 'admin'
  ))
  ```

  For heavy use, a Custom Access Token Hook can put the role in the JWT, so policies read `auth.jwt()` instead of querying the table each time. The claim only updates when the token refreshes, so a removed role keeps working until then. Query the table where revocation must be instant.

## 7. Storage (if used)

- Buckets are private by default. Make one public only for content that is meant to be public.
- Add storage policies for who can upload, read, and delete.

## 8. App behavior

- If Supabase is optional, detect a missing config and fall back gracefully instead of crashing.
- Reuse one client in the browser. On a server that handles user sessions, create a new client inside each request, or one user's session can leak into another's.
- Handle errors from every query, and do not log secrets.
- Select only the columns the screen needs, for example `.select('id, title, status')` instead of `.select('*')`. Skip large `jsonb` or text columns in list views and fetch them when a single row opens, so payloads stay small.

## 9. Before real data

- Turn on MFA for every account that can open the dashboard, and keep the org members few.
- Under Database settings, enforce SSL, and use Network Restrictions to allow database connections, direct and pooled, only from your servers' and office IPs. They do not cover the HTTPS APIs. This needs hosts with fixed outbound IPs, so serverless hosts may have to skip it.
- Backups: the Free plan has no automatic backups, so export your own. `supabase db dump` alone saves only the schema, so also run it with `--data-only` for the rows and `--role-only` for custom roles. Paid plans keep daily backups for a limited number of days, and they cover the database only, not Storage files. Point-in-time recovery is a paid add-on. Keep your own copy outside Supabase, and test one restore into a scratch project with the same region and Postgres major version before the data matters, and check that the rows are there.
- Connections: the pooler has a client limit per compute size. Add up what the server, workers, and scripts hold, and leave room for a deploy, when old and new processes overlap.
- Small computes have a disk IO budget that bursts and then drains. Run heavy jobs (imports, backfills, backups) off-hours, and watch Observability. Find slow queries in Query Performance before adding indexes.

## 10. Verify

- After running the schema, open Advisors, Security Advisor in the dashboard, and click Rerun linter. Fix every error, and fix or knowingly accept each warning. Common ones:
  - `rls_auto_enable` callable by `anon` or `authenticated`: revoke its execute (section 2).
  - Leaked password protection disabled: turn it on under Authentication if the plan allows it. On the Free plan, accept it.
- Check the Performance Advisor too, for missing indexes and slow policies.
- Check grants and RLS in the SQL editor. Expect only the roles and actions from section 5, and `rowsecurity` true on every table:

  ```sql
  -- What each role can really do, including through grants to PUBLIC
  select c.relname, r.role, p.privilege
  from pg_class c
  cross join unnest(array['anon', 'authenticated', 'service_role']) as r(role)
  cross join unnest(array['select', 'insert', 'update', 'delete']) as p(privilege)
  where c.relnamespace = 'public'::regnamespace
    and c.relkind in ('r', 'p', 'v', 'm', 'f')
    and has_table_privilege(r.role, c.oid, p.privilege)
  order by 1, 2, 3;

  select tablename, rowsecurity
  from pg_tables
  where schemaname = 'public';
  ```

  Look for rows that section 5 does not call for, above all for `anon`.
- List the functions `anon` can call. Expect none, or only ones meant to be public:

  ```sql
  select p.proname, p.prosecdef as security_definer
  from pg_proc p join pg_namespace n on n.oid = p.pronamespace
  where n.nspname = 'public'
    and has_function_privilege('anon', p.oid, 'execute');
  ```
- With only the publishable key, query a private table through the REST API. Expect an empty result or a permission error, never rows. Do the same for every view, and try calling each function.
- Sign in as a normal user and confirm they cannot read another user's rows.
- Check the built client bundle for the secret key. It must not appear.
- Run the app once with Supabase unconfigured, if it is meant to work that way.

## Common traps

- Policies: `using` filters the rows a user can read or change, `with check` validates rows they write. An update needs a select policy too. Write `(select auth.uid())` instead of `auth.uid()` for speed, and index the columns that policies use.
- Never authorize from `user_metadata`, users can edit it. Use `app_metadata` set on the server, or a roles table.
- On the server (Next.js), verify the user with `getClaims()`, which checks the token's signature. Never trust `getSession()` there, since it reads the cookie without verifying it. Use `getUser()` when you need the current user record.
- Anyone can sign up with the publishable key even if the UI hides the form. Turn off sign-ups and anonymous sign-ins if they are not wanted.
- The built-in email sender is for testing and heavily rate limited. Set up custom SMTP before launch.
- The REST API returns at most 1000 rows by default, with no error. The limit is Max rows in the Data API settings. Paginate with `.range(from, to)` on a stable, unique order, with pages no larger than that limit, until a page comes back short, or data will silently go missing. Raising the limit only delays the problem.
- Serverless hosts (Vercel, Next.js) that connect to Postgres directly should use the pooled connection string, or connections run out.
- To store a profile per user, use a trigger on `auth.users` that inserts into a `public` table. This is a fair use of `security definer`, with a fixed `search_path`.
- Realtime and Storage have their own access rules. Add policies, and use private channels and buckets for private data.
- Keep dev and prod as separate projects, and change the schema only through the schema file or migrations.

## Checklist

- Schema in the repo and safe to re-run
- Automatic RLS, Data API, and automatic table exposure chosen at project creation
- RLS on for every public table, no `using (true)` on private data
- Explicit grants per table, no `anon` on private data, no unused `service_role`
- Views use `security_invoker`, no materialized views in exposed schemas
- Functions are not needlessly `security definer`, and execute is revoked from `public` where the browser should not call them
- Helpers, trigger functions, and internal tables in an unexposed schema
- Secret key server only, publishable key in the client
- `.env.example` complete, real env files ignored by git
- Auth URLs, sign-up setting, and server-side token checks set
- MFA, SSL enforcement, and network restrictions on, and one restore tested
- Security Advisor clean, or only knowingly accepted warnings left
- Verification steps pass
