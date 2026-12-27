# Current Task — Orbyte Documentation System

## Task

Build a token-efficient persistent project context documentation system for the Orbyte repository, enabling AI coding models to understand the project architecture, technology stack, and development state across sessions and model switches.

## Objective

Create a structured, maintainable documentation system at the repository root that serves as the persistent source of truth for Orbyte. The system must:

- Allow switching between AI models without losing project context
- Enable starting new OpenCode sessions without re-explaining Orbyte
- Help new coding agents understand the architecture and existing implementation
- Identify completed, incomplete, and pending functionality
- Keep development decisions consistent across sessions
- Avoid unnecessarily loading the entire repository
- Remain concise and token-efficient
- Stay synchronized with actual code changes

## Current State

This task is the **active development task** for this OpenCode session. The documentation system is being created from scratch as the repository is a skeleton project with minimal implementation:

- Backend: Django + DRF skeleton (pyproject.toml + stub `__init__.py`)
- Frontend: React + Vite + TypeScript + Tailwind skeleton (App.tsx + DESIGN.md)
- No domain applications, API endpoints, database models, or AI/RAG pipeline implemented yet

## Requirements

1. Create documentation structure per the specified architecture (docs/ product/, architecture/, development/, planning/, decisions/, status/, ai-context/)
2. Ensure all documentation is based on actual repository inspection (not invented features)
3. Clearly distinguish between implemented, planned, and proposed functionality
4. Create QUICK_CONTEXT.md as the minimal entry point (300-600 words)
5. Create AGENTS.md that directs agents to appropriate documentation
6. Create CONTEXT_INDEX.md for progressive context loading
7. Maintain PROJECT_STATUS.md with accurate current state
8. Ensure cross-model compatibility (not tied to specific tooling)
9. Implement token-efficient context loading hierarchy
10. Create maintenance rules for keeping documentation synchronized

## Implementation Plan

### Phase 1 — Repository Discovery (Completed)
- Inspected repository structure (Django backend, React frontend)
- Identified existing AGENTS.md files and design documents
- Mapped technology stack and architectural conventions

### Phase 2 — Documentation Planning (Completed)
- Mapped existing information to proposed documentation structure
- Determined what's implemented vs. planned vs. proposed

### Phase 3 — Documentation Creation (In Progress)
- Creating documentation files per the architecture specification
- Basing all content on actual repository inspection
- Clearly marking planned features as proposed

### Phase 4 — Agent Instruction Setup
- Creating/updating AGENTS.md
- Ensuring OpenCode compatibility

### Phase 5 — Context Optimization
- Creating QUICK_CONTEXT.md and CONTEXT_INDEX.md

### Phase 6 — Development State
- Documenting actual project status

### Phase 7 — Validation
- Checking for broken links, contradictions, duplicates, and accuracy

## Acceptance Criteria

- [ ] A new AI model starting in a fresh OpenCode session can understand Orbyte's identity
- [ ] The agent can locate relevant implementation files
- [ ] The agent can understand the architectural overview
- [ ] The agent can identify the current development phase and task
- [ ] The agent does not require the user to explain the entire project again
- [ ] Documentation files are token-efficient (not loading entire docs/ globally)
- [ ] Cross-model compatibility is maintained

## Blockers

- Repository is a skeleton with no domain applications implemented
- Must clearly distinguish between what's implemented and what's planned
- Must not invent features that don't exist in the codebase
- Documentation must remain synchronized with actual code changes going forward

## Relevant Files

- `AGENTS.md` — Root and backend/frontend AGENTS.md files (existing)
- `DESIGN.md` — Frontend design system (existing)
- `pyproject.toml` — Backend project configuration (existing)
- `package.json` — Frontend project configuration (existing)
- `src/index.css` — Frontend color tokens (existing)
- `src/App.tsx` — Frontend skeleton (existing)

## Next Action

Continue with Phase 3: Create remaining documentation files per the specified architecture, basing all content on the actual repository inspection completed in Phase 1.