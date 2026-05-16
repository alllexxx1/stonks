from stonks.core.config import Settings


def test_cors_origins_are_parsed_from_csv_env_value() -> None:
    settings = Settings(
        jwt_secret="test-secret-with-more-than-32-characters",
        cors_origins="http://localhost:3000, http://127.0.0.1:3000",
    )

    assert settings.cors_origin_list == [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
