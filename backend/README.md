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

- Swagger UI: `/api/v1/docs/`
- OpenAPI schema: `/api/v1/schema/`

Both endpoints require an authenticated user. Sign in through the API first so the browser has the HttpOnly access cookie. Keep the documentation page on the same origin as the API. Swagger UI loads its interface assets from jsDelivr, so the browser needs internet access for those assets.

The generated schema documents Orbyte's access cookie as `cookieAuth`. Swagger UI sends browser cookies automatically and adds the CSRF header for unsafe requests. The access cookie is HttpOnly; do not copy JWT values into Swagger UI or expose them in browser storage.

## Browser authentication

1. Call `GET /api/v1/auth/csrf/` and retain the `csrftoken` cookie.
2. Send `X-CSRFToken` with POST requests to register, login, refresh and logout.
3. Access and refresh JWTs are stored only in HttpOnly cookies; JavaScript cannot read them.
4. Send requests with credentials enabled. Access lifetime is 10 minutes; refresh lifetime is 7 days with rotation and blacklist enabled.
5. Logout blacklists the refresh token and clears both cookies.

Production uses HTTPS, secure JWT cookies, exact CORS/CSRF origins, strict allowed hosts and a strong secret. SQLite is intended for local development; choose and configure a production database before deployment.

## API

- `GET /api/v1/health/`
- `GET /api/v1/auth/csrf/`
- `POST /api/v1/auth/register/` — create organization and first org admin atomically
- `POST /api/v1/auth/login/`, `POST /api/v1/auth/refresh/`, `POST /api/v1/auth/logout/`
- `GET/PATCH /api/v1/auth/me/`
- `GET /api/v1/organizations/me/`
- `GET/POST /api/v1/organizations/departments/`; `GET/PATCH/DELETE /api/v1/organizations/departments/{id}/`
- `GET/POST /api/v1/directory/employees/`; `GET/PATCH/DELETE /api/v1/directory/employees/{id}/`
- `GET/POST /api/v1/projects/`; `GET/PATCH/DELETE /api/v1/projects/{id}/`
- `GET/POST /api/v1/knowledge/sources/`; `GET/PATCH/DELETE /api/v1/knowledge/sources/{id}/`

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
