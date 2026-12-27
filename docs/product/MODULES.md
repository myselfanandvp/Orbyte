# Modules — Orbyte

## Implemented Modules (Skeleton Setup)

| Module | Status | Evidence |
|---|---|---|
| Repository structure | Complete | `AGENTS.md`, `pyproject.toml`, `package.json`, `DESIGN.md` present |
| Frontend skeleton | Complete | React + Vite + Tailwind template with `App.tsx` |
| Backend skeleton | Complete | Django + DRF setup with Simple JWT authentication |
| Design system | Complete | `src/index.css` with color tokens; `DESIGN.md` with full specifications |
| Agent documentation | Complete | `AGENTS.md` (root), `/backend/AGENTS.md`, `/frontend/AGENTS.md` |

## Planned Modules (Full Orbyte Platform)

| Module | Description | Priority | Related Docs |
|---|---|---|---|
| **Identity and Authentication** | User accounts, JWT cookie auth, role-based access, permission system, password management, session handling | High | `AI_ARCHITECTURE.md`, `DATABASE_SCHEMA.md`, `/backend/AGENTS.md` |
| **Organization and Tenant Management** | Multi-tenant foundation; org creation; domain mapping; tenant settings; super admin overrides | High | `SYSTEM_ARCHITECTURE.md`, `DATABASE_SCHEMA.md` |
| **Employee Intelligence** | Employee directory; search and filtering; role/department assignments; org chart; contact information | High | `DATABASE_SCHEMA.md`, `PRODUCT_OVERVIEW.md` |
| **Department and People Management** | Department creation; hierarchical structure; manager assignments; headcount tracking; resource planning | Medium | `DATABASE_SCHEMA.md`, `PRODUCT_OVERVIEW.md` |
| **Project Intelligence** | Project tracking; goals and milestones; project documentation association; progress monitoring; project member management | High | `DATABASE_SCHEMA.md`, `PRODUCT_OVERVIEW.md`, `AI_ARCHITECTURE.md` |
| **Project Document Management** | Document upload per project; versioning; folder structure; access control per project; document metadata | High | `AI_ARCHITECTURE.md`, `DATABASE_SCHEMA.md`, `PRODUCT_OVERVIEW.md` |
| **Company Knowledge Management** | HR policies centralization; procedural documentation; frequently asked questions; knowledge base search; policy versioning | High | `AI_ARCHITECTURE.md`, `PRODUCT_OVERVIEW.md` |
| **Document Processing and Ingestion** | PDF/DOCX/text extraction; chunking strategy; embedding generation; vector store indexing; metadata extraction; format validation | Critical | `AI_ARCHITECTURE.md`, `DATABASE_SCHEMA.md` |
| **AI Assistant and RAG** | Natural language query interface; context construction from structured + semantic sources; answer generation with citations; uncertainty marking (Verified/Uncertain/Unavailable) | Critical | `AI_ARCHITECTURE.md`, `PRODUCT_OVERVIEW.md` |
| **HR and Leave Management** | Leave request submission; type selection; date picker; approval workflow; balance tracking; rejection reasons; leave history | Medium | `DATABASE_SCHEMA.md`, `PRODUCT_OVERVIEW.md`, `SYSTEM_ARCHITECTURE.md` |
| **Workflow and Approval Management** | Multi-step approval chains; condition routing; assigned actors; step completion; escalation; audit trail | Medium | `SYSTEM_ARCHITECTURE.md`, `DATABASE_SCHEMA.md` |
| **Organization Administration** | User management per org; role assignment; permission grants/revokes; tenant settings; subscription management | Medium | `SYSTEM_ARCHITECTURE.md`, `DATABASE_SCHEMA.md` |
| **Platform Super Administration** | Org-wide analytics; user impersonation; system configuration; security settings; audit log review; platform-wide actions | Low | `SYSTEM_ARCHITECTURE.md`, `DATABASE_SCHEMA.md` |
| **Audit, Security, and Analytics** | Action logging; security event monitoring; usage analytics; reports; compliance tracking; breach detection; data retention policies | Low | `SYSTEM_ARCHITECTURE.md`, `KNOWN_ISSUES.md` (future) |