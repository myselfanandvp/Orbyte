# User Roles — Orbyte

## Role Definitions (Planned)

Orbyte's multi-tenant architecture supports the following user roles, scoped to each organization:

| Role | Permissions | Typical User | Scope |
|---|---|---|---|
| **Employee** | - Read: own profile, own department, accessible projects, company knowledge relevant to their dept/project<br>- Submit: leave requests, document uploads (own files)<br>- Query: organizational knowledge via AI assistant (permission-filtered)<br>- View: company directory (own org only) | All staff | Per-organization; self-scoped |
| **Manager** | - All Employee permissions<br>- Approve/reject: leave requests for their team<br>- View: team members, project progress, department reports<br>- AI assistant access with team-scoped filtering | Team leads, department heads | Per-organization; team-scoped |
| **Department Admin** | - All Manager permissions<br>- Manage: department members, department settings<br>- View: all department-related projects and knowledge | Dept heads | Per-department within org |
| **Organization Admin** | - All Department Admin permissions<br>- Manage: users, roles, permissions within org<br>- View: org-wide analytics, all projects, all knowledge<br>- Configuration: org settings, subscription, integrations | Org managers, ops leads | Per-organization |
| **Super Administrator** | - All Org Admin permissions<br>- Org-wide impersonation<br>- Platform-wide configuration<br>- Access: all organizations in multi-org setup<br>- User management across orgs<br>- System-wide security and audit controls | System admins, DevOps | Cross-organization; global |

## Permission Scoping Rules

- **Organization-level:** All data within the user's assigned tenant/organization
- **Department-level:** Data within user's assigned department (subset of tenant)
- **Project-level:** Data within projects user has explicit access to
- **Self-scoped:** Employees can only access their own profile and submitted data

## Permission-Aware RAG

For AI assistant queries:

1. Extract user's role and organizational scope from authentication context
2. Filter vector search results by: `tenant_id = user_tenant_id` AND (department access OR project access OR self-scoped)
3. Cross-reference document ownership against user's role permissions
4. Only permission-approved snippets supplied to LLM context

## Role Implementation Status

| Role | Status | Notes |
|---|---|---|
| Employee | Skeleton only | No Django models or React components implemented yet |
| Manager | Not implemented | Planned for MVP |
| Department Admin | Not implemented | Planned for MVP |
| Organization Admin | Not implemented | Planned for MVP |
| Super Administrator | Not implemented | Planned for future phases |