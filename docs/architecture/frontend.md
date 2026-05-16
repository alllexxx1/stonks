# Frontend Architecture

The frontend is a Next.js app using the app router, strict TypeScript, Zod validation, and TanStack Query for authenticated server state.

Public pages are SEO-ready and can be statically rendered. Authenticated pages must not calculate authoritative balances, order results, positions, or P&L. They render data returned by backend APIs and generated contract clients.

The workspace uses `pnpm` because it handles monorepos cleanly: the root workspace file lists apps and packages, each app declares its dependencies, and pnpm builds a single dependency graph.
