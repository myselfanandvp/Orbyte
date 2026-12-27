# Context Index — Orbyte

Progressive context-loading hierarchy. Read only what's relevant for the task at hand.

## Default Agent Behavior

For an ordinary coding task, follow this hierarchy:

1. **AGENTS.md** — Primary agent instructions (root context)
2. **QUICK_CONTEXT.md** — Minimal project context (read immediately after AGENTS.md)
3. **CONTEXT_INDEX.md** — Documentation table of contents (navigate to relevant section)
4. **Relevant architecture/module documentation** — Only what's needed for the task
5. **Actual source files** — Inspect the code involved

Do not automatically load all files in `docs/`.

## Documentation Hierarchy

```
ai-context/
├── QUICK_CONTEXT.md     ← Minimal context (300-600 words)
├── CURRENT_TASK.md      ← Active development task
├── DEVELOPMENT_HANDOFF.md ← Session-to-session handoff
└── CONTEXT_INDEX.md     ← This file (progressive navigation)

docs/
├── product/
│   ├── PRODUCT_OVERVIEW.md     ← Product vision and use cases
│   ├── REQUIREMENTS.md         ← Requirements (if created)
│   ├── MODULES.md              ← Module descriptions (if created)
│   └── USER_ROLES.md           ← User role definitions (if created)
│
├── architecture/
│   ├── SYSTEM_ARCHITECTURE.md  ← High-level system design
│   ├── BACKEND_ARCHITECTURE.md ← Backend-specific design
│   ├── FRONTEND_ARCHITECTURE.md← Frontend-specific design
│   ├── DATABASE_SCHEMA.md      ← Data model and ER
│   ├── AUTHORIZATION_MODEL.md  ← RBAC and permission model
│   ├── AI_ARCHITECTURE.md      ← LLM/RAG pipeline design
│   └── DATA_FLOWS.md           ← Data flow diagrams
│
├── development/
│   ├── DEVELOPMENT_GUIDE.md    ← Setup, commands, workflow
│   ├── CODING_STANDARDS.md     ← Types, formatting, conventions
│   ├── TESTING_STRATEGY.md     ← Test approach, coverage goals
│   ├── ENVIRONMENT_SETUP.md    ← Local dev environment config
│   └── DEPLOYMENT.md           ← Deployment configuration
│
├── planning/
│   ├── ROADMAP.md              ← High-level product roadmap
│   ├── BACKLOG.md              ← Feature backlog items
│   ├── MILESTONES.md           ← Completed/pending milestones
│   └── CURRENT_SPRINT.md       ← Current sprint focus
│
├── decisions/
│   ├── README.md               ← ADR catalog
│   └── ADR-*.md                Architecture Decision Records
│
└── status/
    ├── PROJECT_STATUS.md       ← Current development state
    ├── IMPLEMENTED_FEATURES.md ← Completed features (if created)
    ├── KNOWN_ISSUES.md         ← Documented issues (if created)
    └── NEXT_STEPS.md           ← Next prioritized work items
```

## Task-Specific Reading Guidance

| Task Type | Read These Files |
|---|---|
| **Database change** | DATABASE_SCHEMA.md + inspect models/migrations |
| **AI/RAG change** | AI_ARCHITECTURE.md + inspect ingestion/retrieval code |
| **New module** | MODULES.md + relevant architecture doc |
| **Bug fix** | KNOWN_ISSUES.md + relevant source files |
| **API change** | Relevant API doc + inspect views/serializers |
| **UI change** | DESIGN.md + component references + index.css tokens |
| **Deployment** | DEPLOYMENT.md + environment config |
| **Onboarding** | QUICK_CONTEXT.md + AGENTS.md |

## Linking Convention

- Documentation files use relative links (e.g., `../../QUICK_CONTEXT.md`)
- Root-level AGENTS.md references `/backend/AGENTS.md` and `/frontend/AGENTS.md`
- Cross-references between `docs/` files use relative paths from repo root
- Absolute URLs avoided; relative paths ensure portability