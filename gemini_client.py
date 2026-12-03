import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import time

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")
client = genai.Client(api_key=api_key)


def ask_gemini(prompt, system_instruction=None):
    config = None

    if system_instruction:
        config = types.GenerateContentConfig(
            system_instruction=system_instruction
        )

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=config
            )

            return response.text

        except Exception as error:
            error_message = str(error)

            if ("503" in error_message or "429" in error_message) and attempt < 2:
                time.sleep(2 ** attempt)
            else:
                raise
