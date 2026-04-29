# 📞 FastNet AI Support Assistant

FastNet AI Support is a real-time, multi-modal (voice & text) customer service agent designed for telecom providers. It leverages the speed of **Groq** and the intelligence of **Llama 3.1** to provide instant, empathetic, and professional support to customers.

## 🚀 Key Features

- **Multi-Modal Interaction**: Switch seamlessly between typing and talking.
- **Real-Time Voice Support**: Integrated speech-to-text (STT) and text-to-speech (TTS) for natural conversations.
- **Sentiment Analysis**: Automatically detects customer mood (Positive, Frustrated, Grateful, etc.) to tailor the support experience.
- **Smart Support Persona**: "Ava" is trained to handle account queries, troubleshooting, billing disputes, and human escalations.
- **Live Dashboard**: A premium Streamlit-based interface with real-time transcript tracking and status indicators.
- **Database Integration**: Automatically logs every session for quality assurance and history tracking.

## 🏗️ System Architecture

```mermaid
graph TD
    User((Customer)) -->|Voice/Text| Frontend[Streamlit Dashboard]
    Frontend -->|POST /chat| Backend[FastAPI Server]
    
    subgraph "AI Processing Layer"
        Backend -->|Analysis Request| Groq[Groq LPU Inference]
        Groq -->|Llama 3.1 8B| Reply[AI Response]
        Groq -->|Sentiment Analysis| Mood[Detected Sentiment]
    end
    
    subgraph "Multi-Modal Layer"
        Backend -->|STT| GoogleSTT[SpeechRecognition]
        Backend -->|TTS| gTTS[Google TTS]
    end
    
    subgraph "Data Layer"
        Backend -->|Save/Retrieve| DB[(SQLite Database)]
    end
    
    Reply --> Backend
    Mood --> Backend
    Backend -->|Response + Audio| Frontend
    Frontend -->|Audio Playback| User
```

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Python)
- **Backend**: FastAPI (Python)
- **LLM Engine**: Groq Cloud (Llama 3.1 8B Instant)
- **Speech-to-Text**: SpeechRecognition
- **Text-to-Speech**: gTTS (Google Text-to-Speech)
- **Database**: SQLite3
- **Styling**: Custom CSS / Glassmorphism

## 📦 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd "rtcall new"
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**:
   Use the provided shell script to start both the backend and frontend:
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

## 📂 Project Structure

- `frontend/app.py`: Streamlit dashboard and UI logic.
- `backend/main.py`: FastAPI routes and server configuration.
- `backend/ai_engine.py`: Groq LLM integration and sentiment analysis.
- `backend/speech.py`: Audio processing (STT/TTS) utilities.
- `backend/database.py`: Session and message persistence.
- `backend/system_prompt.py`: Ava's personality and support guidelines.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
