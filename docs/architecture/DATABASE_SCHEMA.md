# Database Schema — Orbyte

## Current Implementation

The skeleton project has no database models implemented. The backend `pyproject.toml` depends only on `djangorestframework-simplejwt`. No Django apps, models, or migrations exist yet.

## Planned Data Model

Based on the product requirements, the following entities are planned. Entity-relationship diagrams will be added once models are implemented.

### Planned Entities

| Entity | Key Fields | Relationships |
|---|---|---|
| **Tenant/Organization** | `id`, `name`, `domain`, `subscription_tier`, `is_active` | Has many Departments, Projects, Employees |
| **Department** | `id`, `name`, `description`, `manager` (FK Employee), `tenant` | Belongs to Tenant; has many Employees, Projects |
| **Employee** | `id`, `user` (FK User), `first_name`, `last_name`, `email`, `department` (FK Department), `role`, `hire_date`, `is_active` | Belongs to Department; manages many Projects; many Employees per Project (members) |
| **Project** | `id`, `name`, `description`, `owner` (FK Employee), `tenant` (FK Tenant), `status`, `start_date`, `end_date` | Belongs to Tenant; owned by Employee; has many Documents, many Employees (members) |
| **ProjectDocument** | `id`, `title`, `file`, `uploaded_by` (FK Employee), `tenant`, `status` (Indexed/Processing/Failed), `chunk_count`, `created_at` | Belongs to Tenant; uploaded by Employee; many Chunks |
| **Chunk** | `id`, `content`, `token_count`, `embedding` (vector), `project_document` (FK ProjectDocument), `created_at` | Belongs to ProjectDocument; used for vector search |
| **HRPolicy** | `id`, `title`, `content`, `category`, `effective_date`, `expiration_date`, `tenant` | Belongs to Tenant; versioned policy document |
| **LeaveRequest** | `id`, `employee` (FK Employee), `type`, `start_date`, `end_date`, `status`, `approved_by` (FK Employee), `reason`, `created_at` | Belongs to Employee; approved by Manager/SupAdmin |
| **Workflow** | `id`, `name`, `description`, `status`, `trigger`, `tenant` | Many Steps; belongs to Tenant |
| **WorkflowStep** | `id`, `action_type`, `order`, `condition`, `assigned_to` (FK Employee), `workflow` | Belongs to Workflow; action order defined |

### Structured Data vs Semantic Knowledge

| Category | Examples | Retrieval Method |
|---|---|---|
| **Structured** | Employee info, leave balances, project metadata, roles/permissions | Django ORM queries (authoritative source) |
| **Semantic** | HR policies, project documentation, technical specs, procedures | Vector search over Chunks/HRPolicy content |

Permission-aware retrieval is a mandatory security requirement: vector search results must be filtered by tenant/organization/department/project permissions _before_ supplying context to the LLM.

### Indexes and Unique Constraints (Planned)

- `Tenant.domain` — Unique (per-organization domain mapping)
- `Employee.email` — Unique (per-tenant)
- `HRPolicy.title` + `tenant` — Unique combination
- `Project.name` + `tenant` — Unique combination

### Tenant Relationships

All major entities have a `tenant` (FK to Tenant/Organization) field ensuring multi-tenancy. Each organization's data is isolated; users can only access data within their assigned organization.

### Data Integrity Rules (Planned)

- Cascade deletes for employee → user, project → documents (with audit logging)
- Validation that leave dates are reasonable (start before end, not in far past/future)
- Project ownership must belong to an employee of the same tenant
- Department manager must be an employee of that department