---
name: orbyte-crm-ui-design
description: Orbyte-specific CRM and SaaS workspace visual system inspired by Zero and Relate references on Lapa Ninja. Use for dashboards, customer/prospect workspaces, data tables, navigation, and typography.
---

# Orbyte CRM UI design

Use this skill when creating or refining Orbyte's frontend dashboards, CRM-style workspaces, record lists, detail views, navigation, or data-heavy product screens.

## Reference direction

The approved inspiration is a deliberate combination of two Lapa Ninja references:

- **Zero CRM — structure and information architecture:** persistent workspace navigation, distinct prospect/customer areas, focused record lists, filters, and clear contextual actions.
- **Relate CRM — typography and visual restraint:** clean sans-serif typography, legible hierarchy, uncluttered composition, and restrained visual decoration.

These references are design inspiration only. Never copy their source code, brand identity, logos, illustrations, product copy, exact screen layouts, or proprietary assets.

## Orbyte brand constraints

- Preserve Orbyte's established emerald/teal palette and both light/dark theme mappings.
- `frontend/src/index.css` is the only source of color values and Tailwind semantic color mappings.
- Use existing semantic tokens such as background, surface, surface-container, on-surface, outline, primary, secondary, success, warning, info, and error.
- Never add arbitrary hex, RGB, HSL, OKLCH, named colors, or default Tailwind palette colors in components.
- Never copy the reference sites' colors into Orbyte.
- Keep the existing dark-first workspace direction while ensuring light theme remains fully supported.

## Typography

- Use **Inter** for all display and interface typography: headings, navigation, buttons, labels, forms, tables, and body copy.
- Use **Source Code Pro** only for technical identifiers, timestamps, routes, and code-like metadata.
- Keep font imports and Tailwind font mappings centralized in `frontend/src/index.css`.
- Build hierarchy through size, weight, line-height, and spacing—not multiple competing sans-serif families.
- Use sentence case, concise labels, and `tabular-nums` for numerical values.
- Do not add Pretendard or another font dependency without explicit approval; the selected direction is represented by Inter as the single UI family.

## Workspace composition

- Use a persistent desktop sidebar for primary product areas. Keep its width and collapse behavior consistent with `frontend/DESIGN.md`.
- Place global utilities and account-level actions in a compact top bar.
- Give each page a clear title, optional one-line context, and a predictable primary action location.
- Separate major work areas by navigation and page context rather than placing every feature into one dashboard.
- Keep search, filters, sort controls, and bulk actions adjacent to the list they control.
- Use compact but readable tables for dense operational data. Align numeric values consistently and use tabular numerals.
- Use status badges sparingly and pair status color with text or an icon; never rely on color alone.
- Detail pages should group identity, key metadata, activity, and related records into clear sections.
- Use cards only when they establish meaningful grouping or hierarchy. Avoid grids of decorative KPI cards without a real product purpose.
- Prefer subtle borders and tonal surface changes over heavy shadows, excessive gradients, or glassmorphism.
- Keep the primary task visually obvious and secondary actions quiet.

## Data and interaction states

Every data-driven view must provide designed states for:

- Loading, including skeletons only where they improve perceived continuity.
- Empty results, with a useful explanation and a relevant next action when one exists.
- Errors, with a concise message and a retry path where safe.
- Success, with clear content hierarchy and appropriate feedback.
- Disabled, selected, focused, hover, and active controls.

Search, filters, sorting, pagination, row selection, tabs, dialogs, and navigation must be functional—not decorative. Preserve keyboard operation, visible focus, accessible names, and semantic HTML. Respect `prefers-reduced-motion`.

## Responsive behavior

- Desktop: persistent sidebar, compact top bar, multi-column workspace where useful.
- Tablet: collapsible navigation and adaptive content grids.
- Mobile: slide-over navigation, stacked page actions, and responsive detail sections.
- Dense tables may scroll horizontally or transform into accessible record cards; do not silently hide important fields.
- Avoid fixed-width content that causes viewport overflow.

## Implementation workflow

1. Read root `AGENTS.md`, `frontend/AGENTS.md`, and `frontend/DESIGN.md`.
2. Inspect `frontend/src/index.css` for actual tokens and font mappings.
3. Inspect the current route, page components, shared primitives, and API/service contracts before designing.
4. Reuse existing components and patterns; do not add packages without approval.
5. Keep page components focused on composition. Put domain state, data fetching, and DTO mapping in the established feature architecture.
6. Do not invent metrics, CRM entities, statuses, user data, or workflows. Use only actual requirements and available API contracts.
7. Verify responsive behavior, accessibility, loading/empty/error states, and design-token compliance.
8. Run the frontend quality commands available in the repository and report exactly which checks ran.

## Review checklist

- [ ] The page has a clear title and primary action.
- [ ] Navigation and content hierarchy are predictable.
- [ ] Search and filters are placed beside the data they control.
- [ ] Tables and record details are readable and responsive.
- [ ] Inter is used consistently; Source Code Pro is limited to technical metadata.
- [ ] All colors come from existing Orbyte semantic tokens.
- [ ] No reference-site branding, assets, colors, or copied layouts are present.
- [ ] Loading, empty, error, success, and interactive states are handled.
- [ ] Keyboard, focus, labels, contrast, and reduced motion are covered.
- [ ] No unsupported product behavior or fabricated data was introduced.
