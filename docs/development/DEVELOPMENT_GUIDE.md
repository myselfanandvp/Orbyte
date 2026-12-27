# Development Guide — Orbyte

## Commands

### Backend

| Command | Description |
|---|---|
| `uv sync` | Sync Python dependencies from `uv.lock` |
| `uv run python manage.py migrate` | Run database migrations |
| `uv run python manage.py createsuperuser` | Create admin user |
| `uv run python manage.py runserver` | Start development server |
| `uv run ruff check .` | Lint Python code |
| `uv run ruff format .` | Format Python code |
| `uv run pytest` | Run backend tests |
| `uv run pyright` | Typecheck (if configured) |

### Frontend

| Command | Description |
|---|---|
| `npm install` | Install JavaScript dependencies |
| `npm run dev` | Start Vite development server |
| `npm run build` | Build for production |
| `npx tsc --noEmit` | Typecheck TypeScript |
| `npx oxlint` | Lint with oxlint |
| `npm test` | Run frontend tests |

### Monorepo

| Command | Description |
|---|---|
| N/A | Backend and frontend have separate package management |
| N/A | No root-level commands; each app managed independently |

## Environment Setup

### Backend

1. Ensure `.env` file exists with required variables (never commit `.env`)
2. Required variables: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `CORS_ALLOWED_ORIGINS`, `JWT_ACCESS_LIFETIME`, `JWT_REFRESH_LIFETIME`
3. See `.env.example` for variable names (do not print or hardcode secrets)
4. Database: PostgreSQL connection via `DATABASE_URL` or individual `DB_*` variables
5. Activate virtual environment or use `uv run` to manage Python version (3.14)

### Frontend

1. Ensure `.env.local` or `.env` exists with required variables
2. Required: `VITE_API_BASE_URL` (public API endpoint)
3. Never commit secrets; document new variables in `.env.example`
4. Only expose non-secret public config via `VITE_*` prefix
5. `npm install` to install dependencies

### Shared

- Never commit, print, or hardcode `.env` values
- Document new variables in `.env.example`
- Keep secrets out of client-side (`VITE_*`) bundles
- Use `uv` for Python dependency management
- Use `npm` for JavaScript dependency management

## Coding Standards

### Backend (Django/DRF)

- **Strict DRY:** Reuse shared query helpers, base serializers/mixins, pagination/filter classes, error envelopes
- **SOLID:** Keep views/viewsets thin; isolate read queries in `selectors.py`, write/domain workflows in `services.py`, auth/object checks in `permissions.py`, narrow serializers per operation
- **Types & comments:** Annotate public functions, methods, selectors, services, and serializers (including return types); concise docstrings explaining invariants, concurrency, security, or edge cases
- **Queries & transactions:** Prevent N+1 queries with `select_related()` and `prefetch_related()`; wrap multi-step writes in `transaction.atomic()`
- **Serializers & API:** Declare explicit `fields` (never `"__all__"`); enforce explicit permissions/throttling; keep endpoints under `/api/v1/`
- **Auth & CORS:** JWT in `HttpOnly` cookies (`Secure`/`SameSite` flags, rotation/refresh handling, CSRF protection on cookie-authenticated mutations); configure `CORS_ALLOWED_ORIGINS` and credentialed CORS in `config/settings.py`
- **Provider independence:** Wrap LLM, embedding, and vector-store integrations behind adapter interfaces; never call vendor SDKs directly from views or serializers
- **Permission-aware RAG:** Filter by tenant/organization, department, and project permissions at retrieval time _before_ supplying context to the LLM
- **Untrusted documents:** Keep document ingestion/parsing isolated from synchronous HTTP requests; sanitize inputs; maintain traceability/auditability

### Frontend (React/TypeScript/Tailwind)

