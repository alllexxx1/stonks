from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column
from stonks.core.database import Base, Money, Quantity


class LedgerEntry(Base):
    __tablename__ = "ledger_entries"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    portfolio_id: Mapped[UUID] = mapped_column(ForeignKey("portfolios.id"), index=True, nullable=False)
    order_id: Mapped[UUID | None] = mapped_column(ForeignKey("orders.id"), index=True)
    trade_id: Mapped[UUID | None] = mapped_column(ForeignKey("trades.id"), index=True)
    entry_type: Mapped[str] = mapped_column(String(48), nullable=False)
    currency: Mapped[str | None] = mapped_column(String(3))
    amount: Mapped[Decimal | None] = mapped_column(Money)
    instrument_id: Mapped[UUID | None] = mapped_column(ForeignKey("instruments.id"))
    quantity: Mapped[Decimal | None] = mapped_column(Quantity)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
