# 🚆 RailwayAI (`railwaychatbot`)

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-46E3B7?logo=render&logoColor=white)](https://railwaychatbot-1-6a52.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Powered%20by-Groq-F55036)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An interactive Streamlit chatbot powered by the [Groq](https://groq.com/) API for answering railway-related questions through natural-language conversation.

**Live App:** [railwaychatbot-1-6a52.onrender.com](https://railwaychatbot-1-6a52.onrender.com)

---

## Features

- **Conversational Web UI** — Clean Streamlit chat interface built with `st.chat_input` and `st.chat_message`.
- **Fast LLM Inference** — Uses the official `groq` Python SDK with `qwen/qwen3.8-27b` for low-latency responses (up to 1,024 output tokens).
- **Environment-Based Secrets** — Reads `GROQ_API_KEY` from the runtime environment so credentials stay out of source code.
- **Cloud Hosted** — Deployed on Render for instant browser access without local setup.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.10+ |
| Frontend / App Framework | [Streamlit](https://streamlit.io/) |
| LLM Inference | [Groq API](https://groq.com/) (`qwen/qwen3.8-27b`) |
| Hosting | [Render](https://render.com/) |

---

## Project Structure

```text
railwaychatbot/
├── app.py              # Main Streamlit chat application & Groq API integration
├── requirements.txt    # Python dependency file
├── .gitignore          # Git ignore rules
├── LICENSE             # MIT License
└── README.md           # Project documentation
```

---

## Quickstart (Local)

### 1. Clone the repository

```bash
git clone https://github.com/Ashish11828/railwaychatbot.git
cd railwaychatbot
```

### 2. Create a virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install streamlit groq
```

### 3. Set your Groq API key

Create an API key in the [Groq Console](https://console.groq.com/keys) and export it as an environment variable:

**Linux / macOS:**

```bash
export GROQ_API_KEY="your_groq_api_key"
```

**Windows (PowerShell):**

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

> [!WARNING]
> Never hardcode API keys in source files or commit them to version control.

### 4. Run the application

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Configuration

| Setting | Location | Value / Description |
| --- | --- | --- |
| `GROQ_API_KEY` | Environment variable | Required. Your Groq API key (`os.environ["GROQ_API_KEY"]`). |
| `model` | `app.py` | Default: `qwen/qwen3.8-27b`. Can be updated to any supported Groq chat model. |
| `max_tokens` | `app.py` | Default: `1024`. Maximum tokens generated per reply. |

---

## Deployment (Render)

To deploy your own instance on [Render](https://dashboard.render.com) as a **Web Service**:

- **Runtime:** `Python 3`
- **Branch:** `main`
- **Build Command:**
  ```bash
  pip install streamlit groq
  ```
- **Start Command:**
  ```bash
  streamlit run app.py --server.port $PORT --server.address 0.0.0.0
  ```
- **Environment Variable:** Set `GROQ_API_KEY` to your Groq API key in the Render dashboard.

---

## Roadmap

- [ ] Multi-turn conversation history using `st.session_state`
- [ ] Streaming token responses in the chat UI
- [ ] Sidebar controls for model selection, temperature, and system prompt
- [ ] Graceful error handling for missing API keys and rate limits
- [ ] Populate `requirements.txt` and add a `render.yaml` Blueprint
- [ ] Retrieval-Augmented Generation (RAG) and live railway schedule/PNR data integration

---

## Disclaimer

This is an independent educational project and is not affiliated with or endorsed by Indian Railways or IRCTC. AI-generated responses may be inaccurate or outdated—always verify schedules, fares, and ticket availability on official railway platforms.

---

## License

Licensed under the [MIT License](LICENSE).
