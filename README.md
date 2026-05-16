# Stonks

Stonks is a production-oriented broker simulator for Russian and US market instruments.

The repository is a monorepo so the backend, frontend, contracts, docs, and deployment assets can evolve together while remaining independently deployable.

## Layout

```text
apps/api       FastAPI backend
apps/web       Next.js frontend
packages/contracts  OpenAPI/generated client home
docs           Product and architecture docs
infra          Deployment and local infrastructure templates
```

## Local Development

Python is managed with `uv` and the project uses the virtual environment you already created.

JavaScript/TypeScript is configured for `pnpm` workspaces. In practice:

- `package.json` at the repo root defines shared scripts.
- `pnpm-workspace.yaml` tells pnpm where apps/packages live.
- each JS app keeps its own `package.json`.
- dependencies install once into a workspace graph under `node_modules/`, which is ignored by git.

See [docs/development/local-setup.md](docs/development/local-setup.md) for setup details.
