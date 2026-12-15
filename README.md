# Generative AI Assistant Using Groq and Qwen

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Groq](https://img.shields.io/badge/Groq-API-orange)
![LLM](https://img.shields.io/badge/Generative_AI-LLM-green)

## Project Overview

A Python-based Generative AI application that integrates the Groq API with a Qwen Large Language Model (LLM) to generate natural language responses through cloud-based inference.

The project demonstrates the practical implementation of LLM integration, prompt engineering, API communication and AI-powered application development.

## Key Features

- Large Language Model integration using the Groq SDK.
- Natural language text generation.
- Cloud-based LLM inference.
- Configurable prompts and response token limits.
- Python-based modular architecture.
- Environment variable-based API authentication in the recommended setup.
- Planned interactive chatbot interface using Streamlit.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM inference |
| Qwen | Natural language generation |
| Streamlit | Planned web interface |
| Streamlit Chat | Planned conversational UI |
| Python-dotenv | Environment variable management |

## System Architecture

```text
User Prompt
     |
     v
Python Application
     |
     v
Groq API
     |
     v
Qwen Large Language Model
     |
     v
Response Generation
     |
     v
User Output
```

## Installation and Setup

### 1. Install Dependencies

```bash
pip install groq streamlit streamlit-chat python-dotenv
```

### 2. Configure Environment Variables

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_api_key_here
```

Obtain an API key from:

https://console.groq.com/keys

### 3. Application Implementation

```python
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def main():
    client = Groq(
        api_key
