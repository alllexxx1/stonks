from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import CheckConstraint, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from stonks.core.database import Base, Money, TimestampMixin


class CashBalance(TimestampMixin, Base):
    __tablename__ = "cash_balances"
    __table_args__ = (
        UniqueConstraint("portfolio_id", "currency", name="uq_cash_balances_portfolio_currency"),
        CheckConstraint("available >= 0", name="cash_available_non_negative"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    portfolio_id: Mapped[UUID] = mapped_column(ForeignKey("portfolios.id"), index=True, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    available: Mapped[Decimal] = mapped_column(Money, nullable=False)
