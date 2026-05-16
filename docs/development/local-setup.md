# Local Setup

## Python

The project is configured for Python 3.13 and `uv`.

Useful commands:

```bash
uv sync --extra dev
uv run uvicorn stonks.main:app --app-dir apps/api/src --reload
uv run ruff check .
uv run mypy apps/api/src
```

Do not run `pytest` in this repository while the current project instruction forbids it.

## JavaScript and TypeScript

This monorepo uses `pnpm`.

Install pnpm with Corepack if needed:

```bash
corepack enable
corepack prepare pnpm@9.12.3 --activate
pnpm install
```

Run the web app:

```bash
pnpm dev:web
```

`node_modules`, local env files, build output, logs, coverage reports, and key material are ignored by git.

## Containers

The repository includes Dockerfiles for the API and web app plus a Compose file for local containers:

```bash
docker compose up --build
```

The services expose:

- API: `http://localhost:8000`
- Web: `http://localhost:3000`
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

The API container receives container-internal database and Redis URLs, so it connects to `postgres` and `redis` service names rather than `localhost`.
