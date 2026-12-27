# Milestones — Orbyte

## Completed Milestones

| Milestone | Date | Description |
|---|---|---|
| M0 — Repository Initialization | 2026-12-27 | Monorepo setup with Django backend and React frontend; AGENTS.md files created; DESIGN.md created |
| M1 — Documentation Architecture | 2026-12-27 | Documentation structure created (docs/, ai-context/); core documentation files written |
| M2 — Design System | 2026-12-27 | Color tokens in `src/index.css`; DESIGN.md with typography, spacing, layout, and interaction rules |

## Upcoming Milestones

| Milestone | Target Date | Description |
|---|---|---|
| M3 — Django App scaffolding | 2027-01-XX | Create domain apps (`python manage.py startapp`); establish `apps/<domain>/` structure |
| M4 — Database Models | 2027-01-XX | Define Employee, Project, Department, Tenant, Document models; generate migrations |
| M5 — API v1 Endpoints | 2027-01-XX | Implement serializers, views, routers for `/api/v1/` endpoints |
| M6 — Authentication System | 2027-02-XX | JWT cookie flow, user models, permission system, superuser creation |
| M7 — Document Ingestion | 2027-02-XX | PDF/DOCX extraction, chunking, embedding generation, vector store indexing |
| M8 — AI Assistant MVP | 2027-03-XX | RAG pipeline; permission-aware retrieval; answer generation with citations |
| M9 — Leave Management | 2027-03-XX | Leave request submission, approval flow, balance tracking |
| M10 — Project Features | 2027-04-XX | Project creation, tracking, documentation association |
| M11 — Organization Multi-tenancy | 2027-04-XX | Tenant isolation, org-scoped permissions, super admin controls |
| M12 — Full Platform | 2027-06-XX | Complete MVP with all core features; polishing and scale |

## Milestone Progression

- Milestones are cumulative — each builds on previous completions
- A milestone is considered "done" when all its sub-tasks have repository evidence (models migrated, APIs tested, etc.)
- Skipping milestones requires authorization and risk assessment
- Backward compatibility maintained across milestone boundaries where possible