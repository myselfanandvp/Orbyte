# Local Development

Orbyte currently uses a local SQLite database and runs the frontend and backend directly on the host. Docker and a separate database server are not required.

## Prerequisites

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- Node.js 22+ and npm

## Configure environment

From the repository root:

```bash
cp .env.example .env
```

Set a private `DJANGO_SECRET_KEY` in `.env`. The example value is only a placeholder.

## Start the backend

```bash
cd backend
uv lock
uv sync
set -a
source ../.env
set +a
PYTHONPATH=src uv run python manage.py migrate
PYTHONPATH=src uv run python manage.py runserver
```

Django creates `backend/db.sqlite3` automatically when migrations run. The file is ignored by Git.

## Start the frontend

In a second terminal, from the repository root:

```bash
cd frontend
npm ci
npm run dev
```

## URLs

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/v1/
- Health check: http://localhost:8000/api/v1/health/
- Swagger UI: http://localhost:8000/api/v1/docs/

## Useful backend commands

Run these from `backend/` after activating the environment variables:

```bash
PYTHONPATH=src uv run python manage.py check
PYTHONPATH=src uv run python manage.py makemigrations --check
PYTHONPATH=src uv run pytest
PYTHONPATH=src uv run ruff check .
``

## Database notes

SQLite is the temporary local-development database. Back up `backend/db.sqlite3` if its data matters; it is intentionally not committed. SQLite is not the selected production database. A production database and migration plan must be decided before deployment.
