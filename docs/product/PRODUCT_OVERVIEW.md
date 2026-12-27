# Product Overview — Orbyte

## Vision

Orbyte aims to be an AI-Powered Organizational Intelligence Platform that makes organizational information accessible through a permission-aware AI assistant, connecting employees with HR policies, projects, project documentation, people, and internal workflows.

## Target Users

- Employees searching for internal knowledge and policies
- Managers needing project and team visibility
- HR administrators managing leave and policies
- Super administrators overseeing the entire organization

## Problems Being Solved

- Organizational knowledge siloed in documents, wikis, and disparate systems
- Employees unable to find relevant information quickly
- HR and administrative teams overwhelmed with repetitive information requests
- Lack of permission-aware access to sensitive company data
- Inconsistent onboarding and offboarding information delivery

## Core Use Cases

1. **Employee Self-Service:** Employees query organizational knowledge via AI assistant
2. **Policy Lookup:** Quick access to HR policies and procedures
3. **Project Visibility:** View project documentation, goals, and participants
4. **People Directory:** Find colleagues, roles, and department information
5. **Leave and HR Management:** Submit and track leave requests
6. **Workflow Approvals:** Route requests through appropriate approval chains
7. **Knowledge Ingestion:** Upload and index new organizational documents

## Functional Boundaries — Currently Implemented

| Feature | Status |
|---|---|
| Project skeleton (Django + DRF setup, React + Vite template) | Implemented |
| AI assistant with RAG pipeline | Not implemented |
| Document ingestion and vector search | Not implemented |
| User authentication with JWT cookies | Skeleton setup only |
| Organization/tenant management | Not implemented |
| Employee/project/people databases | Not implemented |
| API v1 endpoints | Not implemented |
| Permission-aware RAG retrieval | Not implemented |

## Functional Boundaries — Planned

| Feature | Description |
|---|---|
| AI Assistant | Natural language query interface with cited answers |
| RAG Pipeline | Document ingestion → chunking → embedding → vector storage → retrieval → answer generation |
| Document Management | Upload, index, search, and version organizational documents |
| Employee Directory | Search and view employee information with roles/departments |
| Project Management | Create, track, and organize projects and documentation |
| HR Leave System | Submit, approve, and track leave requests |
| Workflow Engine | Multi-step approval workflows with RBAC |
| Multi-tenancy | Organization-isolated data and permissions |
| Audit Logging | Track user actions and system changes |

## Non-Functional Requirements

- **Security:** Permission-aware retrieval at all times; untrusted document handling; JWT in HttpOnly cookies
- **Performance:** Vector search with acceptable latency; efficient chunking and embedding
- **Scalability:** Multi-tenant architecture; PostgreSQL with proper indexing
- **Accessibility:** WCAG 2.2 AA compliance for frontend
- **Reliability:** Idempotent operations; transaction safety for writes

## Future Product Direction

 evolution into a multi-tenant enterprise SaaS application with extensible plugin architecture for custom workflows and integrations.