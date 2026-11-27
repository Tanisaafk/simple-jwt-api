from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.db import init_db
from app.routers import items, users


def create_app() -> FastAPI:
    @asynccontextmanager
    async def lifespan(_: FastAPI):
        init_db()
        yield

    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description=(
            "A lightweight JWT-protected REST API built with **FastAPI** and **SQLite**.\n\n"
            "## Features\n"
            "- Account registration and bearer-token authentication\n"
            "- BCrypt password hashing\n"
            "- Authenticated CRUD for personal items\n"
            "- Interactive documentation at `/docs` and `/redoc`\n"
            "- Configurable database and JWT settings"
        ),
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ORIGINS != ["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(users.router)
    app.include_router(items.router)

    @app.get("/", tags=["health"], summary="API health")
    def health_check():
        """Return basic service status and documentation links."""
        return {
            "status": "ok",
            "app": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "docs": "/docs",
        }

    return app


app = create_app()
