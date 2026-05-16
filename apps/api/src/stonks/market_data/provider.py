from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class ProviderInstrument:
    market: str
    exchange: str
    ticker: str
    name: str
    currency: str
    instrument_type: str
    trading_status: str


@dataclass(frozen=True)
class ProviderQuote:
    ticker: str
    last: Decimal
    quote_time: datetime
    bid: Decimal | None = None
    ask: Decimal | None = None


class MarketDataProvider(ABC):
    name: str

    @abstractmethod
    async def list_instruments(self) -> list[ProviderInstrument]:
        raise NotImplementedError

    @abstractmethod
    async def get_latest_quote(self, ticker: str) -> ProviderQuote:
        raise NotImplementedError

    @abstractmethod
    async def get_candles(self, ticker: str, timeframe: str) -> list[dict[str, object]]:
        raise NotImplementedError

    @abstractmethod
    async def get_trading_calendar(self, exchange: str) -> list[datetime]:
        raise NotImplementedError
