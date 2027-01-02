# Frontend AGENTS.md (`/frontend`)

Frontend application built with **React (Vite / TypeScript)** and **Tailwind CSS**, linted with **`oxlint`** and typechecked with **`tsc`**.

## Scope Note

- **Excluded from routine refactoring:** Static scaffolding files and initial template entrypoints unless explicitly requested.
- **In scope:** All feature modules, shared utilities, API boundary adapters, styling/config files, and tests.

## Commands

- **Install deps:** `npm install`
- **Production install validation:** `npm ci`
- **Dev server:** `npm run dev`
- **Production build:** `npm run build`
- **Typecheck:** `npx tsc --noEmit`
- **Lint:** `npx oxlint` (and `npm run lint` if wired to `oxlint`)
- **Tests:** `npm test` when a test script is configured.

## Architecture & Layout (Feature-Based)

Organize code by domain feature rather than flat global buckets:

- `src/features/<feature>/`
  - `components/` — Feature-specific UI components
  - `hooks/` — Feature hooks (queries, mutations, state orchestration)
  - `services/` — Feature API calls & DTO/payload mappers
  - `types/` — Feature TypeScript types/schemas
  - `index.ts` — Public feature barrel exports (enforce module boundaries)
- `src/shared/` — Cross-feature UI primitives, HTTP client/interceptors, and shared types
- `src/pages/` (or `routes/`) — Route-level composition only; keep business logic out of pages

## Engineering & React Conventions

- **AI responses & citations:** Render source citations separately from generated answer text; never use `dangerouslySetInnerHTML` on LLM output or uploaded document content.
- **UX vs. security:** Route/button visibility checks for roles (Employee, Manager, Admin, SuperAdmin) are UX only—never treat them as access control.
- **Strict DRY:** Extract repeated form validation, query/error normalization, formatting, and fetch-state patterns into shared hooks, helpers, or components; avoid over-abstracting single-use code.
- **SOLID:** Keep components focused on rendering; separate transport/mapping (`services`), orchestration (`hooks`), and presentation (`components`). Prefer composition and narrow prop/hook interfaces over bloated god-components or deep prop drilling.
- **Types & comments:** Enforce `strict: true` TypeScript; forbid `any` (use `unknown` + narrowing or validated schemas). Write concise JSDoc/docstrings on public exports and inline comments explaining _why_ (invariants, edge cases, race conditions), not syntax.
- **Module boundaries:** Import from feature public entry points (`@/features/<name>`) rather than reaching deep into another feature's internals.
- **Data states:** Explicitly handle `loading`, `empty`, and `error` states in every data-fetching component or view.
- **Conventions:** Use TypeScript-native naming (`camelCase` variables/functions/properties, `PascalCase` components/types/interfaces, `UPPER_SNAKE_CASE` constants).

## Styling & Design System (`DESIGN.md` + Tailwind)

- **Tailwind only:** Use Vite Tailwind utility classes for all styling. Do **not** write custom CSS files, inline `style={{ ... }}` objects, or ad-hoc stylesheets unless explicitly requested.
- **No arbitrary/random colors:** Do **not** invent hex codes, RGB values, or random Tailwind palette colors. Strictly follow the color palette, semantic tokens, typography, spacing, and layout rules defined in `DESIGN.md`.
- **Single source of truth:** Before creating or modifying UI components/layouts, reference `DESIGN.md` and use the project's configured Tailwind design tokens.
- **CRM design direction:** Use `.agents/skills/orbyte-crm-ui-design/SKILL.md` for CRM/dashboard composition and typography. The Zero CRM reference informs information architecture; Relate informs typographic restraint. These are inspiration only, not assets or templates to copy.
- **Typography:** Inter is the approved primary font for display and interface text. Source Code Pro remains reserved for technical identifiers and timestamps. Do not introduce a second UI font or add font packages without approval.
- **Brand preservation:** Keep Orbyte's existing emerald/teal semantic tokens and light/dark theme mappings. CRM inspiration does not authorize replacing the brand palette.

## API, Auth & Environment Rules

- **API boundary:** All backend calls target `/api/v1/`. Map backend `snake_case` JSON payloads to `camelCase` domain models at the service/adapter boundary.
- **Auth & cookies:** JWT auth uses `HttpOnly` cookies—enable credentialed requests (`withCredentials` / `credentials: "include"`) and never store tokens in `localStorage` or `sessionStorage`.
- **Environment files:** Never commit, read/print secrets, or hardcode credentials from `.env`; document new variables in `.env.example`. Only expose non-secret public config via `VITE_*`.

## Workflow & Supervised Updates

1. **Verify before finishing:** Run `npm ci`, `npx oxlint`, `npx tsc --noEmit`, and `npm run build` when the environment permits; run relevant tests when configured.
2. **Dependencies:** Ask before adding npm packages unless explicitly requested.
3. **Scope:** Stay within the requested task and respect feature-folder boundaries.
4. **Supervised `AGENTS.md` edits:** Do not edit this file automatically; on important changes, ask _"Should I add this update to `AGENTS.md`?"_, show the proposed diff, and apply only after approval.
