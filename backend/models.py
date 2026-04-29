"""Pydantic models for request/response schemas."""

from pydantic import BaseModel
from typing import Optional


class Message(BaseModel):
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    message: str
    session_id: str
    history: list[Message] = []
    voice_output: bool = True


class ChatResponse(BaseModel):
    reply: str
    audio_base64: Optional[str] = None
    session_id: str
    sentiment: Optional[str] = None


class TranscribeResponse(BaseModel):
    text: str
    success: bool
    error: Optional[str] = None
