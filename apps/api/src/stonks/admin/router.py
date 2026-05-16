from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from stonks.auth.dependencies import get_current_user
from stonks.core.database import get_session
from stonks.market_data.models import MarketDataSyncRun
from stonks.users.models import User

router = APIRouter()


@router.get("/market-data/sync-runs")
async def market_data_sync_runs(
    _current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> list[dict[str, object]]:
    result = await session.execute(
        select(MarketDataSyncRun).order_by(MarketDataSyncRun.started_at.desc()).limit(20)
    )
    return [
        {
            "id": str(run.id),
            "provider": run.provider,
            "status": run.status,
            "started_at": run.started_at,
            "finished_at": run.finished_at,
            "error_message": run.error_message,
        }
        for run in result.scalars()
    ]
