"""FastAPI backend for Call Center AI Agent."""

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from .models import ChatRequest, ChatResponse, TranscribeResponse
from .ai_engine import get_ai_response
from .speech import transcribe_audio, text_to_speech
from .database import init_db, save_message, get_history, get_session_count

# Initialize database
init_db()

# Create FastAPI app
app = FastAPI(
    title="FastNet Call Center AI",
    description="Real-time Call Center AI Assistant API",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "FastNet Call Center AI"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a chat message and return AI response with optional audio.
    """
    # Build message history for the AI
    messages = [{"role": msg.role, "content": msg.content} for msg in request.history]
    messages.append({"role": "user", "content": request.message})

    # Get AI response and sentiment
    ai_reply, sentiment = get_ai_response(messages)

    # Generate audio if voice output is requested
    audio_base64 = None
    if request.voice_output:
        audio_base64 = text_to_speech(ai_reply)

    # Save to database (could also save sentiment here if database supported it)
    save_message(request.session_id, "user", request.message)
    save_message(request.session_id, "assistant", ai_reply)

    return ChatResponse(
        reply=ai_reply,
        audio_base64=audio_base64,
        session_id=request.session_id,
        sentiment=sentiment,
    )


@app.post("/transcribe", response_model=TranscribeResponse)
async def transcribe(audio: UploadFile = File(...)):
    """
    Transcribe uploaded audio file to text.
    """
    audio_bytes = await audio.read()
    result = transcribe_audio(audio_bytes)
    return TranscribeResponse(**result)


@app.get("/history/{session_id}")
async def conversation_history(session_id: str):
    """Get conversation history for a session."""
    history = get_history(session_id)
    return {"session_id": session_id, "messages": history}


@app.get("/stats")
async def stats():
    """Get system stats."""
    return {"total_sessions": get_session_count()}
