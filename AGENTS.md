# AGENTS.md

Full-stack monorepo (**Django + DRF** backend in `/backend`, **React + TypeScript** frontend in `/frontend`).

## Layered Instructions

- **Backend:** See `/backend/AGENTS.md` (`uv`, Django/DRF, `ruff`, `pytest`, `selectors.py`/`services.py`, `settings.py` rules).
- **Frontend:** See `/frontend/AGENTS.md` (feature-based architecture, `oxlint`, `tsc`, React/TS conventions).
- **Scaffolding note:** Static boilerplate (`manage.py`, default entrypoints) is excluded from routine refactoring; `settings.py` is in scope.

## Shared Engineering Principles

- **Strict DRY:** Deduplicate genuine repetition and keep API payload mapping (`snake_case` <-> `camelCase`) at one boundary layer.
- **SOLID:** Keep responsibilities separated, extend via interfaces/composables, honor contracts, split narrow types/serializers, and depend on abstractions.
- **Types & comments:** Enforce strict types across Python and TypeScript; write concise docstrings and comments explaining _why_ (invariants, edge cases, security), not syntax.
- **Environment files:** Never commit, print, or hardcode `.env` values; document new variables in `.env.example` and keep secrets out of client-side (`VITE_*`) bundles.

## API & Integration Rules

- **Prefix:** All endpoints live under `/api/v1/`.
- **Auth:** JWT stored in `HttpOnly` cookies (with `Secure`/`SameSite` flags, refresh/rotation handling, and CSRF protection where state-changing cookie requests apply).
- **CORS:** Configured in `/backend/config/settings.py` via `CORS_ALLOWED_ORIGINS` with credentialed requests enabled (`CORS_ALLOW_CREDENTIALS`).
- **Multi-tenancy & RBAC:** Every org, knowledge, and RAG operation must be scoped to the authenticated user's organization and permissions on the backend—never rely on frontend visibility.
- **RAG & AI safety:** Treat uploaded documents and retrieved chunks as untrusted input (prompt-injection risk); keep source citations distinct from generated prose and verify implementation status against the repo.

## Workflow & Supervised Updates

1. **Verify:** Run the relevant backend/frontend lint, typecheck, build, and test checks before finishing.
2. **Migrations & deps:** Never hand-edit existing migrations; ask before adding Python (`uv add`) or npm packages.
3. **Scope:** Stay within the task and respect module/feature boundaries.
4. **Supervised `AGENTS.md` edits:** Never update `AGENTS.md` files automatically. On important updates or architectural shifts, ask _"Should I add this update to `AGENTS.md`?"_, show the proposed diff, and apply only after approval.
