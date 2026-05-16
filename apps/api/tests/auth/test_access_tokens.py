from uuid import uuid4

import jwt
import pytest
from stonks.core.config import Settings
from stonks.core.security import create_access_token, decode_access_token


def test_access_token_contains_required_session_claims() -> None:
    settings = Settings(jwt_secret="test-secret-with-more-than-32-characters")
    user_id = uuid4()
    session_id = uuid4()

    token = create_access_token(
        settings=settings,
        user_id=user_id,
        session_id=session_id,
        token_version=7,
    )
    payload = decode_access_token(settings=settings, token=token)

    assert payload["sub"] == str(user_id)
    assert payload["typ"] == "access"
    assert payload["sid"] == str(session_id)
    assert payload["ver"] == 7
    assert isinstance(payload["jti"], str)
    assert isinstance(payload["iat"], int)
    assert isinstance(payload["exp"], int)


def test_decode_access_token_rejects_wrong_token_type() -> None:
    settings = Settings(jwt_secret="test-secret-with-more-than-32-characters")
    token = jwt.encode(
        {"sub": str(uuid4()), "typ": "refresh"},
        settings.jwt_secret,
        algorithm=settings.jwt_algorithm,
    )

    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token(settings=settings, token=token)
