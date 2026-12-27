# AGENTS.md

Full-stack monorepo (**Django + DRF** backend in `/backend`, **React + TypeScript** frontend in `/frontend`).

## Layered Instructions

- **Backend:** See `/backend/AGENTS.md` (`uv`, Django/DRF, `ruff`, `pytest`)
- **Frontend:** See `/frontend/AGENTS.md` (React/TS, `oxlint`, `tsc`, DESIGN.md)

## Verified Technology Stack

- **Backend:** Python 3.14, Django, Django REST Framework, `uv`, `ruff`, `pytest`, Simple JWT (dependency only)
- **Frontend:** React 19, TypeScript, Vite, Tailwind CSS v4 (color tokens in `src/index.css`)
- **No domain applications implemented yet** — skeleton setup only; AGENTS.md will be updated as features are built

## Shared Engineering Principles

- **Strict DRY:** Deduplicate genuine repetition; centralize API payload mapping at one boundary layer
- **SOLID:** Keep responsibilities separated, extend via interfaces/composables
- **Types & comments:** Annotate public functions/methods/serializers with return types; concise docstrings explaining invariants/edge cases/security
- **Environment files:** Never commit, print, or hardcode `.env` values; document new variables in `.env.example`; keep secrets out of `VITE_*` bundles

## Known Project Constraints

- No API v1 endpoints implemented yet; routing exists in skeleton only
- No database models or migrations beyond initial scaffold
- Authentication: Simple JWT dependency configured; no cookie auth flow wired
- CORS: No CORS configuration present in skeleton
- Multi-tenancy and RBAC: planned, not yet implemented
- AI/RAG pipeline: not yet implemented; documents treated as untrusted input (per task spec)
- Permission-aware retrieval: mandatory security requirement when RAG is implemented

## Workflow & Supervised Updates

1. **Verify:** Run `uv run ruff check . && uv run ruff format --check .` and `uv run pytest` (backend); `npx oxlint` and `npx tsc --noEmit` (frontend) before finishing
2. **Migrations:** Never hand-edit existing migrations; generate new ones with `uv run python manage.py makemigrations` (when apps created)
3. **Scope:** Stay within the task and respect module/feature boundaries
4. **Supervised `AGENTS.md` edits:** Never update automatically; on important changes, ask _"Should I add this update to `AGENTS.md`?"_, show proposed diff, apply only after approval
5. **Dependencies:** Ask before adding packages with `uv add` or `npm install`

## Relevant Existing Files

- `/backend/AGENTS.md` — Django/DRF specific conventions
- `/frontend/AGENTS.md` — React/TS specific conventions
- `/frontend/DESIGN.md` — Color tokens and design system
- `ai-context/QUICK_CONTEXT.md` — Minimal project context (read first for fresh sessions)
- `ai-context/CONTEXT_INDEX.md` — Progressive context-loading hierarchy
