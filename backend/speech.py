"""Speech-to-Text and Text-to-Speech utilities."""

import io
import speech_recognition as sr
from gtts import gTTS
import base64


def transcribe_audio(audio_bytes: bytes) -> dict:
    """
    Convert audio bytes (WAV) to text using Google Speech Recognition.
    
    Args:
        audio_bytes: Raw WAV audio bytes
    
    Returns:
        dict with 'text', 'success', and optional 'error'
    """
    recognizer = sr.Recognizer()
    
    try:
        # Load audio from bytes
        audio_file = io.BytesIO(audio_bytes)
        with sr.AudioFile(audio_file) as source:
            audio_data = recognizer.record(source)
        
        # Use Google Speech Recognition (free, no API key needed)
        text = recognizer.recognize_google(audio_data)
        return {"text": text, "success": True, "error": None}
    
    except sr.UnknownValueError:
        return {"text": "", "success": False, "error": "Could not understand the audio. Please try again."}
    except sr.RequestError as e:
        return {"text": "", "success": False, "error": f"Speech recognition service error: {str(e)}"}
    except Exception as e:
        return {"text": "", "success": False, "error": f"Audio processing error: {str(e)}"}


def text_to_speech(text: str) -> str:
    """
    Convert text to speech using gTTS and return base64-encoded MP3.
    
    Args:
        text: Text to convert to speech
    
    Returns:
        Base64-encoded MP3 audio string
    """
    try:
        tts = gTTS(text=text, lang="en", slow=False)
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        audio_base64 = base64.b64encode(audio_buffer.read()).decode("utf-8")
        return audio_base64
    except Exception as e:
        print(f"TTS Error: {e}")
        return ""
