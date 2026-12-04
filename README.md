# AI Chatbot Testing Project

## Overview

A practical AI testing project using Python, Pytest, and multiple AI models.

The project focuses on testing AI chatbot responses, validating prompt handling, evaluating response content, and handling API errors.

## Technologies

- Python
- Pytest
- Google Gemini API
- Groq API
- GPT-OSS-20B
- Groq Python SDK
- Allure Reports
- python-dotenv

## Test Coverage

### Gemini AI Testing

- Tested Gemini API connection.
- Validated prompt following.
- Tested response relevance and consistency.
- Checked for hallucinations.
- Tested prompt injection handling.

### API Error Handling

- Tested API error handling.
- Implemented retry handling for HTTP 503 and 429 errors using mocking.

### Multi-LLM Testing

- Tested Google Gemini and GPT-OSS-20B through Groq API.
- Sent the same prompts to both AI models.
- Validated that both models returned responses.
- Evaluated responses using required keyword checks with Pytest.

## Test Reporting

Test results are generated using Allure Reports.

~~~bash
python -m pytest -v --alluredir=allure-results
allure serve allure-results
~~~

### Gemini Connection Test Screenshot

![Gemini Connection Test](screenshots/allure-report.png)

## Setup

### 1. Install dependencies

~~~bash
pip install -r requirements.txt
~~~

### 2. Configure environment variables

Create a `.env` file in the project root:

~~~env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
~~~

### 3. Run tests

~~~bash
python -m pytest -v
~~~

## Security

API keys are stored in environment variables using a `.env` file.

**Never commit your `.env` file or expose API keys in the repository.**

