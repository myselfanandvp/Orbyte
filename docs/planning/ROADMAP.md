# Roadmap — Orbyte

## Product Roadmap

### Phase 1 — Foundation (Current)
- [x] Repository monorepo structure (Django + React)
- [x] AGENTS.md files (root, backend, frontend)
- [x] DESIGN.md with color tokens and design system
- [x] Documentation architecture created
- [ ] Django domain apps setup
- [ ] React feature modules setup
- [ ] Database models and migrations
- [ ] API v1 endpoints under `/api/v1/`

### Phase 2 — Core Features
- [ ] User authentication with JWT cookie flow
- [ ] Organization/tenant creation and management
- [ ] Employee directory and role management
- [ ] Basic project creation and tracking
- [ ] Document upload and basic storage

### Phase 3 — AI and RAG
- [ ] Document ingestion pipeline (PDF/DOCX extraction)
- [ ] Chunking strategy implementation
- [ ] Embedding generation and vector store integration
- [ ] Vector search with permission filtering
- [ ] AI assistant with citation handling
- [ ] Uncertainty/verified answer categorization

### Phase 4 — HR and Workflows
- [ ] Leave request submission and tracking
- [ ] Approval workflow engine
- [ ] Department and people management
- [ ] Organization administration tools

### Phase 5 — Polish and Scale
- [ ] Analytics and reporting
- [ ] Advanced search and filtering
- [ ] Multi-tenant scaling
- [ ] Plugin extensibility
- [ ] API versioning v2

## Development Milestones

| Milestone | Target | Description |
|---|---|---|
| M1 — Skeleton Setup | Completed | Repository structure, AGENTS.md, DESIGN.md, documentation system |
| M2 — Auth Foundation | Phase 2 | JWT cookie auth, user models, permission system |
| M3 — Tenant Foundation | Phase 2 | Multi-tenant base, org scaling |
| M4 — Employee Directory | Phase 2-3 | Employee models, directory UI |
| M5 — Project Intelligence | Phase 3 | Project models, docs association |
| M6 — RAG Pipeline | Phase 3 | Document ingestion → embedding → vector search → AI answers |
| M7 — HR Leave System | Phase 4 | Leave requests, approvals |
| M8 — Workflow Engine | Phase 4 | Multi-step approvals, RBAC |
| M9 — Super Admin | Phase 4-5 | Org-wide controls, analytics |
| M10 — Scale & Polish | Phase 5 | Performance, analytics, extensibility |

## Current Sprint

**Sprint:** Initial documentation and scaffolding
**Focus:** Creating the persistent documentation system; repository inspection; establishing architecture docs
**Completed This Sprint:** AGENTS.md, QUICK_CONTEXT.md, PRODUCT_OVERVIEW.md, SYSTEM_ARCHITECTURE.md, DATABASE_SCHEMA.md, AI_ARCHITECTURE.md, PROJECT_STATUS.md, CURRENT_TASK.md, DEVELOPMENT_HANDOFF.md, CONTEXT_INDEX.md, product/ files, development/ files, planning/ files
**Next Sprint Focus:** Django app setup, React feature modules, database models, API endpoints