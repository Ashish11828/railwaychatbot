# 🚆 RailwayAI — Generative AI Railway Assistant

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://railwaychatbot-1-6a52.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

**Live Demo:** [Launch RailwayAI on Render](https://railwaychatbot-1-6a52.onrender.com)

---

## 📖 Overview

**RailwayAI** is a generative AI application designed to simplify access to railway-related information through natural-language conversations.

Built using **Python**, **Streamlit**, and the **Groq API**, the application integrates high-speed, cloud-based Large Language Model (LLM) inference with an interactive conversational interface. This project demonstrates practical implementation of generative AI, REST API integration, secure configuration management, and cloud application deployment.

---

## ✨ Key Features

- **Intelligent Conversational Interface:** Interact with the assistant using natural-language queries.
- **High-Speed LLM Integration:** Generate contextually relevant responses using Groq-powered inference.
- **Interactive Web Application:** Clean, responsive, Streamlit-based conversational user interface.
- **Secure Authentication:** Environment variable-based API key management to protect credentials.
- **Cloud Deployment:** Hosted on Render for seamless browser-based accessibility.
- **Configurable Inference:** Customizable model selection and response token parameters.

---

## 🛠️ Technology Stack

| Technology | Implementation |
| --- | --- |
| **Python** | Core application logic |
| **Groq API** | Cloud-based LLM inference |
| **Large Language Models** | Natural-language understanding and generation |
| **Streamlit** | Interactive conversational web interface |
| **Render** | Cloud hosting and continuous deployment |
| **Git & GitHub** | Version control and source code management |
| **Environment Variables** | Secure credential configuration |

---

## 🏗️ System Architecture

```text
┌──────────────────────────┐
│          User            │
└────────────┬─────────────┘
             │
       Natural Language
             │
             ▼
┌──────────────────────────┐
│   Streamlit Interface    │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│    Python Application    │
│    Request Processing    │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│        Groq API          │
│      LLM Inference       │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│   AI-Generated Response  │
└────────────┬─────────────┘
             │
             ▼
       User Interface
```

---

## ⚙️ Application Workflow

1. **User Input:** The user submits a railway-related question through the Streamlit interface.
2. **Request Construction:** The Python application processes the input and constructs an inference request.
3. **API Transmission:** The request is securely transmitted to the Groq API via the Groq SDK.
4. **LLM Generation:** The configured Large Language Model processes the prompt and generates a response.
5. **Display Output:** The application renders the generated response back to the user in the conversational UI.

---

## 📂 Repository Structure

```text
railwaychatbot/
├── app.py              # Main application logic and LLM integration
├── requirements.txt    # Python dependency configuration
├── LICENSE             # MIT License
└── README.md           # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later
- Groq API account ([Sign up on Groq Console](https://console.groq.com))
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Ashish11828/railwaychatbot.git
cd railwaychatbot
```

### 2. Install Dependencies

```bash
pip install streamlit groq
```

*(Alternatively, if dependencies are listed in `requirements.txt`: `pip install -r requirements.txt`)*

### 3. Configure the API Key

Generate an API key from the [Groq Console](https://console.groq.com/keys) and set it as an environment variable:

**Windows (PowerShell):**

```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

**Linux / macOS:**

```bash
export GROQ_API_KEY="your_api_key_here"
```

> [!WARNING]
> **Security Note:** Never hardcode or commit your API credentials to GitHub.

### 4. Launch the Application

```bash
streamlit run app.py
```

Once running, access the local application in your browser at:

```text
http://localhost:8501
```

---

## ☁️ Cloud Deployment

RailwayAI is deployed and hosted on **Render**.

### Deployment Configuration

| Parameter | Configuration |
| --- | --- |
| **Runtime** | Python |
| **Deployment Platform** | Render |
| **Source Branch** | `main` |
| **Application Framework** | Streamlit |
| **Authentication** | Environment Variables (`GROQ_API_KEY`) |

**Build Command:**

```bash
pip install streamlit groq
```

**Start Command:**

```bash
streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

**Live Application URL:** <https://railwaychatbot-1-6a52.onrender.com>

---

## 🔐 Security

- API credentials are retrieved dynamically from system environment variables.
- Authentication secrets are excluded from the application source code and version control.
- All LLM inference requests are handled securely through the official Groq SDK.
- Production credentials are managed via Render's encrypted environment settings.

---

## 💡 Engineering Competencies

This project demonstrates hands-on experience in:

- Generative AI application development
- Large Language Model (LLM) integration
- REST API consumption & SDK usage
- Python application development
- Prompt engineering
- Cloud-based inference optimization
- Interactive UI/UX development with Streamlit
- Environment & secrets configuration management
- Cloud application deployment (PaaS)
- Git-based source control

---

## 🗺️ Development Roadmap

- [x] Python application development
- [x] Groq API integration
- [x] Streamlit conversational interface
- [x] Environment-based authentication
- [x] Render cloud deployment
- [ ] Improved API error handling and rate-limit management
- [ ] Persistent conversation memory across sessions
- [ ] Retrieval-Augmented Generation (RAG) for official railway rulebooks/manuals
- [ ] Vector database integration
- [ ] Real-time railway data integration (live train status, PNR, schedules)
- [ ] Decoupled FastAPI backend
- [ ] Docker containerization
- [ ] Automated testing and CI/CD pipelines
- [ ] Multilingual conversational support

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## ⚠️ Disclaimer

> [!NOTE]
> RailwayAI is an independent educational and research project. It is not affiliated with, endorsed by, or connected to Indian Railways or IRCTC.
>
> AI-generated responses may occasionally contain inaccuracies or outdated information. Users should always consult official railway platforms for verified schedules, fares, ticket availability, and bookings.
