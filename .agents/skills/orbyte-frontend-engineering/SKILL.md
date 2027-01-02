---
name: orbyte-frontend-engineering
description: Project-specific standards for implementing Orbyte's React frontend, state, API integration, authentication, accessibility, and styling.
---

# Orbyte frontend engineering

Apply this skill to every frontend implementation in Orbyte.

## Required reading
1. Read root AGENTS.md, frontend/AGENTS.md, and frontend/DESIGN.md.
2. Read `.agents/skills/orbyte-crm-ui-design/SKILL.md` for any dashboard, workspace, CRM, or data-heavy UI task.
3. Inspect frontend/src/index.css and canonical component references before composing UI.
4. Inspect backend API URLs, serializers, authentication views, cookie settings, and CSRF behavior before wiring endpoints. Never infer an endpoint contract from its name.

## Stack and architecture
- React 19, TypeScript strict mode, Vite, Tailwind CSS v4.
- Use Redux Toolkit for cross-feature/global client state. Create a typed store, RootState/AppDispatch hooks, and feature slices. Do not add a second global state manager.
- Use feature-based folders: src/features/<feature>/{components,hooks,services,types,index.ts}; shared infrastructure in src/shared; route composition in src/pages or src/routes.
- Keep pages composition-only. Keep API calls in feature services, orchestration in hooks, and map snake_case DTOs to camelCase domain models at the service boundary.
- Avoid any; validate unknown input and type public exports.
- Do not add dependencies without user approval.

## API and authentication
- API base path is /api/v1/ and configurable through non-secret VITE_API_BASE_URL.
- Use credentialed requests (credentials: include) for HttpOnly JWT cookies. Never read, store, or expose JWT values in JavaScript, Redux, localStorage, or sessionStorage.
- Implement CSRF handling for unsafe methods according to the backend's actual cookie/header contract. Obtain the CSRF cookie through a backend-supported flow; do not invent a route.
- Inspect actual access expiry, refresh rotation, and logout behavior. Avoid concurrent refresh races and retry loops.
- Centralize transport, credentials, CSRF, error normalization, and refresh coordination in one shared HTTP boundary.
- Frontend route guards are UX only; backend authorization is authoritative.
- Never log credentials, cookies, CSRF values, or sensitive user data.

## Styling and design
- Tailwind utility classes only. No vanilla CSS, ad-hoc stylesheets, inline style objects, CSS modules, or per-page color literals.
- Use semantic Tailwind tokens exposed by the design system. Never hardcode colors in JSX or components.
- frontend/DESIGN.md and src/index.css are authoritative. Do not alter color token definitions without explicit user approval.
- Approved typography is Inter for display and interface text, with Source Code Pro limited to technical metadata. Keep font loading and Tailwind font mappings centralized in src/index.css.
- Preserve Orbyte's existing emerald/teal brand palette and light/dark mappings. Do not adopt reference-site colors.
- If an approved design direction requires new palette tokens, centralize them in the design-token source and map them through Tailwind once; never duplicate palette values across pages.
- Use purposeful motion, animate transform/opacity, and respect prefers-reduced-motion. Do not add animation dependencies without approval.
- Use semantic HTML, keyboard support, visible focus, accessible labels, and WCAG 2.2 AA contrast.

## Quality gates
- Every data view handles loading, empty, error, and success states.
- Add tests for reducers, API boundary behavior, authentication edge cases, and key user flows.
- Run npm ci, npx oxlint, npx tsc --noEmit, npm run build, and relevant tests when the environment permits.
- Report checks actually executed; never claim unrun checks passed.
- Review final diff for hardcoded colors, vanilla CSS, token duplication, secret leakage, and API contract mismatches.
