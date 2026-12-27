## 3. Actual Architecture Discovered

### Repository Structure

- **Full-stack monorepo** with separated backend and frontend concerns
- **Backend:** `/`backend/` with `pyproject.toml`, `.venv`, `uv.lock`, and `src/backend/__init__.py` (stub)
- **Frontend:** `/`frontend/` with `package.json`, `vite.config.ts`, `tsconfig.json`, `src/` (App.tsx, main.tsx, index.css, assets/)
- **No domain applications** implemented yet in either backend or frontend
- **Configuration files**: `.python-version`, `uv.lock`, `package-lock.json`, `tsconfig*.json`

### High-Level Architecture (Documented in SYSTEM_ARCHITECTURE.md)

```
+---------------------+          +---------------------+
|  Frontend (React)   | <----->  |  Backend (Django DRF) |
+---------------------+          +---------------------+
       |                               |
       | HTTPS/JSON API (v1)          | PostgreSQL
       | withHttpOnly JWT cookies     |
       +----------+                   +----------
                  v                        v
        Vite + Tailwind              Django ORM
        React 19                      Simple JWT
```

### Key Architectural Constraints (Documented)

- **Snake/camel mapping** at one boundary layer only (API contract)
- **No direct vendor SDK calls** from views/serializers (adapter interfaces planned)
- **Permission-aware retrieval** mandatory at all layers (ORM + vector search)
- **Untrusted documents** isolated from request cycle; prompt-injection risk acknowledged
- **HttpOnly cookies** for JWT with Secure/SameSite flags
- **Single source of truth** for colors: `src/index.css`
- **Explicit fields** in serializers (never `"__all__"`)
- **Feature-based** frontend; **domain app** backend organization

## 4. Important Implementation Facts Documented

### What IS Implemented (Skeleton)

1. Repository monorepo structure with `AGENTS.md` files at root, backend, and frontend levels
2. Django backend: `pyproject.toml` with `djangorestframework-simplejwt` dependency; stub `__init__.py`
3. Frontend: React 19 + TypeScript + Vite + Tailwind CSS v4
4. Color token system in `src/index.css` (light/dark themes)
5. `DESIGN.md` with typography, spacing, layout, responsive behavior, motion, accessibility, icon, and content rules
6. Basic `App.tsx` component with count state
7. Minimal `main.tsx` rendering `App` in React StrictMode

### What is PLANNED (Not Yet Implemented)

1. No Django domain apps created
2. No React feature modules created
3. No database models defined
4. No API endpoints implemented
5. No document ingestion pipeline
6. No AI/RAG pipeline implemented
7. No vector store configured
8. No LLM provider selected/configured
9. No permission-aware RBAC systems
10. No leave management, workflow engines, or admin interfaces

### Critical Distinctions Made

- **Structured data** (employee info, leave balances, project metadata) → Django ORM authoritative source
- **Semantic knowledge** (HR policies, project documentation) → Vector search with permission filtering
- **Implemented** vs **Planned** vs **Proposed** clearly marked throughout all documentation
- **No features invented** that don't exist in the codebase

## 5. OpenCode Compatibility/Configuration Established

### Verified OpenCode Configuration

- **Root AGENTS.md** already uses supported OpenCode instruction discovery mechanism
- **Backend AGENTS.md** references `uv` commands, `pytest`, `ruff` — all supported
- **Frontend AGENTS.md** references `npm` commands, `oxlint`, `tsc` — all supported
- **No unsupported OpenCode configuration properties** invented
- **No unsupported commands** created
- **Documentation uses relative links** between files for portability
- **Progressive context loading** hierarchy (AGENTS.md → QUICK_CONTEXT.md → CONTEXT_INDEX.md → relevant docs → source files) avoids loading entire `docs/` globally

### OpenCode Compatibility Notes

- Documentation remains useful if user switches to another AI coding tool
- All file references are relative, not tool-specific
- AGENTS.md follows conventions compatible across model boundaries
- No dependency on OpenCode-specific features that would lock to this harness
- Context system designed for manual/cross-tool reproducibility

## 6. Current Project Development Status

### Status: Skeleton Project Setup

- **Phase:** Initial monorepo scaffolding
- **Overall Status:** Documentation system created; no domain applications implemented
- **Completed Modules:** Repository structure, AGENTS.md files, DESIGN.md, documentation architecture
- **Modules In Progress:** None (documentation creation task active)
- **Pending Modules:** All 14 Orbyte product domains (identity, organization, employee, project, AI/RHR, etc.)
- **Known Blockers:** No Django apps, no React features, no database models, no API endpoints, no AI/RAG pipeline
- **Recent Major Changes:** Documentation system creation (this task)
- **Last Updated:** 2026-12-27

