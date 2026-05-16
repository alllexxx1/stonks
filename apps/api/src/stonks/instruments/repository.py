from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from stonks.instruments.models import Instrument


class InstrumentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def search(self, query: str | None, limit: int = 25) -> list[Instrument]:
        statement = select(Instrument).order_by(Instrument.market, Instrument.ticker).limit(limit)
        if query:
            pattern = f"%{query.strip()}%"
            statement = statement.where(or_(Instrument.ticker.ilike(pattern), Instrument.name.ilike(pattern)))
        result = await self.session.execute(statement)
        return list(result.scalars().all())
