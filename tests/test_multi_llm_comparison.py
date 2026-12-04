import os
import pytest
from dotenv import load_dotenv
from groq import Groq
from google import genai

load_dotenv()

groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def get_gemini_response(prompt):
    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text


def get_groq_response(prompt):
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


@pytest.mark.parametrize(
    "prompt",
    [
        "Explain API Testing in two sentences.",
        "Explain API Testing in exactly two sentences.",
        "Explain API Testing and mention its main purpose."
    ]
)
def test_multi_llm_responses(prompt):
    gemini_answer = get_gemini_response(prompt)
    groq_answer = get_groq_response(prompt)

    assert gemini_answer
    assert groq_answer

def test_response_evaluation():
    prompt = (
        "Explain API Testing in two sentences. "
        "Include the words API, request, response, and functionality."
    )

    gemini_answer = get_gemini_response(prompt).lower()
    groq_answer = get_groq_response(prompt).lower()

    required_keywords = [
        "api",
        "request",
        "response",
        "functionality"
    ]

    for keyword in required_keywords:
        assert keyword in gemini_answer, f"Gemini missing: {keyword}"
        assert keyword in groq_answer, f"Groq missing: {keyword}"
