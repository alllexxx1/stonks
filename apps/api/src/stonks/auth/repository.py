from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from stonks.auth.models import AuthAuditEvent, AuthSession, RefreshToken
from stonks.core.database import utcnow


class AuthRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add_session(self, auth_session: AuthSession) -> AuthSession:
        self.session.add(auth_session)
        await self.session.flush()
        return auth_session

    async def add_refresh_token(self, refresh_token: RefreshToken) -> RefreshToken:
        self.session.add(refresh_token)
        await self.session.flush()
        return refresh_token

    async def find_refresh_token_for_update(self, token_hash: str) -> RefreshToken | None:
        result = await self.session.execute(
            select(RefreshToken).where(RefreshToken.token_hash == token_hash).with_for_update()
        )
        return result.scalar_one_or_none()

    async def get_session_for_update(self, session_id: UUID) -> AuthSession | None:
        result = await self.session.execute(
            select(AuthSession).where(AuthSession.id == session_id).with_for_update()
        )
        return result.scalar_one_or_none()

    async def revoke_session(self, session_id: UUID) -> None:
        now = utcnow()
        await self.session.execute(
            update(AuthSession).where(AuthSession.id == session_id).values(revoked_at=now)
        )
        await self.session.execute(
            update(RefreshToken)
            .where(RefreshToken.session_id == session_id, RefreshToken.revoked_at.is_(None))
            .values(revoked_at=now)
        )

    async def revoke_all_user_sessions(self, user_id: UUID) -> None:
        now = utcnow()
        await self.session.execute(
            update(AuthSession).where(AuthSession.user_id == user_id).values(revoked_at=now)
        )
        await self.session.execute(
            update(RefreshToken)
            .where(RefreshToken.user_id == user_id, RefreshToken.revoked_at.is_(None))
            .values(revoked_at=now)
        )

    async def add_audit_event(
        self,
        *,
        event_type: str,
        user_id: UUID | None,
        session_id: UUID | None,
        ip_hash: str | None,
        user_agent: str | None,
    ) -> None:
        self.session.add(
            AuthAuditEvent(
                event_type=event_type,
                user_id=user_id,
                session_id=session_id,
                ip_hash=ip_hash,
                user_agent=user_agent,
                created_at=utcnow(),
            )
        )
