# Documentation

This is the persistent documentation structure for Orbyte, an AI-Powered Organizational Intelligence Platform (OIP).

## Navigation

- [AGENTS.md](AGENTS.md) — Primary agent instructions
- [QUICK_CONTEXT.md](ai-context/QUICK_CONTEXT.md) — Minimal project context (read first)
- [PRODUCT_OVERVIEW.md](product/PRODUCT_OVERVIEW.md) — Product specification
- [SYSTEM_ARCHITECTURE.md](architecture/SYSTEM_ARCHITECTURE.md) — System design
- [DATABASE_SCHEMA.md](architecture/DATABASE_SCHEMA.md) — Data model
- [AI_ARCHITECTURE.md](architecture/AI_ARCHITECTURE.md) — AI and RAG design
- [PROJECT_STATUS.md](status/PROJECT_STATUS.md) — Current development state
- [CURRENT_TASK.md](ai-context/CURRENT_TASK.md) — Active development task
- [DEVELOPMENT_HANDOFF.md](ai-context/DEVELOPMENT_HANDOFF.md) — Session-to-session handoff
- [CONTEXT_INDEX.md](ai-context/CONTEXT_INDEX.md) — Documentation table of contents
- [PLANNING/ROADMAP.md](planning/ROADMAP.md) — High-level roadmap
- [DECISIONS/README.md](decisions/README.md) — Architecture decision records

- [Local Development](development/LOCAL.md) — Run the backend with SQLite and the frontend without containers

## Token-Efficient Loading

For ordinary coding tasks, read in this order:

1. AGENTS.md
2. QUICK_CONTEXT.md
3. CURRENT_TASK.md (if relevant)
4. Only the architecture/module documentation relevant to the task
5. Inspect actual source files involved

Do not load all files in `docs/` automatically.