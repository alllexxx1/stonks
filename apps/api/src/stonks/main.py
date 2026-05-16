from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from stonks.admin.router import router as admin_router
from stonks.auth.router import router as auth_router
from stonks.core.config import Settings, get_settings
from stonks.core.logging import configure_logging
from stonks.instruments.router import router as instruments_router
from stonks.portfolios.router import router as portfolios_router
from stonks.users.router import router as users_router


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    configure_logging(settings)

    app = FastAPI(
        title=settings.api_name,
        version="0.1.0",
        openapi_url="/openapi.json",
        docs_url="/docs" if settings.is_local else None,
        redoc_url="/redoc" if settings.is_local else None,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["Authorization", "Content-Type", "Idempotency-Key"],
    )

    app.include_router(auth_router, prefix="/auth", tags=["auth"])
    app.include_router(users_router, prefix="/users", tags=["users"])
    app.include_router(instruments_router, prefix="/instruments", tags=["instruments"])
    app.include_router(portfolios_router, prefix="/portfolio", tags=["portfolio"])
    app.include_router(admin_router, prefix="/admin", tags=["admin"])

    @app.get("/health", tags=["system"])
    async def health() -> dict[str, str]:
        return {"status": "ok", "environment": settings.environment}

    return app


app = create_app()
