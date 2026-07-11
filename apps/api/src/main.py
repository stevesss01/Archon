from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from src.clients.qdrant import qdrant_client
from src.clients.redis import redis_client
from src.core.config import settings
from src.database.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))

    await redis_client.ping()
    await qdrant_client.get_collections()

    yield

    await redis_client.aclose()
    await qdrant_client.close()
    await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "archon-api",
        "version": settings.app_version,
    }