### Development Phase Progression

```
Skeleton Setup → Auth Foundation → Tenant Foundation → Employee Directory → Project Intelligence → RAG Pipeline → HR Leave System → Workflow Engine → Super Admin → Scale & Polish
```

## 7. Any Unknown or Undocumented Areas

Areas where repository evidence was insufficient to confirm implementation:

| Area | Status | Note |
|---|---|---|
| Django domain apps | Unknown (not yet created) | Will be created with `startapp` |
| React feature modules | Unknown (not yet created) | Will be created under `src/features/` |
| Database models | Not implemented | Will define Employee, Project, Tenant, etc. |
| API endpoints | Not implemented | Will be under `/api/v1/` |
| AI/LLM integration | Not implemented | Adapter interface planned |
| Vector search | Not implemented | pgvector or similar planned |
| Permission RBAC | Not implemented | Planned per-task specifications |
| Leave management | Not implemented | Planned feature |
| Workflow engine | Not implemented | Planned feature |
| Multi-tenancy | Planned (not yet coded) | Tenant field intended on models |
| Audit logging | Not implemented | Planned for future phases |

All unknown areas are clearly marked as "Planned" or "Not yet implemented" in the documentation. No features are documented as implemented that don't exist in the codebase.

## 8. Recommended First File to Read (Fresh Session)

**`AGENTS.md`** (root)

This is the primary instruction file for OpenCode agents. It should be read first to understand:

- What Orbyte is (full-stack monorepo, AI-powered OIP)
- Architectural constraints (JWT cookies, CORS, permission-aware RAG, snake/camel mapping)
- Repository navigation (backend/AGENTS.md, frontend/AGENTS.md)
- Coding standards and testing requirements
- Security requirements and workflow rules

**Immediately after:** Read `ai-context/QUICK_CONTEXT.md` for minimal project context (300-600 words).

**Progressive loading path:** AGENTS.md → QUICK_CONTEXT.md → CONTEXT_INDEX.md → relevant architecture/doc files → actual source files.

This hierarchy ensures agents do not automatically load the entire documentation directory, keeping token consumption minimal while providing sufficient context.

## 9. How to Perform a Session Handoff

### For Continuing Development After a Break or Model Switch

1. **Read `AGENTS.md`** (root) — primary agent instructions, architectural constraints, repository navigation
2. **Read `ai-context/QUICK_CONTEXT.md`** — minimal project context (identity, tech stack, current phase)
3. **Read `ai-context/CONTEXT_INDEX.md`** — navigation table of contents for documentation hierarchy
4. **Read `ai-context/CURRENT_TASK.md`** — if there's an active task, read its details; if not, understand the documentation creation task context
5. **Read `docs/status/PROJECT_STATUS.md`** — current development phase and completed/pending modules
6. **Read relevant architecture docs** — e.g., `docs/architecture/AI_ARCHITECTURE.md` for AI work, `DATABASE_SCHEMA.md` for database changes
7. **Inspect actual source files** — `/backend/` and `/frontend/` as needed for the task at hand
8. **Implement the requested change**
9. **Update documentation:**
   - Update `docs/status/PROJECT_STATUS.md` if development phase changed
   - Update `ai-context/DEVELOPMENT_HANDOFF.md` with completed work and next action
   - Update `ai-context/CURRENT_TASK.md` if task completed or new one started

### DEVELOPMENT_HANDOFF.md Format (for future handoffs)

The `ai-context/DEVELOPMENT_HANDOFF.md` file follows this structure:

```
# Current Task
## Task [title]
## Objective [what needs to be achieved]
## Current State [what already exists]
## Relevant Files [files involved]
## Implementation Plan [steps]
## Acceptance Criteria [conditions for completion]
## Blockers [known blockers]

# What Was Being Worked On
[description]

# What Was Completed
| File/Directory | Status |

# Important Implementation Details
[key details]

# Tests Executed
[test results]

# Known Problems
[issues]

# Exact Next Action
[specific next step]

# Relevant Documentation References
[links to docs]

# Session Handoff Checklist
- [ ] Read AGENTS.md (root)
- [ ] Read QUICK_CONTEXT.md
- [ ] Read CURRENT_TASK.md
- [ ] Read CONTEXT_INDEX.md
- [ ] Inspect relevant source files
- [ ] Check PROJECT_STATUS.md for current phase
- [ ] Implement requested feature/changes
- [ ] Update PROJECT_STATUS.md if phase changed
- [ ] Update DEVELOPMENT_HANDOFF.md with completed work
```