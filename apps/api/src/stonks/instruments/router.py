from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from stonks.core.database import get_session
from stonks.instruments.repository import InstrumentRepository
from stonks.instruments.schemas import InstrumentRead

router = APIRouter()


@router.get("", response_model=list[InstrumentRead])
async def search_instruments(
    session: Annotated[AsyncSession, Depends(get_session)],
    query: Annotated[str | None, Query(min_length=1, max_length=80)] = None,
) -> list[InstrumentRead]:
    instruments = await InstrumentRepository(session).search(query)
    return [InstrumentRead.model_validate(item, from_attributes=True) for item in instruments]
