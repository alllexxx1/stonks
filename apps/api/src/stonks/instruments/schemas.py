from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class InstrumentRead(BaseModel):
    id: UUID
    market: str
    exchange: str
    ticker: str
    name: str
    currency: str
    instrument_type: str
    trading_status: str


class QuoteRead(BaseModel):
    instrument_id: UUID
    bid: Decimal | None
    ask: Decimal | None
    last: Decimal
    quote_time: datetime
    provider: str
