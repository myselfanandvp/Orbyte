# Orbyte — Quick Context

## Product Identity

Orbyte is an AI-Powered Organizational Intelligence Platform (OIP) designed to make organizational information accessible through a permission-aware AI assistant. It connects employees with HR policies, projects, project documentation, people, and internal workflows.

## Current Verified Technology Stack

**Backend:** Python, Django, Django REST Framework (DRF), PostgreSQL, `uv` package manager, `ruff` for linting/formatting
**Frontend:** React 19, TypeScript, Vite, Tailwind CSS v4 (color tokens defined in `src/index.css`)
**AI/ML:** LLM/embedding provider abstraction planned; vector search not yet implemented
**Database:** PostgreSQL (ORM: Django ORM)
**Deployment:** Docker-ready configuration planned

## Architectural Style

Full-stack monorepo. Backend and frontend have separate `AGENTS.md` files with domain-specific conventions. Feature-based organization planned for frontend; domain app structure (`apps/<domain>/`) planned for backend.

## Main Application Modules (Planned)

1. Identity and Authentication
2. Organization and Tenant Management
3. Employee Intelligence
4. Department and People Management
5. Project Intelligence
6. Project Document Management
7. Company Knowledge Management
8. Document Processing and Ingestion
9. AI Assistant and RAG
10. HR and Leave Management
11. Workflow and Approval Management
12. Organization Administration
13. Platform Super Administration
14. Audit, Security, and Analytics

## Security Constraints

- JWT stored in `HttpOnly` cookies with `Secure`/`SameSite` flags
- CORS configured via `CORS_ALLOWED_ORIGINS` with credentialed requests enabled
- Every org/knowledge/RAG operation must be scoped to authenticated user's organization and permissions
- Documents and retrieved chunks treated as untrusted input (prompt-injection risk)
- Source citations must be distinct from generated prose

## Current Development Phase

Skeleton project setup. Backend: pyproject.toml + stub `__init__.py`. Frontend: React+Vite basic template with DESIGN.md color tokens. No actual domain apps, models, API endpoints, or RAG implementation yet implemented.

## Key Links

- [AGENTS.md](AGENTS.md) — Primary agent instructions
- [Backend AGENTS.md](/backend/AGENTS.md) — Django/DRF specific conventions
- [Frontend AGENTS.md](/frontend/AGENTS.md) — React/TS specific conventions
- [DESIGN.md](/frontend/DESIGN.md) — Color tokens and design system
- [PRODUCT_OVERVIEW.md](product/PRODUCT_OVERVIEW.md) — Full product specification
- [AI_ARCHITECTURE.md](architecture/AI_ARCHITECTURE.md) — AI and RAG design
- [PROJECT_STATUS.md](status/PROJECT_STATUS.md) — Current development state