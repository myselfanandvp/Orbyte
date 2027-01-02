---
name: orbyte-frontend-review
description: Review Orbyte frontend changes for architecture, Redux usage, JWT/CSRF security, API contract correctness, Tailwind-only styling, design-token compliance, accessibility, and quality gates.
---

# Orbyte frontend review

Use this skill after implementing frontend work and whenever reviewing an Orbyte frontend change.

## Review order
1. Compare changes with root AGENTS.md, frontend/AGENTS.md, frontend/DESIGN.md, and the frontend engineering skill.
2. Verify API routes and payload/response shapes against backend URL, serializer, view, permission, and authentication implementations.
3. Verify JWT is only handled through HttpOnly cookies; no token values enter JavaScript state, browser storage, logs, or rendered markup.
4. Verify unsafe cookie-authenticated requests include backend-required CSRF token and that refresh rotation, expiry, concurrent requests, and logout are handled correctly.
5. Verify Redux Toolkit is the only global state manager and slices do not duplicate server transport concerns.
6. Verify feature boundaries, service-level DTO mapping, strict TypeScript, no any, and no cross-feature deep imports.
7. Search frontend source for vanilla CSS, inline style objects, hardcoded color literals, default Tailwind palette colors, and unauthorized design-token changes.
8. Check responsive behavior, keyboard navigation, focus, labels, contrast, reduced motion, loading/empty/error states, and semantic HTML.
9. Run oxlint, TypeScript, production build, and relevant tests where execution is available.

## Output
- Report only evidence-backed findings, highest severity first.
- Separate confirmed defects from risks and unknowns.
- Include exact file paths and actionable fixes.
- State which checks ran and their actual result. Never infer successful tests from code inspection.
- Do not merge or change protected design tokens without explicit user approval.