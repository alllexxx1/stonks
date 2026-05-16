from typing import Annotated

from fastapi import APIRouter, Depends
from stonks.auth.dependencies import get_current_user
from stonks.users.models import User

router = APIRouter()


@router.get("/summary")
async def portfolio_summary(_current_user: Annotated[User, Depends(get_current_user)]) -> dict[str, object]:
    return {
        "total_value": None,
        "currency": "RUB",
        "positions": [],
        "cash_balances": [],
        "message": "Portfolio calculations are implemented in the trading-engine slice.",
    }
