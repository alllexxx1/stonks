from datetime import timedelta

from stonks.core.database import utcnow
from stonks.core.security import compare_token_hash, generate_refresh_token, hash_refresh_token


def test_refresh_token_hash_is_not_raw_token() -> None:
    token = generate_refresh_token()

    assert hash_refresh_token(token) != token
    assert len(hash_refresh_token(token)) == 64
    assert compare_token_hash(hash_refresh_token(token), hash_refresh_token(token))
    assert not compare_token_hash(hash_refresh_token(token), hash_refresh_token("different-token"))


def test_token_expiration_fixture_uses_timezone_aware_datetimes() -> None:
    expires_at = utcnow() + timedelta(days=30)

    assert expires_at.tzinfo is not None
