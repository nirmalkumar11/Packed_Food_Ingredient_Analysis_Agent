import os

from google.adk.models.google_llm import Gemini
from google.genai import types


def get_model():
    """Return the Gemini model shared by all agents.

    The API key is read from GOOGLE_API_KEY (a free key from Google AI Studio).
    Change the model without touching code by setting GEMINI_MODEL in .env.
    """
    return Gemini(
        model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        retry_options=types.HttpRetryOptions(
            attempts=4,
            initial_delay=2,
            max_delay=30,
            exp_base=2,
        ),
    )