# DESIGN.md

## Purpose

This document defines Orbyte's frontend design and implementation standards.

`src/index.css` is the single source of truth for all project colors. This document defines how those colors and other design tokens must be used, not how colors are defined.

---

## 1. Design Principles

Orbyte is an AI-powered Organizational Intelligence Platform.

Visual direction:

- Premium, modern, and confident, with a dark-first workspace and a clear information hierarchy.
- Use the supplied Luman visual reference for a deep charcoal/forest foundation, luminous emerald and teal accents, soft atmospheric gradients, and refined dashboard surfaces.
- Use Bridge Money as inspiration for expressive typography, editorial hero composition, generous spacing, clear section transitions, and restrained motion; do not copy its branding, content, or assets.
- Keep the application operational and information-dense: subtle borders, layered surfaces, compact navigation, and readable data tables.
- Gradients and glow effects are permitted only as centralized design tokens and should support hierarchy rather than decorate every component.
- Predictable, accessible, responsive interactions remain mandatory.

---

## 2. Color Governance

### Source of truth

`src/index.css` is the exclusive source of truth for all project colors.

- Never define, duplicate, override, or modify color values outside this file.
- Never introduce arbitrary hexadecimal, RGB, HSL, OKLCH, or named colors in components or feature styles.
- Never use default Tailwind palette colors such as `blue-500`, `slate-700`, or `gray-200`.
- Never use inline color styles or component-specific color definitions.
- Never create additional color variables in component stylesheets.
- Use only the semantic Tailwind color utilities exposed by `src/index.css`.
- Both light and dark themes must use the existing CSS variable mappings.
- Preserve semantic color meaning for `success`, `warning`, `info`, and `error` states.

### Change protection

Color definitions in `src/index.css` have been updated for the approved emerald/teal visual direction. Treat those tokens as the single source of truth for all future work.

This restriction applies to:

- Adding or removing color tokens.
- Changing existing color values.
- Renaming color variables.
- Changing light or dark theme mappings.
- Introducing new color definitions.

If a required color or semantic token is unavailable, report the missing token and request permission. Never invent a replacement.

---

## 3. Typography

Use the following font families:

| Role      | Font                | Usage                                  |
| :-------- | :------------------ | :------------------------------------- |
| Display   | Wix Madefor Display | Page titles and headings               |
| Body      | Instrument Sans     | UI, forms, tables, and content         |
| Monospace | Source Code Pro     | IDs, routes, shortcuts, and timestamps |

Follow the typography scale defined in the project's design specification. Use consistent hierarchy, weights, line heights, and `tabular-nums` for numerical data.

---

## 4. Layout and Spacing

- **Sidebar:** `248px`, collapsible.
- **Global top bar:** `56px`, sticky.
- **Standard content:** Maximum width `1360px`.
- **AI Assistant and document viewers:** Full-width split-pane layouts.
- **Spacing:** `4px`/`8px` base grid.
- **Page margin:** `24px`.
- Use consistent responsive layouts.

### Responsive behavior

| Viewport         | Behavior                                        |
| :--------------- | :---------------------------------------------- |
| Desktop          | Persistent sidebar and multi-column layouts     |
| Tablet (`768px`) | Collapsible sidebar and adaptive grids          |
| Mobile (`390px`) | Slide-over navigation and single-column layouts |

Tables should use horizontal scrolling or structured mobile cards when necessary.

---

## 5. Surfaces and Shapes

- Use existing semantic surface tokens.
- Prefer subtle `1px` borders over heavy shadows.
- Use tonal layering to establish hierarchy.
- Floating overlays may use subtle elevation.
- Never introduce custom surface colors.

### Radius conventions

| Token     | Value    |
| :-------- | :------- |
| `xs`      | `4px`    |
| `sm`      | `6px`    |
| `default` | `8px`    |
| `md`      | `10px`   |
| `lg`      | `12px`   |
| `xl`      | `16px`   |
| `full`    | `9999px` |

---

## 6. Motion and Interaction

Use purposeful, restrained transitions:

