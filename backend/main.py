"""
╔══════════════════════════════════════════════════════╗
║   AIVONEX — AI Email Reply Assistant  v2.0           ║
║   Backend: FastAPI + Anthropic Claude                ║
╚══════════════════════════════════════════════════════╝
"""

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from app.routers import email_router
from app.utils.logger import log
from config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    log.info("🚀  AIVONEX Email Reply Assistant API  —  Starting up")
    log.info(f"    Model  : {settings.MODEL_ID}")
    log.info(f"    Debug  : {settings.DEBUG}")
    yield
    log.info("🛑  API shutting down gracefully.")


app = FastAPI(
    title       = "AIVONEX — AI Email Reply Assistant",
    description = "Generates professional replies for client, HR, and business emails using Claude AI.",
    version     = "2.0.0",
    docs_url    = "/docs",
    redoc_url   = "/redoc",
    lifespan    = lifespan,
)

# ── CORS ───────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins     = settings.ALLOWED_ORIGINS,
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

# ── Routers ────────────────────────────────────────────────────────────────────
app.include_router(email_router.router, prefix="/api/v1/email", tags=["📧 Email"])


# ── Health ─────────────────────────────────────────────────────────────────────
@app.get("/", tags=["🏥 Health"])
async def root():
    return {
        "status" : "ok",
        "service": "AIVONEX Email Reply Assistant",
        "version": "2.0.0",
    }


@app.get("/health", tags=["🏥 Health"])
async def health():
    return JSONResponse({"status": "healthy", "model": settings.MODEL_ID})


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host    = "0.0.0.0",
        port    = 8000,
        reload  = settings.DEBUG,
        workers = 1,
    )
