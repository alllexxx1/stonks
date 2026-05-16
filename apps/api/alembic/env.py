from logging.config import fileConfig

from alembic import context
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config
from stonks.auth.models import AuthAuditEvent, AuthSession, RefreshToken
from stonks.cash.models import CashBalance
from stonks.core.config import get_settings
from stonks.core.database import Base
from stonks.instruments.models import Instrument, MarketDataCandle, MarketDataQuote
from stonks.leaderboard.models import LeaderboardSnapshot
from stonks.ledger.models import LedgerEntry
from stonks.market_data.models import MarketDataSyncRun
from stonks.orders.models import IdempotencyKey, Order
from stonks.portfolios.models import Portfolio
from stonks.positions.models import Position
from stonks.trades.models import Trade
from stonks.users.models import User

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata
settings = get_settings()

_models = (
    AuthAuditEvent,
    AuthSession,
    RefreshToken,
    CashBalance,
    Instrument,
    MarketDataCandle,
    MarketDataQuote,
    LeaderboardSnapshot,
    LedgerEntry,
    MarketDataSyncRun,
    IdempotencyKey,
    Order,
    Portfolio,
    Position,
    Trade,
    User,
)


def run_migrations_offline() -> None:
    context.configure(
        url=str(settings.database_url).replace("+asyncpg", ""),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    configuration = config.get_section(config.config_ini_section, {})
    configuration["sqlalchemy.url"] = str(settings.database_url)
    connectable = async_engine_from_config(configuration, prefix="sqlalchemy.", pool_pre_ping=True)

    async with connectable.connect() as connection:
        await connection.run_sync(run_sync_migrations)
    await connectable.dispose()


def run_sync_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    import asyncio

    asyncio.run(run_migrations_online())
