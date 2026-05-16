from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import DateTime, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from stonks.core.database import Base, TimestampMixin


class Instrument(TimestampMixin, Base):
    __tablename__ = "instruments"
    __table_args__ = (UniqueConstraint("market", "ticker", name="uq_instruments_market_ticker"),)

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    market: Mapped[str] = mapped_column(String(24), nullable=False)
    exchange: Mapped[str] = mapped_column(String(24), nullable=False)
    ticker: Mapped[str] = mapped_column(String(32), index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(240), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    instrument_type: Mapped[str] = mapped_column(String(32), nullable=False)
    trading_status: Mapped[str] = mapped_column(String(32), nullable=False, default="tradable")


class MarketDataQuote(Base):
    __tablename__ = "market_data_quotes"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    instrument_id: Mapped[UUID] = mapped_column(index=True, nullable=False)
    bid: Mapped[Decimal | None] = mapped_column(Numeric(20, 8, asdecimal=True))
    ask: Mapped[Decimal | None] = mapped_column(Numeric(20, 8, asdecimal=True))
    last: Mapped[Decimal] = mapped_column(Numeric(20, 8, asdecimal=True), nullable=False)
    quote_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    provider: Mapped[str] = mapped_column(String(64), nullable=False)
    provider_metadata: Mapped[str | None] = mapped_column(String(2048))


class MarketDataCandle(Base):
    __tablename__ = "market_data_candles"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    instrument_id: Mapped[UUID] = mapped_column(index=True, nullable=False)
    timeframe: Mapped[str] = mapped_column(String(16), nullable=False)
    open: Mapped[Decimal] = mapped_column(Numeric(20, 8, asdecimal=True), nullable=False)
    high: Mapped[Decimal] = mapped_column(Numeric(20, 8, asdecimal=True), nullable=False)
    low: Mapped[Decimal] = mapped_column(Numeric(20, 8, asdecimal=True), nullable=False)
    close: Mapped[Decimal] = mapped_column(Numeric(20, 8, asdecimal=True), nullable=False)
    volume: Mapped[Decimal] = mapped_column(Numeric(28, 12, asdecimal=True), nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    provider: Mapped[str] = mapped_column(String(64), nullable=False)
