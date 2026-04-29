"""FastNet Telecom — Call Center AI Assistant (Streamlit Frontend)."""

import streamlit as st
import requests
import uuid
import base64
from audio_recorder_streamlit import audio_recorder

# ─── Configuration ───────────────────────────────────────────────────────────
API_URL = "http://localhost:8000"
st.set_page_config(
    page_title="FastNet AI Support",
    page_icon="📞",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Global ── */
* { font-family: 'Inter', sans-serif; }

.stApp {
    background: linear-gradient(135deg, #0f0c29 0%, #1a1a3e 40%, #24243e 100%);
}

/* ── Header ── */
.hero-header {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.15), rgba(168, 85, 247, 0.15));
    border: 1px solid rgba(99, 102, 241, 0.25);
    border-radius: 20px;
    padding: 1.5rem 2rem;
    margin-bottom: 1.5rem;
    backdrop-filter: blur(20px);
    text-align: center;
}
.hero-header h1 {
    background: linear-gradient(135deg, #818cf8, #c084fc, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 2rem;
    font-weight: 700;
    margin: 0;
}
.hero-header p {
    color: #a5b4fc;
    font-size: 0.95rem;
    margin: 0.3rem 0 0 0;
}

/* ── Chat Container ── */
.chat-container {
    max-height: 520px;
    overflow-y: auto;
    padding: 1rem;
    border-radius: 16px;
    background: rgba(15, 12, 41, 0.5);
    border: 1px solid rgba(99, 102, 241, 0.15);
    backdrop-filter: blur(10px);
    margin-bottom: 1rem;
}

/* ── Chat Bubbles ── */
.user-msg {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: #ffffff;
    padding: 0.85rem 1.2rem;
    border-radius: 18px 18px 4px 18px;
    margin: 0.5rem 0;
    max-width: 75%;
    float: right;
    clear: both;
    font-size: 0.9rem;
    line-height: 1.5;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
    animation: slideInRight 0.3s ease-out;
}
.bot-msg {
    background: rgba(30, 30, 60, 0.8);
    color: #e2e8f0;
    padding: 0.85rem 1.2rem;
    border-radius: 18px 18px 18px 4px;
    margin: 0.5rem 0;
    max-width: 75%;
    float: left;
    clear: both;
    font-size: 0.9rem;
    line-height: 1.5;
    border: 1px solid rgba(99, 102, 241, 0.2);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    animation: slideInLeft 0.3s ease-out;
}
.bot-label {
    font-size: 0.7rem;
    color: #a78bfa;
    font-weight: 600;
    margin-bottom: 0.3rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.clearfix { clear: both; }

@keyframes slideInRight {
    from { opacity: 0; transform: translateX(20px); }
    to { opacity: 1; transform: translateX(0); }
}
@keyframes slideInLeft {
    from { opacity: 0; transform: translateX(-20px); }
    to { opacity: 1; transform: translateX(0); }
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #13112b 0%, #1a1a3e 100%);
    border-right: 1px solid rgba(99, 102, 241, 0.2);
}
section[data-testid="stSidebar"] .stMarkdown h2 {
    color: #c084fc;
}

/* ── Stat Cards ── */
.stat-card {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(168, 85, 247, 0.1));
    border: 1px solid rgba(99, 102, 241, 0.2);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    margin: 0.5rem 0;
}
.stat-card .stat-value {
    font-size: 1.5rem;
    font-weight: 700;
    color: #818cf8;
}
.stat-card .stat-label {
    font-size: 0.75rem;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* ── Quick Actions ── */
.quick-btn {
    display: inline-block;
    background: rgba(99, 102, 241, 0.1);
    border: 1px solid rgba(99, 102, 241, 0.3);
    color: #a5b4fc;
    padding: 0.4rem 0.8rem;
    border-radius: 20px;
    font-size: 0.78rem;
    margin: 0.2rem;
    cursor: pointer;
    transition: all 0.2s;
}

/* ── Status Indicator ── */
.status-online {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.3);
    color: #4ade80;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 500;
}
.status-dot {
    width: 8px;
    height: 8px;
    background: #4ade80;
    border-radius: 50%;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}

/* ── Sentiment Badges ── */
.sentiment-badge {
    font-size: 0.65rem;
    padding: 0.2rem 0.5rem;
    border-radius: 10px;
    margin-bottom: 0.3rem;
    display: inline-block;
    text-transform: uppercase;
    font-weight: 600;
}
.sentiment-positive { background: rgba(34, 197, 94, 0.2); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.3); }
.sentiment-neutral { background: rgba(148, 163, 184, 0.2); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.3); }
.sentiment-negative { background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3); }
.sentiment-frustrated { background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.3); }
.sentiment-grateful { background: rgba(168, 85, 247, 0.2); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3); }
.stTextInput > div > div > input {
    background: rgba(30, 30, 60, 0.6) !important;
    border: 1px solid rgba(99, 102, 241, 0.3) !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
    font-size: 0.9rem !important;
    padding: 0.75rem 1rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: #818cf8 !important;
    box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.2) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.3s !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4) !important;
}

