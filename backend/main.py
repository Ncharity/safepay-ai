import os
import secrets
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import JSON, Column, String, create_engine, delete, select
from sqlalchemy.orm import DeclarativeBase, Session
from sqlalchemy.pool import StaticPool

from .classifier import assess
from .explain import explain
from .guidance import retrieve


class Base(DeclarativeBase):
    pass


class Analysis(Base):
    __tablename__ = "analyses"
    id = Column(String, primary_key=True)
    owner = Column(String, index=True)
    date = Column(String)
    summary = Column(JSON)
    feedback = Column(String)


url = os.getenv("SAFEPAY_DB", "sqlite:///safepay.db")
engine = create_engine(
    url,
    **(
        {"poolclass": StaticPool, "connect_args": {"check_same_thread": False}}
        if url == "sqlite://"
        else {}
    ),
)
Base.metadata.create_all(engine)
app = FastAPI(
    title="SafePay AI",
    version="1.0.0",
    description="Independent educational AI prototype, not a validated financial fraud detection service.",
)


@app.middleware("http")
async def privacy(request: Request, call_next):
    if (
        request.method not in ("GET", "HEAD")
        and request.headers.get("x-safepay") != "1"
    ):
        return JSONResponse({"detail": "Missing request header"}, 403)
    if request.method in ("POST", "PATCH"):
        size = request.headers.get("content-length", "")
        if not size.isdecimal() or len(size) > 6 or int(size) > 32768:
            return JSONResponse({"detail": "Body missing or too large"}, 413)
    response = await call_next(request)
    if request.url.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Frame-Options"] = "DENY"
    return response


@app.exception_handler(RequestValidationError)
async def invalid(request, exc):
    return JSONResponse(
        {
            "detail": "Use 3-2000 characters with at least one word, or check the feedback choice."
        },
        422,
    )


class Message(BaseModel):
    text: str = Field(min_length=3, max_length=2000)
    save: bool = False

    @field_validator("text")
    @classmethod
    def readable(cls, value):
        if len(value.strip()) < 3 or not any(c.isalpha() for c in value):
            raise ValueError("Empty message")
        return value


class Vote(BaseModel):
    feedback: Literal["Helpful", "Incorrect"]


def browser(request, response):
    key = request.cookies.get("safepay")
    if not key or len(key) != 43:
        key = secrets.token_urlsafe(32)
        response.set_cookie(
            "safepay",
            key,
            httponly=True,
            samesite="strict",
            max_age=31536000,
            secure=request.url.scheme == "https",
        )
    return key


@app.post("/api/analyse")
def analyse(body: Message, request: Request, response: Response):
    summary = assess(body.text)
    uid = secrets.token_hex(16)
    if body.save:
        with Session(engine) as db:
            db.add(
                Analysis(
                    id=uid,
                    owner=browser(request, response),
                    date=datetime.now(UTC).isoformat(),
                    summary=summary,
                )
            )
            db.commit()
    docs = retrieve(summary)
    return {
        **summary,
        "id": uid if body.save else None,
        "guidance": docs,
        "explanation": None if body.save else explain(summary, docs),
    }


@app.get("/api/history")
def history(request: Request, response: Response):
    with Session(engine) as db:
        rows = db.scalars(
            select(Analysis)
            .where(Analysis.owner == browser(request, response))
            .order_by(Analysis.date.desc())
        )
        return [
            dict(id=r.id, date=r.date, feedback=r.feedback, **r.summary) for r in rows
        ]


@app.patch("/api/history/{uid}")
def vote(uid: str, body: Vote, request: Request, response: Response):
    with Session(engine) as db:
        row = db.scalar(
            select(Analysis).where(
                Analysis.owner == browser(request, response), Analysis.id == uid
            )
        )
        if not row:
            raise HTTPException(404, "Saved result not found")
        row.feedback = body.feedback
        db.commit()
    return body


@app.delete("/api/history/{uid}")
def remove(uid: str, request: Request, response: Response):
    with Session(engine) as db:
        db.execute(
            delete(Analysis).where(
                Analysis.owner == browser(request, response), Analysis.id == uid
            )
        )
        db.commit()
    return {"deleted": True}


if Path("frontend/dist/index.html").exists():
    app.mount("/", StaticFiles(directory="frontend/dist", html=True), name="ui")
