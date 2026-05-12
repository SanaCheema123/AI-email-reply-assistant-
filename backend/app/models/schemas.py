from __future__ import annotations
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from enum import Enum


class EmailType(str, Enum):
    client    = "client"
    hr        = "hr"
    sales     = "sales"
    complaint = "complaint"
    followup  = "followup"
    intro     = "intro"
    meeting   = "meeting"
    apology   = "apology"


class ReplyTone(str, Enum):
    professional = "Professional"
    formal       = "Formal"
    friendly     = "Friendly"
    concise      = "Concise"
    empathetic   = "Empathetic"
    assertive    = "Assertive"


class ReplyLength(str, Enum):
    brief    = "brief"
    standard = "standard"
    detailed = "detailed"


class GenerateRequest(BaseModel):
    email_type     : EmailType   = Field(EmailType.client,       description="Category of email")
    tone           : ReplyTone   = Field(ReplyTone.professional, description="Desired reply tone")
    length         : ReplyLength = Field(ReplyLength.standard,   description="Desired reply length")
    original_email : str         = Field(..., min_length=10, max_length=8000)
    context        : Optional[str] = Field(None, max_length=1000)

    @field_validator("original_email")
    @classmethod
    def strip_email(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("original_email must not be empty.")
        return v

    model_config = {"protected_namespaces": ()}


class BatchRequest(BaseModel):
    requests: List[GenerateRequest] = Field(..., min_length=1, max_length=10)
    model_config = {"protected_namespaces": ()}


class GenerateResponse(BaseModel):
    success    : bool
    reply      : str
    email_type : str
    tone       : str
    length     : str
    word_count : int
    char_count : int
    model_used : str
    model_config = {"protected_namespaces": ()}


class BatchResponse(BaseModel):
    success : bool
    replies : List[GenerateResponse]
    total   : int
    failed  : int
    model_config = {"protected_namespaces": ()}


class HistoryItem(BaseModel):
    id         : str
    email_type : str
    tone       : str
    length     : str
    preview    : str
    word_count : int
    timestamp  : str
    model_config = {"protected_namespaces": ()}


class HistoryResponse(BaseModel):
    success : bool
    items   : List[HistoryItem]
    total   : int
    model_config = {"protected_namespaces": ()}


class OptionsResponse(BaseModel):
    email_types : List[str]
    tones       : List[str]
    lengths     : List[str]
    model       : str
    model_config = {"protected_namespaces": ()}
