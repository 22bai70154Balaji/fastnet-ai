"""Groq LLM integration for AI responses."""

import os
from groq import Groq
from dotenv import load_dotenv
from .system_prompt import SYSTEM_PROMPT

load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "llama-3.1-8b-instant"


def analyze_sentiment(text: str) -> str:
    """Analyze the sentiment of the user message."""
    prompt = f"Analyze the sentiment of the following customer message. Respond with ONLY one word: Positive, Neutral, Negative, Frustrated, or Grateful.\n\nMessage: {text}"
    try:
        completion = client.chat.completions.create(
            messages=[{"role": "system", "content": "You are a sentiment analyzer."}, {"role": "user", "content": prompt}],
            model=MODEL,
            temperature=0,
            max_tokens=10,
        )
        return completion.choices[0].message.content.strip().replace(".", "")
    except:
        return "Neutral"


def get_ai_response(messages: list[dict]) -> tuple[str, str]:
    """
    Send conversation history to Groq and get AI response and sentiment.
    
    Args:
        messages: List of {"role": "user"|"assistant", "content": "..."} dicts
    
    Returns:
        tuple: (AI response text, sentiment)
    """
    # Analyze sentiment of the latest user message
    user_message = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")
    sentiment = analyze_sentiment(user_message) if user_message else "Neutral"

    # Build full message list with system prompt
    full_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    full_messages.extend(messages)

    try:
        chat_completion = client.chat.completions.create(
            messages=full_messages,
            model=MODEL,
            temperature=0.7,
            max_tokens=1024,
            top_p=1,
            stream=False,
        )
        reply = chat_completion.choices[0].message.content
        return reply, sentiment
    except Exception as e:
        error_msg = f"I apologize, but I'm experiencing a technical issue right now. Please try again in a moment. (Error: {str(e)})"
        return error_msg, "Neutral"
