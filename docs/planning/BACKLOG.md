# Backlog — Orbyte

## Prioritized Backlog

### Critical (Must Have for MVP)
| ID | Title | Description | Estimate | Status |
|---|---|---|---|---|
| CB-01 | Document Ingestion Pipeline | PDF/DOCX text extraction, chunking, embedding generation, vector store indexing | Large | Planned |
| CB-02 | AI Assistant with RAG | Natural language query interface; context construction from structured + semantic sources; answer generation with citations | Large | Planned |
| CB-03 | Permission-Aware Retrieval | Vector search filtered by tenant/organization/department/project permissions before LLM context | Large | Planned |
| CB-04 | User Authentication (JWT) | JWT cookie-based auth with HttpOnly Secure/SameSite flags, refresh/rotation, CSRF | Medium | Planned |
| CB-05 | Organization/Tenant Models | Multi-tenant foundation with tenant isolation per organization | Medium | Planned |

### High (Should Have for MVP)
| ID | Title | Description | Estimate | Status |
|---|---|---|---|---|
| HB-01 | Employee Directory | Employee models, search, role/department assignment, org chart basics | Medium | Planned |
| HB-02 | Project Intelligence | Project models, tracking, documentation association, member management | Medium | Planned |
| HB-03 | Leave Request System | Leave submission, approval workflow, balance tracking | Medium | Planned |
| HB-04 | Project Document Management | Per-project document upload, versioning, access control | Medium | Planned |

### Medium (Nice to Have)
| ID | Title | Description | Estimate | Status |
|---|---|---|---|---|
| MB-01 | Department Management | Department creation, hierarchical structure, manager assignments | Low | Planned |
| MB-02 | Organization Administration | User management per org, role assignment, permission grants/revokes | Low | Planned |
| MB-03 | Workflow Engine | Multi-step approval chains, condition routing, step completion tracking | Low | Planned |
| MB-04 | AI Uncertainty Marking | Verified/Uncertain/Unavailable answer categorization with citations | Low | Planned |

### Low (Future Phase)
| ID | Title | Description | Estimate | Status |
|---|---|---|---|---|
| LB-01 | Super Administration | Org-wide analytics, user impersonation, system configuration, cross-org access | Low | Planned |
| LB-02 | Audit and Analytics | Action logging, security monitoring, usage reports, compliance tracking | Low | Planned |
| LB-03 | Advanced Search Filters | Full-text search, metadata filtering, date range filters on documents/knowledge | Low | Planned |
| LB-04 | Plugin Extensibility | Plugin system for custom workflows and integrations | Low | Planned |