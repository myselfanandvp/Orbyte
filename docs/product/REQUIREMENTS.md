# Requirements — Orbyte

## Functional Requirements

| ID | Requirement | Priority | Status | Notes |
|---|---|---|---|---|
| FR-01 | Employees can query organizational knowledge via natural language AI assistant | High | Planned | RAG pipeline; permission-aware retrieval |
| FR-02 | Quick access to HR policies and procedures | High | Planned | Structured data from Django ORM + vector search |
| FR-03 | View project documentation, goals, and participants | Medium | Planned | Project intelligence; document association |
| FR-04 | Find colleagues, roles, and department information | Medium | Planned | Employee directory; org/tenant scoping |
| FR-05 | Submit and track leave requests | Medium | Planned | HR leave management; workflow approvals |
| FR-06 | Route requests through appropriate approval chains | Medium | Planned | Workflow engine; RBAC |
| FR-07 | Upload and index new organizational documents | High | Planned | Document ingestion; chunking; embedding |
| FR-08 | Permission-aware access to all organizational data | Critical | Planned | Every operation scoped to user's org/dept/project |
| FR-09 | JWT authentication via HttpOnly cookies with Secure/SameSite | Critical | Implemented | Skeleton setup with Simple JWT |
| FR-10 | CORS configured with credentialed requests enabled | Critical | Implemented | Configured in settings.py (planned) |

## Non-Functional Requirements

| ID | Requirement | Priority | Status | Notes |
|---|---|---|---|---|
| NFR-01 | Permission-aware retrieval at all layers (ORM + vector search) | Critical | Planned | Security mandate; filter before LLM context |
| NFR-02 | WCAG 2.2 AA compliance for frontend UI | High | Planned | Accessibility target |
| NFR-03 | Vector search with acceptable latency | Medium | Planned | Depends on vector store and indexing |
| NFR-04 | Multi-tenant data isolation per organization | Critical | Planned | Tenant field on all major entities |
| NFR-05 | Idempotent operations for API mutations | Medium | Planned | Transaction safety; no duplicate side effects |
| NFR-06 | Snake_case <-> camelCase API mapping at one boundary layer | Medium | Planned | Strict DRY; centralize mapping |
| NFR-07 | Untrusted documents sanitized; isolation from request cycle | Critical | Planned | Prompt-injection risk; auditability |
| NFR-08 | WCAG 2.2 AA compliance for frontend UI | High | Planned | Accessibility target |
| NFR-09 | JWT in HttpOnly cookies with Secure/SameSite flags | Critical | Implemented | Skeleton setup |
| NFR-10 | CORS with credentialed requests | Critical | Planned | Configured in settings.py |

## Technical Requirements

| ID | Requirement | Priority | Status | Notes |
|---|---|---|---|---|
| TR-01 | Backend: Django + DRF under /api/v1/ | High | Implemented | URL prefix convention |
| TR-02 | Frontend: React + Vite + TypeScript + Tailwind | High | Implemented | Client-side framework |
| TR-03 | API contract: snake_case JSON <-> camelCase domain | High | Planned | Boundary mapping at services layer |
| TR-04 | Authentication: JWT in HttpOnly cookies | High | Implemented | Simple JWT skeleton |
| TR-05 | CORS: CORS_ALLOWED_ORIGINS + credentialed requests | High | Planned | settings.py configuration |
| TR-06 | Database: PostgreSQL via Django ORM | High | Planned | Migrations managed by Alemgak/Django |
| TR-07 | AI/ML: Adapter interfaces for LLM/embedding/vector store | High | Planned | Vendor independence |
| TR-08 | Untrusted documents: sanitize; isolate; audit | Critical | Planned | Prompt-injection defense |
| TR-08 | Environment: .env for secrets; never commit | High | Convention | Document in .env.example |