- **State changes:** `120ms`, `ease-out`.
- **Surface entry:** `200ms`, `cubic-bezier(0.2, 0, 0, 1)`.
- **Surface exit:** `150ms`, `cubic-bezier(0.3, 0, 1, 1)`.

Animate only transforms, opacity, and color transitions. Respect `prefers-reduced-motion`.

Every interactive component must support:

- Visible keyboard focus.
- Hover and active states.
- Disabled states.
- Loading states.
- Empty states.
- Error states.

Do not introduce custom colors for these states.

---

## 7. Component Standards

Use the canonical HTML references under `components/`. Read the relevant file before implementing or modifying a component.

| Component  | Reference                     |
| :--------- | :---------------------------- |
| Badge      | `components/badge.html`       |
| Button     | `components/button.html`      |
| Card       | `components/card.html`        |
| Input      | `components/input-field.html` |
| Table      | `components/table.html`       |
| Tabs       | `components/tabs.html`        |
| Typography | `components/typography.html`  |

Preserve existing component variants and interaction behavior unless explicitly requested otherwise.

---

## 8. Orbyte Domain Patterns

### AI Assistant

- Separate AI responses from source citations.
- Clearly distinguish **Verified**, **Uncertain**, and **Unavailable** answers.
- Display citations as separate, identifiable references.
- Never present unsupported information as verified.

### Access control

Use consistent scope indicators for:

- Organization
- Department
- Project
- Restricted
- Engineering Only
- HR Confidential

### Knowledge ingestion

Map lifecycle states to existing semantic status tokens:

| State                | Meaning                |
| :------------------- | :--------------------- |
| Indexed              | Successfully processed |
| Processing / Pending | Work in progress       |
| Failed               | Processing error       |

Never communicate status using color alone.

---

## 9. Icons and Content

### Icons

- Use inline Lucide-style SVG icons.
- Stroke width: `1.75`.
- Use `currentColor`.
- Do not use emoji or Material Symbols as interface icons.

### Content

- Use sentence case throughout.
- Keep language clear, concise, and professional.
- Prefer specific action labels such as **Ask AI Assistant**, **Upload Knowledge Source**, and **Report an Issue**.
- Use consistent domain terminology.
- Use `tabular-nums` for counts, IDs, dates, and durations.

---

## 10. Accessibility

Target **WCAG 2.2 AA**.

- Maintain sufficient text and UI contrast.
- Support keyboard navigation.
- Provide visible focus indicators.
- Use semantic HTML and accessible labels.
- Support screen readers.
- Respect reduced-motion preferences.
- Do not rely exclusively on color to communicate meaning.

---

## 11. Tailwind and Development Rules

- Use semantic utilities mapped in `src/index.css`.
- Do not use arbitrary color values or default Tailwind color palettes.
- Do not duplicate design tokens in components.
- Keep component styling consistent with the canonical references.
- Reuse existing utilities and variants.
- Follow the project's installed Tailwind version and configuration.
- Avoid unnecessary custom CSS.

---

## 12. AI Coding Agent Rules

Before changing frontend code:

1. Read this document.
2. Inspect `src/index.css` for available color and theme tokens.
3. Read the relevant component reference before modifying it.
4. Reuse existing semantic utilities and component patterns.

### Non-negotiable rules

- Do not modify color definitions in `src/index.css` unless the user explicitly approves a palette change.
- Never introduce colors outside the existing `src/index.css` palette anywhere in the project.
- Never duplicate the color palette in other files.
- Never invent missing design tokens.
- Never silently change established design conventions.
- If a requested implementation requires a missing color token, stop and ask permission.

---

## 13. Design Compliance Checklist

Before completing frontend work, verify:

- All colors originate from `src/index.css`.
- No unauthorized color definitions or overrides exist.
- Light and dark themes work correctly.
- Existing typography (`tabular-nums` where needed) and spacing conventions are followed.
- Components follow their canonical references.
- Responsive behavior is maintained.
- Interactive states and `prefers-reduced-motion` are implemented.
- Accessibility requirements are respected.
- Orbyte domain patterns remain consistent.
