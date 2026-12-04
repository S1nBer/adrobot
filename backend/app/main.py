from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.services.keitaro_mock import keitaro_mock as keitaro
from app.db.base import Base
from app.db.session import engine
from app.api import campaigns

from app.db import models  


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await keitaro.close()


app = FastAPI(title="Adrobot Test API", version="0.1.0", lifespan=lifespan)

app.include_router(campaigns.router, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health():
    return {"status": "ok"}