/* ── Voice Recorder ── */
.voice-section {
    background: linear-gradient(135deg, rgba(244, 114, 182, 0.08), rgba(168, 85, 247, 0.08));
    border: 1px solid rgba(244, 114, 182, 0.2);
    border-radius: 16px;
    padding: 1rem;
    text-align: center;
    margin-top: 0.5rem;
}
.voice-section p {
    color: #f9a8d4;
    font-size: 0.8rem;
    margin: 0.5rem 0 0 0;
}

/* Hide Streamlit defaults */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ─── Session State Initialization ────────────────────────────────────────────
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())[:8]
if "messages" not in st.session_state:
    st.session_state.messages = []
if "voice_output" not in st.session_state:
    st.session_state.voice_output = True
if "last_audio_hash" not in st.session_state:
    st.session_state.last_audio_hash = None


# ─── Helper Functions ────────────────────────────────────────────────────────
def send_message(text: str):
    """Send a text message to the backend and get AI response."""
    if not text.strip():
        return

    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": text})

    # Build history for API
    history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages[:-1]]

    try:
        response = requests.post(
            f"{API_URL}/chat",
            json={
                "message": text,
                "session_id": st.session_state.session_id,
                "history": history,
                "voice_output": st.session_state.voice_output,
            },
            timeout=30,
        )
        data = response.json()
        reply = data.get("reply", "Sorry, I couldn't process that.")
        audio_b64 = data.get("audio_base64")
        sentiment = data.get("sentiment", "Neutral")

        # Update the latest user message with sentiment
        if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
            st.session_state.messages[-1]["sentiment"] = sentiment

        # Add assistant message
        st.session_state.messages.append({
            "role": "assistant",
            "content": reply,
            "audio": audio_b64,
        })
    except requests.exceptions.ConnectionError:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "⚠️ Cannot connect to the backend server. Please make sure the FastAPI server is running on port 8000.",
            "audio": None,
        })
    except Exception as e:
        st.session_state.messages.append({
            "role": "assistant",
            "content": f"⚠️ Error: {str(e)}",
            "audio": None,
        })


def transcribe_audio_file(audio_bytes):
    """Send audio to backend for transcription."""
    try:
        files = {"audio": ("recording.wav", audio_bytes, "audio/wav")}
        response = requests.post(f"{API_URL}/transcribe", files=files, timeout=15)
        data = response.json()
        if data.get("success"):
            return data.get("text", "")
        else:
            st.warning(f"🎤 {data.get('error', 'Transcription failed')}")
            return ""
    except Exception as e:
        st.error(f"Transcription error: {e}")
        return ""


def new_conversation():
    """Start a new conversation."""
    st.session_state.session_id = str(uuid.uuid4())[:8]
    st.session_state.messages = []


# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📞 FastNet AI Support")
    st.markdown(f'<div class="status-online"><div class="status-dot"></div> Ava is Online</div>', unsafe_allow_html=True)
    st.markdown("---")

    # Session Info
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-value">{st.session_state.session_id}</div>
        <div class="stat-label">Session ID</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-value">{len(st.session_state.messages) // 2}</div>
        <div class="stat-label">Exchanges</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Voice Output Toggle
    st.session_state.voice_output = st.toggle("🔊 Voice Responses", value=st.session_state.voice_output)

    st.markdown("---")

    # New Conversation
    if st.button("🔄 New Conversation", use_container_width=True):
        new_conversation()
        st.rerun()

    st.markdown("---")

    # Quick Actions
    st.markdown("### ⚡ Quick Actions")
    quick_actions = [
        "Check my account balance",
        "My internet is slow",
        "Track my order",
        "Request a refund",
        "Reset my password",
        "Talk to a human agent",
    ]
    for action in quick_actions:
        if st.button(action, key=f"qa_{action}", use_container_width=True):
            send_message(action)
            st.rerun()

    st.markdown("---")
    st.markdown(
        '<p style="color: #64748b; font-size: 0.7rem; text-align: center;">'
        'Powered by Groq + Llama 3<br>© 2024 FastNet Telecom</p>',
        unsafe_allow_html=True,
    )


# ─── Main Content ────────────────────────────────────────────────────────────

# Hero Header
st.markdown("""
<div class="hero-header">
    <h1>📞 FastNet AI Support Center</h1>
    <p>Hi! I'm <strong>Ava</strong>, your AI assistant. How can I help you today?</p>
</div>
""", unsafe_allow_html=True)

# Chat Display
chat_html = '<div class="chat-container">'

if not st.session_state.messages:
    chat_html += '<div style="text-align: center; padding: 3rem 1rem;"><div style="font-size: 3rem; margin-bottom: 1rem;">💬</div><p style="color: #94a3b8; font-size: 0.95rem;">Start a conversation by typing below or using voice input</p><p style="color: #64748b; font-size: 0.8rem;">Try: "My internet is not working" or "I want to check my bill"</p></div>'
else:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            sentiment = msg.get("sentiment", "Neutral")
            s_class = f"sentiment-{sentiment.lower()}"
            chat_html += f'<div class="user-msg"><div class="sentiment-badge {s_class}">{sentiment}</div><br/>{msg["content"]}</div><div class="clearfix"></div>'
        else:
            chat_html += f'<div class="bot-msg"><div class="bot-label">✨ Ava — AI Agent</div>{msg["content"]}</div><div class="clearfix"></div>'

chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)

# Auto-play latest audio
if st.session_state.messages:
    last_msg = st.session_state.messages[-1]
    if last_msg["role"] == "assistant" and last_msg.get("audio"):
        audio_bytes = base64.b64decode(last_msg["audio"])
        st.audio(audio_bytes, format="audio/mp3", autoplay=True)

# ─── Input Area ──────────────────────────────────────────────────────────────
col_text, col_voice = st.columns([4, 1])

def handle_text_input():
    if st.session_state.text_input:
        send_message(st.session_state.text_input)
        st.session_state.text_input = ""

with col_text:
    st.text_input(
        "Type your message",
        placeholder="Ask Ava anything about your account, billing, internet issues...",
        key="text_input",
        label_visibility="collapsed",
        on_change=handle_text_input,
    )

with col_voice:
    st.markdown('<div class="voice-section">', unsafe_allow_html=True)
    audio_bytes = audio_recorder(
        text="",
        recording_color="#f472b6",
        neutral_color="#818cf8",
        icon_size="2x",
        pause_threshold=2.0,
        sample_rate=16000,
    )
    st.markdown("<p>🎤 Voice</p></div>", unsafe_allow_html=True)

    if audio_bytes:
        import hashlib
        audio_hash = hashlib.md5(audio_bytes).hexdigest()
        if audio_hash != st.session_state.last_audio_hash:
            st.session_state.last_audio_hash = audio_hash
            with st.spinner("🎤 Transcribing..."):
                transcribed = transcribe_audio_file(audio_bytes)
                if transcribed:
                    send_message(transcribed)
                    st.rerun()
