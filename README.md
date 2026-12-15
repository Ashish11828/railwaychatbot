🚆 RailwayAI — Intelligent Railway Chatbot

"Python" (https://img.shields.io/badge/Python-3.10%2B-blue)
"Groq" (https://img.shields.io/badge/Groq-API-orange)
"Streamlit" (https://img.shields.io/badge/Streamlit-Frontend-red)
"Render" (https://img.shields.io/badge/Render-Cloud-purple)
"GenAI" (https://img.shields.io/badge/Generative_AI-LLM-green)

Project Overview

RailwayAI is a cloud-deployed conversational AI application designed to answer railway-related queries using Large Language Models (LLMs) and Groq-powered inference.

The application combines Python, Streamlit and generative AI to provide an interactive, natural-language conversational experience.

Project Links

- GitHub Repository: https://github.com/Ashish11828/railwaychatbot
- Cloud Deployment: https://share.google/io3yQGAk2azXPU9zg

Key Features

- AI-powered railway information assistant.
- Natural-language query processing.
- Groq API integration for LLM inference.
- Interactive Streamlit chat interface.
- Environment-based API authentication.
- Cloud deployment using Render.
- Configurable LLM inference parameters.

Technology Stack

Technology| Purpose
Python| Application development
Groq API| Cloud-based LLM inference
Streamlit| Interactive user interface
Large Language Models| Natural-language generation
Render| Cloud hosting
Git and GitHub| Version control

System Architecture

User Query
    |
    v
Streamlit Chat Interface
    |
    v
Python Application
    |
    v
Groq API
    |
    v
Large Language Model
    |
    v
AI-Generated Response
    |
    v
User Interface

Installation and Setup

1. Clone the repository

git clone https://github.com/Ashish11828/railwaychatbot.git
cd railwaychatbot

2. Install dependencies

pip install streamlit groq

3. Configure environment variables

Set "GROQ_API_KEY" as an environment variable using your own Groq API key.

Generate an API key at:

https://console.groq.com/keys

Never commit API keys to version control.

4. Run the application

streamlit run app.py

Cloud Deployment

The application is hosted using Render.

Build command:

pip install -r requirements.txt

Start command:

streamlit run app.py --server.port $PORT --server.address 0.0.0.0

Configure "GROQ_API_KEY" securely through the Render environment settings.

Engineering Concepts Demonstrated

- Generative AI application development
- LLM API integration
- Prompt engineering
- Cloud-based inference
- Secure environment configuration
- Interactive application development
- Cloud deployment and hosting
- Git-based version control

Future Enhancements

- Retrieval-Augmented Generation (RAG) using railway documents.
- Real-time railway information through authorized APIs.
- Multilingual conversational support.
- Persistent conversation history.
- FastAPI backend integration.
- Docker containerization.
- Automated testing and CI/CD.
- Advanced API error handling.

Deployment link :https://railwaychatbot-1-6a52.onrender.com

Disclaimer

RailwayAI is an independent educational project and is not affiliated with Indian Railways or IRCTC. AI-generated responses may be inaccurate and should not be treated as verified real-time railway information.

Author

Ashish Kumar

