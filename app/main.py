from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import engine
from app.routes import health


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(title="ClauseEdge", version="0.1.0", lifespan=lifespan)
app.include_router(health.router)
