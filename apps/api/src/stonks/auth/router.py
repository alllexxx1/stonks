from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response, status
from sqlalchemy.ext.asyncio import AsyncSession
from stonks.auth.dependencies import get_current_user
from stonks.auth.schemas import LoginRequest, LogoutRequest, RefreshRequest, RegisterRequest, TokenPair
from stonks.auth.service import AuthService
from stonks.core.config import Settings, get_settings
from stonks.core.database import get_session
from stonks.users.models import User

router = APIRouter()


def request_ip(request: Request) -> str | None:
    return request.client.host if request.client else None


@router.post("/register", response_model=TokenPair, status_code=status.HTTP_201_CREATED)
async def register(
    payload: RegisterRequest,
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> TokenPair:
    return await AuthService(session, settings).register(
        payload,
        user_agent=request.headers.get("user-agent"),
        ip_address=request_ip(request),
    )


@router.post("/login", response_model=TokenPair)
async def login(
    payload: LoginRequest,
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> TokenPair:
    return await AuthService(session, settings).login(
        payload,
        user_agent=request.headers.get("user-agent"),
        ip_address=request_ip(request),
    )


@router.post("/refresh", response_model=TokenPair)
async def refresh(
    payload: RefreshRequest,
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> TokenPair:
    return await AuthService(session, settings).refresh(
        payload.refresh_token,
        user_agent=request.headers.get("user-agent"),
        ip_address=request_ip(request),
    )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    payload: LogoutRequest,
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> Response:
    await AuthService(session, settings).logout(
        payload.refresh_token,
        user_agent=request.headers.get("user-agent"),
        ip_address=request_ip(request),
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/logout-all-devices", status_code=status.HTTP_204_NO_CONTENT)
async def logout_all_devices(
    request: Request,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> Response:
    await AuthService(session, settings).logout_all(
        current_user,
        user_agent=request.headers.get("user-agent"),
        ip_address=request_ip(request),
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
