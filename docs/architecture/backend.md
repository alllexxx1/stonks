# Backend Architecture

The backend is organized by domains under `apps/api/src/stonks`. Routers handle HTTP concerns, repositories handle persistence, and services enforce business rules and transactions.

Financial values use database `Numeric` columns and Python `Decimal` values. Balance-changing operations must run in database transactions and use row-level locking where cash, positions, or token sessions are mutated.

Schema changes are represented by Alembic migrations. The initial migration creates auth, portfolio, instrument, market-data, order, trade, position, cash, ledger, leaderboard, and sync-run tables.
