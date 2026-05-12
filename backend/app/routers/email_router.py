"""
AIVONEX — Email Router
All API endpoints for email reply generation.
"""

from __future__ import annotations
from fastapi import APIRouter, HTTPException, Query, status
from uuid import uuid4
from datetime import datetime, timezone

from app.models.schemas import (
    GenerateRequest, GenerateResponse,
    BatchRequest, BatchResponse,
    HistoryItem, HistoryResponse,
    OptionsResponse,
    EmailType, ReplyTone, ReplyLength,
)
from app.services.ai_service import ai_service
from app.utils.logger import log

router  = APIRouter()
_history: list[dict] = []          # In-memory store (replace with DB in production)
MAX_HISTORY = 100


# ══════════════════════════════════════════════════════════════════════════════
#  POST /generate  — single reply
# ══════════════════════════════════════════════════════════════════════════════
@router.post(
    "/generate",
    response_model  = GenerateResponse,
    status_code     = status.HTTP_200_OK,
    summary         = "Generate a single professional email reply",
    description     = (
        "Accepts an original email with configuration options and returns an "
        "AI-generated reply using Claude Sonnet."
    ),
)
async def generate_reply(req: GenerateRequest) -> GenerateResponse:
    try:
        result = await ai_service.generate_reply(req)

        # Persist to in-memory history
        _history.insert(0, {
            "id"        : str(uuid4()),
            "email_type": result.email_type,
            "tone"      : result.tone,
            "length"    : result.length,
            "reply"     : result.reply,
            "preview"   : result.reply[:100],
            "word_count": result.word_count,
            "timestamp" : datetime.now(timezone.utc).isoformat(),
        })
        if len(_history) > MAX_HISTORY:
            _history.pop()

        return result

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        log.error(f"generate_reply failed: {exc}")
        raise HTTPException(
            status_code = 500,
            detail      = "AI generation failed. Please retry in a moment.",
        )


# ══════════════════════════════════════════════════════════════════════════════
#  POST /generate/batch  — up to 10 replies
# ══════════════════════════════════════════════════════════════════════════════
@router.post(
    "/generate/batch",
    response_model  = BatchResponse,
    status_code     = status.HTTP_200_OK,
    summary         = "Generate up to 10 email replies in one request",
)
async def generate_batch(batch: BatchRequest) -> BatchResponse:
    try:
        replies, failed = await ai_service.generate_batch(batch.requests)
        return BatchResponse(
            success = failed == 0,
            replies = replies,
            total   = len(replies),
            failed  = failed,
        )
    except Exception as exc:
        log.error(f"generate_batch failed: {exc}")
        raise HTTPException(status_code=500, detail="Batch generation failed.")


# ══════════════════════════════════════════════════════════════════════════════
#  GET /history  — last N replies
# ══════════════════════════════════════════════════════════════════════════════
@router.get(
    "/history",
    response_model = HistoryResponse,
    status_code    = status.HTTP_200_OK,
    summary        = "Retrieve recent reply generation history",
)
async def get_history(
    limit: int = Query(default=10, ge=1, le=50, description="Number of history items (1–50)"),
) -> HistoryResponse:
    items = [HistoryItem(**{k: v for k, v in h.items() if k != "reply"})
             for h in _history[:limit]]
    return HistoryResponse(success=True, items=items, total=len(_history))


# ══════════════════════════════════════════════════════════════════════════════
#  DELETE /history  — wipe history
# ══════════════════════════════════════════════════════════════════════════════
@router.delete(
    "/history",
    status_code = status.HTTP_200_OK,
    summary     = "Clear all generation history",
)
async def clear_history():
    _history.clear()
    return {"success": True, "message": "History cleared successfully."}


# ══════════════════════════════════════════════════════════════════════════════
#  GET /options  — supported types, tones, lengths
# ══════════════════════════════════════════════════════════════════════════════
@router.get(
    "/options",
    response_model = OptionsResponse,
    status_code    = status.HTTP_200_OK,
    summary        = "Get all supported email types, tones, and lengths",
)
async def get_options() -> OptionsResponse:
    from config import settings
    return OptionsResponse(
        email_types = [e.value for e in EmailType],
        tones       = [t.value for t in ReplyTone],
        lengths     = [l.value for l in ReplyLength],
        model       = settings.MODEL_ID,
    )
