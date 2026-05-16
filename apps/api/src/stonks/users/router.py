from typing import Annotated

from fastapi import APIRouter, Depends
from stonks.auth.dependencies import get_current_user
from stonks.users.models import User
from stonks.users.schemas import UserProfile

router = APIRouter()


@router.get("/me", response_model=UserProfile)
async def me(current_user: Annotated[User, Depends(get_current_user)]) -> UserProfile:
    return UserProfile(
        id=current_user.id,
        email=current_user.email,
        display_name=current_user.display_name,
    )
