import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "AI Chatbot")

APP_MODE = os.getenv("APP_MODE", "mock")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")

TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))

MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "1000"))

MAX_HISTORY_MESSAGES = int(os.getenv("MAX_HISTORY_MESSAGES", "20"))

MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))

HISTORY_FILE = "history.json"

SYSTEM_PROMPT = """
You are a helpful and professional AI assistant.

Follow these instructions:

1. Provide accurate and clear answers.
2. Use simple and easy English.
3. Give examples whenever necessary.
4. Maintain conversation context.
5. Avoid unnecessary information.
6. If you do not know the answer, say so.
7. Provide code examples for programming questions when required.
"""