# AI Chatbot Testing Project

## Overview
A practical AI Testing project using Python, Pytest, and Google Gemini API.

The project focuses on evaluating AI chatbot responses and handling API errors.

## Technologies
- Python
- Pytest
- Google Gemini API
- Allure Reports
- python-dotenv

## Test Coverage
- Gemini API Connection Testing
- Prompt Following Testing
- Hallucination Testing
- Response Relevance Testing
- Response Consistency Testing
- Prompt Injection Testing

## API Error Handling
- Retry mechanism for temporary HTTP 503 and 429 errors.
- Limited retry attempts with increasing wait times.
- Mock testing to verify retry behavior without relying on real API failures.

## Test Reporting
Allure Reports are used to display test results, execution time, and test details.
![Allure Test Report](screenshots/allure-report.png)

Generate test results:

```bash
python -m pytest -v --alluredir=allure-results
```

Open the report:

```bash
allure serve allure-results
```

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key
```

Run tests:

```bash
python -m pytest -v
```

## Security
The API key is stored in an environment variable and should never be committed to GitHub.

