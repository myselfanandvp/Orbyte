# System Architecture — Orbyte

## High-Level Architecture

Orbyte is designed as a full-stack monorepo with separated backend and frontend concerns.

```
+---------------------+          +---------------------+
|  Frontend (React)   | <----->  |  Backend (Django DRF) |
+---------------------+          +---------------------+
       |                               |
       | HTTPS/JSON API (v1)          | PostgreSQL
       | withHttpOnly JWT cookies     |
       |                              |
       +----------+                   +----------
                  v                        v
        Vite + Tailwind              Django ORM
        React 19                      Simple JWT
```

## Application Boundaries

### Backend

- **Framework:** Django 5.x + Django REST Framework
- **API:** All endpoints under `/api/v1/`
- **Authentication:** JWT via `HttpOnly` cookies (Simple JWT)
- **CORS:** Configured in `config/settings.py` via `CORS_ALLOWED_ORIGINS`
- **Database:** PostgreSQL via Django ORM
- **AI/ML Abstraction:** Adapter interfaces planned in `apps/ai/` or `apps/knowledge/`; vendor SDKs not called directly from views or serializers
- **Permission-Aware RAG:** Filter by tenant/organization, department, and project permissions at retrieval time _before_ supplying context to the LLM
- **Untrusted Documents:** Ingestion/parsing isolated from synchronous HTTP requests; inputs sanitized; traceability/auditability maintained

### Frontend

- **Framework:** React 19 + TypeScript + Vite
- **Styling:** Tailwind CSS v4 with color tokens from `src/index.css`
- **API Calls:** `/api/v1/` backend boundary; snake_case to camelCase mapping at service/adapter layer
- **Auth:** Credentialed requests with `withCredentials`; tokens stored in `HttpOnly` cookies (never `localStorage`)
- **State Management:** Feature-based hooks and services; explicit `loading`, `empty`, and `error` state handling
- **Design System:** Color tokens, typography, spacing, and layout from `DESIGN.md`

### Data Flow

1. **User query** → Frontend sends credentialed API request to `/api/v1/`
2. **Backend** authenticates JWT, scopes query by user's organization/permissions
3. **Backend** may invoke AI/RAG pipeline if query relates to knowledge/documents
4. **Document ingestion** (if applicable): upload → parse → chunk → embed → store in vector store
5. **Retrieval:** Vector search + permission filtering + optional reranking
6. **Context construction:** Authoritative data + relevant document snippets
7. **Answer generation:** LLM produces response with source citations
8. **Frontend** renders answer text separately from citations

## External Integrations

- **AI Provider:** Abstraction layer planned; not yet configured
- **Vector Database:** Not yet implemented; extension or separate service planned
- **Email Provider:** Not yet implemented (for workflow notifications)
- **External Document Stores:** Not yet implemented

## Communication Patterns

- **Backend→Database:** Django ORM with `select_related()` and `prefetch_related()` to prevent N+1 queries
- **Backend↔Frontend:** HTTPS JSON API via `/api/v1/`; snake_case API contract mapped to camelCase domain models at boundary
- **Authentication:** JWT rotation/refresh handling with CSRF protection on cookie-authenticated mutations

## Deployment Architecture

- **Docker:** Configuration planned (not yet present in skeleton)
- **Environment Variables:** `.env` files for secrets; never committed
- **Static Files:** Collected via `collectstatic` (Django); Vite build output (frontend)
- **Logging:** Django logging configured in `settings.py`; frontend error boundaries

## Architectural Constraints

| Constraint | Description |
|---|---|
| Snake/Camel Mapping | API payload mapping (`snake_case` <-> `camelCase`) at one boundary layer only |
| No Direct SDK Calls | LLM/embedding/vendor SDKs wrapped behind adapter interfaces |
| Permission-Aware | Every org/knowledge/RAG operation scoped to user's organization and permissions |
| Untrusted Input | Documents and retrieved chunks treated as untrusted; prompt-injection risk acknowledged |
| HttpOnly Cookies | JWT stored in `HttpOnly` cookies with `Secure`/`SameSite` flags |
| Single Source of Truth | `src/index.css` is the exclusive source of truth for all project colors |
| Explicit Fields | Serializers declare explicit `fields`; never `"__all__"` |
| Feature-Based | Frontend organized by feature domains; backend by domain apps |