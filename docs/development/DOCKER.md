# Docker Development Environment

Orbyte runs as three services: a React/Vite frontend, a Django REST backend, and PostgreSQL.

## Prerequisites

- Docker Engine
- Docker Compose v2.23.0 or newer (required for the `sync+restart` Compose Watch action)

## Start the stack

From the repository root:

    cp .env.example .env
    # Edit .env and set a private local password and Django secret.
    cd backend && uv lock && cd ..
    docker compose up --build --watch

The first startup builds the application images, installs Python and Node dependencies, waits for PostgreSQL to become healthy, applies Django migrations, and starts both development servers.

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/v1/
- Backend health: http://localhost:8000/api/v1/health/
- PostgreSQL: localhost:5432

## Development file synchronization

### Backend

The backend source directory is bind-mounted into the backend container at /workspace/backend. Django's development server watches Python files and reloads when they change. The Python environment is stored separately in the named orbyte_backend_venv volume, so host files cannot overwrite the container's virtual environment.

Python dependency metadata is copied into the image. Run `uv lock` in the backend directory before the first build and whenever dependencies change. The Docker image also refreshes its build-layer lock before installing, so the container can bootstrap from an out-of-date checked-in lock. Commit the regenerated host `uv.lock` together with `pyproject.toml`. Rebuild after dependency changes:

    cd backend
    uv lock
    cd ..
    docker compose up --build --watch backend

Commit pyproject.toml and uv.lock together.

### Frontend

The frontend does not use a host bind mount. Compose Watch synchronizes src/, public/, and index.html into the running container. Changes to the Vite configuration restart the frontend service. Changes to package.json or package-lock.json rebuild the image and reinstall dependencies.

Run Compose Watch with:

    docker compose up --watch

## Useful commands

    docker compose logs -f
    docker compose logs -f backend
    docker compose exec backend uv run --no-sync python /workspace/backend/manage.py check
    docker compose exec backend uv run --no-sync python /workspace/backend/manage.py createsuperuser
    docker compose exec backend uv run --no-sync python /workspace/backend/manage.py migrate
    docker compose exec backend sh
    docker compose down
    docker compose down --volumes

## Persistent data

PostgreSQL stores its data in the explicitly named Docker volume orbyte_postgres_data. Restarting or recreating containers does not remove this volume. The down --volumes command deletes it and permanently removes the database contents.

The backend virtual environment is stored in orbyte_backend_venv.

## Configuration and security

Compose reads optional values from the root .env file. .env is ignored by Git; .env.example documents the required variables.

The defaults in docker-compose.yml are for local development only. Before deploying, set a strong DJANGO_SECRET_KEY and POSTGRES_PASSWORD, set DJANGO_DEBUG=false, configure DJANGO_ALLOWED_HOSTS, and use a production-grade application server and reverse proxy. All published ports are bound to localhost for local development. Do not expose the Django development server or PostgreSQL port publicly.
