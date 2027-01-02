# Orbyte Backend

Django REST Framework API for Orbyte's organization-scoped intelligence platform.

## Stack

Python 3.14+, Django 6.1, Django REST Framework, SQLite for local development, Simple JWT, credentialed CORS and CSRF protection.

## Configuration

The backend reads all Django environment values from the encrypted repository-root `env.yaml` file through `sopsy`. The application does not load `.env` files or use `env.example.yaml` as runtime configuration.

Before starting Django, make sure your SOPS age identity is available to the process. By default, SOPS-compatible tooling looks for the age key in its standard location; set `SOPS_AGE_KEY_FILE` if your key is stored elsewhere. Never put the private age key in this repository.

Do not decrypt the file into a plaintext `.env` file. Keep `env.yaml` encrypted and unchanged.

## Setup

Prerequisites: Python 3.14+, [uv](https://docs.astral.sh/uv/), and access to the age identity that can decrypt `env.yaml`.

From the repository root:

```bash
cd backend
uv sync
uv run python manage.py check
uv run python manage.py migrate
uv run python manage.py runserver
```

The SQLite database is created automatically at `backend/db.sqlite3`. It is local development data and is ignored by Git. No database server or container is required.

Run the frontend separately:

```bash
cd frontend
npm ci
npm run dev
```

Frontend: `http://localhost:5173`
Backend: `http://localhost:8000/api/v1/`

## API documentation

- Swagger UI: `/api/v1/docs/` (public)
- OpenAPI schema: `/api/v1/schema/` (public)

The documentation endpoints are intentionally public so developers can inspect the API before signing in. Protected operations in the generated schema continue to declare cookie JWT authentication. Swagger UI sends browser cookies automatically and adds the CSRF header for unsafe requests. The access cookie is HttpOnly; do not copy JWT values into Swagger UI or expose them in browser storage. Swagger UI loads its interface assets from jsDelivr, so the browser needs internet access for those assets.

## Browser authentication

1. Call `GET /api/v1/auth/csrf/` and retain the `csrftoken` cookie.
2. Send `X-CSRFToken` with every unsafe request (POST, PATCH and DELETE), including register, login, refresh and logout.
3. Access and refresh JWTs are stored only in HttpOnly cookies; JavaScript cannot read them.
4. Send requests with credentials enabled. Access lifetime is 10 minutes; refresh lifetime is 7 days with rotation and blacklist enabled.
5. Logout blacklists the refresh token and clears both cookies.

Production uses HTTPS, secure JWT cookies, exact CORS/CSRF origins, strict allowed hosts and a strong secret. SQLite is intended for local development; choose and configure a production database before deployment.

## API endpoints

All application endpoints are versioned under `/api/v1/`. Routes are composed in `config/api/v1/urls.py`; each domain application owns its resource routes in its own `urls.py`. Each app keeps its serializers, views, permissions and tests with its domain. Read-query construction belongs in `selectors.py`; multi-step business operations belong in `services.py`. These modules are introduced where the domain logic needs them rather than as empty boilerplate.

Detail resources support partial updates with PATCH, not full replacement with PUT. This keeps the API contract explicit and avoids exposing a replacement operation that the application does not implement.

### Service

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/health/` | Health check |

### Authentication and current user

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/auth/csrf/` | Obtain a CSRF token |
| POST | `/auth/register/` | Create an organization and its first administrator |
| POST | `/auth/login/` | Authenticate and set JWT cookies |
| POST | `/auth/refresh/` | Rotate/refresh JWT cookies |
| POST | `/auth/logout/` | Revoke refresh token and clear cookies |
| GET, PATCH | `/auth/me/` | Read or update the current user |

### Organization

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/organizations/me/` | Retrieve the current user's organization |

### Department

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET, POST | `/organizations/departments/` | List or create departments |
| GET, PATCH, DELETE | `/organizations/departments/{id}/` | Retrieve, update or delete a department |

### Employee

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET, POST | `/directory/employees/` | List or create employees |
| GET, PATCH, DELETE | `/directory/employees/{id}/` | Retrieve, update or deactivate an employee |

### Project

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET, POST | `/projects/` | List or create projects |
| GET, PATCH, DELETE | `/projects/{id}/` | Retrieve, update or delete a project |

### Knowledge source

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET, POST | `/knowledge/sources/` | List or create knowledge source metadata |
| GET, PATCH, DELETE | `/knowledge/sources/{id}/` | Retrieve, update or delete a knowledge source |

Collection endpoints use page-number pagination (25 records per page). Business queries are scoped to the authenticated user's organization. Cross-tenant project, department, manager and employee references are rejected. Knowledge APIs currently manage source metadata only; file parsing, embeddings, vector retrieval, RAG, leave/workflow management and audit events remain future modules.

## Checks

```bash
uv run python manage.py check
uv run python manage.py makemigrations --check
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

Initial migrations for the current domain models are included.
