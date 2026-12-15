"""Optional local status API. The visualizer itself runs in the browser."""
import os
import uuid
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path

from dotenv import dotenv_values
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pymongo import AsyncMongoClient
from pymongo.errors import PyMongoError


class StatusCheckCreate(BaseModel):
    client_name: str = Field(min_length=1, max_length=80, pattern=r"\S")


class StatusCheck(StatusCheckCreate):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


def create_app(settings, client_factory=AsyncMongoClient):
    @asynccontextmanager
    async def lifespan(app):
        client = None
        app.state.checks = None
        try:
            if settings.get("MONGO_URL") and settings.get("DB_NAME"):
                client = client_factory(settings["MONGO_URL"], serverSelectionTimeoutMS=3000,
                                        tz_aware=True)
                app.state.checks = client[settings["DB_NAME"]].status_checks
            yield
        finally:
            if client is not None:
                await client.close()

    app = FastAPI(lifespan=lifespan)
    app.add_middleware(CORSMiddleware,
                       allow_origins=["http://127.0.0.1:3000", "http://localhost:3000"],
                       allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

    def checks():
        if app.state.checks is None:
            raise HTTPException(503, "Status storage is disabled")
        return app.state.checks

    @app.get("/api/")
    async def root():
        return {"message": "Hello World"}

    @app.post("/api/status", response_model=StatusCheck)
    async def create_status_check(payload: StatusCheckCreate):
        entry = StatusCheck(**payload.model_dump())
        try:
            await checks().insert_one(entry.model_dump())
        except PyMongoError:
            raise HTTPException(503, "Status storage unavailable") from None
        return entry

    @app.get("/api/status", response_model=list[StatusCheck])
    async def get_status_checks():
        try:
            return await checks().find({}, {"_id": False}).to_list(1000)
        except PyMongoError:
            raise HTTPException(503, "Status storage unavailable") from None

    return app


app = create_app({**dotenv_values(Path(__file__).with_name(".env")), **os.environ})