- **AI responses & citations:** Render source citations separately from generated answer text; never use `dangerouslySetInnerHTML` on LLM output or uploaded document content
- **UX vs. security:** Route/button visibility checks for roles (Employee, Manager, Admin, SuperAdmin) are UX only—never treat as access control
- **Strict DRY:** Extract repeated form validation, query/error normalization, formatting, and fetch-state patterns into shared hooks, helpers, or components; avoid over-abstracting single-use code
- **SOLID:** Keep components focused on rendering; separate transport/mapping (`services`), orchestration (`hooks`), and presentation (`components`). Prefer composition and narrow prop/hook interfaces
- **Types & comments:** Enforce `strict: true` TypeScript; forbid `any` (use `unknown` + narrowing or validated schemas). Concise JSDoc/docstrings on public exports and inline comments explaining `_why_` (invariants, edge cases, race conditions)
- **Module boundaries:** Import from feature public entry points (`@/features/<name>`) rather than reaching deep into another feature's internals
- **Data states:** Explicitly handle `loading`, `empty`, and `error` states in every data-fetching component or view
- **Conventions:** Use TypeScript-native naming (`camelCase` variables/functions/properties, `PascalCase` components/types/interfaces, `UPPER_SNAKE_CASE` constants)
- **Styling:** Use semantic utilities mapped in `src/index.css`. Do not use arbitrary color values or default Tailwind color palettes. Do not duplicate design tokens in components.

### General

- **Environment files:** Never commit, read/print secrets, or hardcode credentials from `.env`; document new variables in `.env.example`
- **Token-efficient context:** Follow the progressive context-loading hierarchy (AGENTS.md → QUICK_CONTEXT.md → CONTEXT_INDEX.md → relevant docs → source files)
- **Documentation updates:** After meaningful changes, update relevant documentation files per the maintenance rules

## Testing Strategy

### Backend

- **Test runner:** `pytest` with `uv run pytest`
- **Test location:** `apps/<domain>/tests/` per Django app
- **Strategy:** Unit tests for selectors/services, integration for API endpoints, permission tests, RAG pipeline tests (when implemented)
- **Coverage goal:** Aim for meaningful coverage of business logic, permission checks, and API envelopes
- **Run:** `uv run pytest` or `uv run pytest path/to/test_file.py -k "test_name"`

### Frontend

- **Test runner:** `npm test` (Vite/React Testing Library setup)
- **Test location:** per feature component/__tests__ directories
- **Strategy:** Component tests, integration tests for API adapters, accessibility tests, citation rendering tests
- **Run:** `npm test`
- **Verify before finishing:** `npx oxlint`, `npx tsc --noEmit`, `npm run build`, and relevant tests

## Version Control

- **Branching:** Feature branches off `main`; descriptive branch names
- **Commits:** Conventional Commits format; reference task/issue numbers
- **Pull requests:** Required for all changes; must pass lint/typecheck/tests
- **Commits:** Never hand-edit existing migrations; generate new ones with `uv run python manage.py makemigrations`
- **Dependencies:** Ask before adding packages (`uv add` or `npm install`)

## Directory Structure

### Backend

```
config/          ← settings.py, root urls.py (/api/v1/), WSGI/ASGI config
apps/           ← domain apps (planned structure)
  <domain>/      ← models.py, serializers.py, views.py, selectors.py,
                   services.py, permissions.py, urls.py, tests/
core/           ← core utilities (if extracted)
```

### Frontend

```
src/
  features/      ← Feature-based organization (planned)
    <feature>/   ← components/, hooks/, services/, types/, index.ts
  shared/        ← Cross-feature UI primitives, HTTP client, shared types
  pages/         ← Route-level composition
  assets/        ← Images, icons, fonts
  App.tsx        ← Root component
  main.tsx       ← Entry point
```

## Deployment

- **Docker:** Configuration planned (not yet present in skeleton)
- **Backend:** `uv run python manage.py collectstatic`; WSGI/ASGI serve
- **Frontend:** `npm run build`; Vite serves static assets
- **Environment:** `.env` variables for all environments (development/staging/production)
- **Never commit `.env` files** — documented in `.env.example` only