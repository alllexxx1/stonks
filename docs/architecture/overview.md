# Architecture Overview

Stonks is a monorepo with independently deployable applications:

- `apps/api` contains the FastAPI backend and owns business rules.
- `apps/web` contains the Next.js frontend and owns presentation and client-side validation.
- `packages/contracts` contains OpenAPI-derived client artifacts.
- `docs` explains product and engineering decisions.
- `infra` will hold deployment and environment assets.

The monorepo keeps API contracts, docs, and app changes reviewable together while still allowing separate backend and frontend release pipelines.
