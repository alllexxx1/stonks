import hashlib
from datetime import timedelta
from uuid import UUID

import jwt
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from stonks.auth.models import AuthSession, RefreshToken
from stonks.auth.repository import AuthRepository
from stonks.auth.schemas import LoginRequest, RegisterRequest, TokenPair
from stonks.cash.models import CashBalance
from stonks.core.config import Settings
from stonks.core.database import utcnow
from stonks.core.security import (
    create_access_token,
    decode_access_token,
    generate_refresh_token,
    hash_password,
    hash_refresh_token,
    verify_password,
)
from stonks.portfolios.models import Portfolio
from stonks.users.models import User
from stonks.users.repository import UserRepository


def hash_ip(ip_address: str | None) -> str | None:
    if not ip_address:
        return None
    return hashlib.sha256(ip_address.encode("utf-8")).hexdigest()


class AuthService:
    def __init__(self, session: AsyncSession, settings: Settings) -> None:
        self.session = session
        self.settings = settings
        self.auth_repo = AuthRepository(session)
        self.user_repo = UserRepository(session)

    async def register(
        self,
        payload: RegisterRequest,
        *,
        user_agent: str | None,
        ip_address: str | None,
    ) -> TokenPair:
        existing = await self.user_repo.find_by_email(str(payload.email))
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered")

        try:
            user = await self.user_repo.add(
                User(
                    email=str(payload.email).lower(),
                    password_hash=hash_password(payload.password),
                    display_name=payload.display_name,
                )
            )
            portfolio = Portfolio(user_id=user.id, name="Default", is_default=True)
            self.session.add(portfolio)
            await self.session.flush()
            self.session.add_all(
                [
                    CashBalance(portfolio_id=portfolio.id, currency="RUB", available=self.settings.starting_cash_rub),
                    CashBalance(portfolio_id=portfolio.id, currency="USD", available=self.settings.starting_cash_usd),
                ]
            )
            tokens = await self._create_session_tokens(
                user=user,
                user_agent=user_agent,
                ip_hash=hash_ip(ip_address),
                audit_event="register",
            )
            await self.session.commit()
        except Exception:
            await self.session.rollback()
            raise
        return tokens

    async def login(
        self,
        payload: LoginRequest,
        *,
        user_agent: str | None,
        ip_address: str | None,
    ) -> TokenPair:
        user = await self.user_repo.find_by_email(str(payload.email))
        ip_hash = hash_ip(ip_address)
        if not user or not verify_password(payload.password, user.password_hash):
            await self.auth_repo.add_audit_event(
                event_type="failed_login",
                user_id=user.id if user else None,
                session_id=None,
                ip_hash=ip_hash,
                user_agent=user_agent,
            )
            await self.session.commit()
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        try:
            tokens = await self._create_session_tokens(
                user=user,
                user_agent=user_agent,
                ip_hash=ip_hash,
                audit_event="login",
            )
            await self.session.commit()
        except Exception:
            await self.session.rollback()
            raise
        return tokens

    async def refresh(
        self,
        refresh_token: str,
        *,
        user_agent: str | None,
        ip_address: str | None,
    ) -> TokenPair:
        token_hash = hash_refresh_token(refresh_token)
        ip_hash = hash_ip(ip_address)
        async with self.session.begin():
            old_token = await self.auth_repo.find_refresh_token_for_update(token_hash)
            if old_token is None:
                await self.auth_repo.add_audit_event(
                    event_type="failed_refresh",
                    user_id=None,
                    session_id=None,
                    ip_hash=ip_hash,
                    user_agent=user_agent,
                )
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

            auth_session = await self.auth_repo.get_session_for_update(old_token.session_id)
            if auth_session is None or auth_session.revoked_at is not None:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session is revoked")

            now = utcnow()
            if old_token.rotated_at is not None:
                old_token.reuse_detected_at = now
                await self.auth_repo.revoke_session(old_token.session_id)
                await self.auth_repo.add_audit_event(
                    event_type="refresh_reuse_detected",
                    user_id=old_token.user_id,
                    session_id=old_token.session_id,
                    ip_hash=ip_hash,
                    user_agent=user_agent,
                )
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token reuse detected")

            if old_token.revoked_at is not None or old_token.expires_at <= now:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token expired or revoked")

            raw_new_refresh = generate_refresh_token()
            new_token = await self.auth_repo.add_refresh_token(
                RefreshToken(
                    session_id=old_token.session_id,
                    user_id=old_token.user_id,
                    token_hash=hash_refresh_token(raw_new_refresh),
                    expires_at=now + timedelta(days=self.settings.refresh_token_ttl_days),
                )
            )
            old_token.rotated_at = now
            old_token.replaced_by_token_id = new_token.id
            auth_session.last_used_at = now
            access = create_access_token(
                settings=self.settings,
                user_id=old_token.user_id,
                session_id=old_token.session_id,
                token_version=auth_session.token_version,
            )
            await self.auth_repo.add_audit_event(
                event_type="refresh",
                user_id=old_token.user_id,
                session_id=old_token.session_id,
                ip_hash=ip_hash,
                user_agent=user_agent,
            )
            return TokenPair(
                access_token=access,
                refresh_token=raw_new_refresh,
                expires_in=self.settings.access_token_ttl_seconds,
            )

    async def logout(self, refresh_token: str, *, user_agent: str | None, ip_address: str | None) -> None:
        token_hash = hash_refresh_token(refresh_token)
        async with self.session.begin():
            token = await self.auth_repo.find_refresh_token_for_update(token_hash)
            if token:
                await self.auth_repo.revoke_session(token.session_id)
                await self.auth_repo.add_audit_event(
                    event_type="logout",
                    user_id=token.user_id,
                    session_id=token.session_id,
                    ip_hash=hash_ip(ip_address),
                    user_agent=user_agent,
                )

    async def logout_all(self, user: User, *, user_agent: str | None, ip_address: str | None) -> None:
        async with self.session.begin():
            await self.auth_repo.revoke_all_user_sessions(user.id)
            await self.auth_repo.add_audit_event(
                event_type="logout_all_devices",
                user_id=user.id,
                session_id=None,
                ip_hash=hash_ip(ip_address),
                user_agent=user_agent,
            )

    async def authenticate_access_token(self, token: str) -> User:
        try:
            payload = decode_access_token(settings=self.settings, token=token)
        except jwt.PyJWTError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid access token") from exc

        user_id = payload.get("sub")
        session_id = payload.get("sid")
        token_version = payload.get("ver")
        if not isinstance(user_id, str) or not isinstance(session_id, str) or not isinstance(token_version, int):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Malformed access token")

        try:
            parsed_session_id = UUID(session_id)
        except ValueError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Malformed access token") from exc

        auth_session = await self.auth_repo.get_session_for_update(parsed_session_id)
        if not auth_session or auth_session.revoked_at is not None or auth_session.token_version != token_version:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session is no longer active")

        user = await self.user_repo.get(auth_session.user_id)
        if not user or not user.is_active:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User is inactive")
        return user

    async def _create_session_tokens(
        self,
        *,
        user: User,
        user_agent: str | None,
        ip_hash: str | None,
        audit_event: str,
    ) -> TokenPair:
        now = utcnow()
        auth_session = await self.auth_repo.add_session(
            AuthSession(user_id=user.id, last_used_at=now, user_agent=user_agent, ip_hash=ip_hash)
        )
        raw_refresh = generate_refresh_token()
        await self.auth_repo.add_refresh_token(
            RefreshToken(
                session_id=auth_session.id,
                user_id=user.id,
                token_hash=hash_refresh_token(raw_refresh),
                expires_at=now + timedelta(days=self.settings.refresh_token_ttl_days),
            )
        )
        await self.auth_repo.add_audit_event(
            event_type=audit_event,
            user_id=user.id,
            session_id=auth_session.id,
            ip_hash=ip_hash,
            user_agent=user_agent,
        )
        access = create_access_token(
            settings=self.settings,
            user_id=user.id,
            session_id=auth_session.id,
            token_version=auth_session.token_version,
        )
        return TokenPair(
            access_token=access,
            refresh_token=raw_refresh,
            expires_in=self.settings.access_token_ttl_seconds,
        )
