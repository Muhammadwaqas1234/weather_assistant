<div align="center">

# Weather AI Assistant

**A tool-using LLM agent that answers weather questions with live data — running entirely on your machine.**

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama_·_Llama_3.2-000000?style=flat-square&logo=ollama&logoColor=white)
![OpenWeatherMap](https://img.shields.io/badge/OpenWeatherMap-EB6E4B?style=flat-square&logo=openweathermap&logoColor=white)

<br>

<img src="docs/ui.png" alt="Weather AI Assistant interface" width="90%" />

</div>

---

## Overview

Ask about the weather in natural language — *"is it raining in London right now?"* — and a **LangChain agent** powered by a **local Llama 3.2** (via Ollama) decides when to call the OpenWeatherMap tool, fetches live conditions, and answers conversationally. No cloud LLM, no API costs for the language model.

The agent is deliberately scoped: it only answers weather questions, asks for the city when one is missing, corrects misspelled city names, and politely declines everything else.

---

## Features

- **Tool-using agent** — the LLM decides when to call the weather tool and with which city
- **Live data** — current temperature, feels-like, conditions, humidity, and wind (metric)
- **Fully local LLM** — Llama 3.2 through Ollama; your queries never leave your machine
- **Graceful degradation** — the server runs even when Ollama is down; the UI shows agent status live and errors return as structured 503s
- **Polished chat UI** — sky-glass design, clickable example prompts, typing indicator, status pill, Enter-to-send

---

## Getting Started

**Prerequisites:**
- Python 3.10+
- [Ollama](https://ollama.com) with the model pulled: `ollama pull llama3.2`
- A free [OpenWeatherMap API key](https://openweathermap.org/api)

```bash
git clone https://github.com/Muhammadwaqas1234/weather_assistant.git
cd weather_assistant

python -m venv venv
venv\Scripts\activate            # Windows  (source venv/bin/activate on macOS/Linux)
pip install -r requirements.txt

copy .env.example .env           # then put your OPENWEATHER_API_KEY in .env

uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** and ask away. Agent status shows in the sidebar; `/health` reports readiness programmatically.

---

## How It Works

```
"what's the weather in tokyo?"
        │
FastAPI /ask ──► LangChain agent (Llama 3.2 via Ollama)
        │                │
        │        decides a tool call is needed
        │                ▼
        │        weather_tool("Tokyo") ──► OpenWeatherMap (metric)
        │                ▼
        │        "Weather in Tokyo: 18°C (feels like 17°C), clear sky,
        │         humidity 56%, wind 3.4 m/s."
        ▼
Conversational answer rendered in the chat UI
```

---

## Project Structure

```
├── main.py              # FastAPI app + LangChain agent + weather tool
├── requirements.txt
├── .env.example         # OPENWEATHER_API_KEY, OLLAMA_MODEL
├── templates/
│   └── index.html       # Chat interface
└── static/
    ├── style.css        # Sky-glass theme
    └── script.js        # Chat logic, health polling, error handling
```

---

## Roadmap

- Multi-day forecast tool
- Location autocomplete
- Conversation memory across turns
- Docker compose (app + Ollama)

---

## Author

**Muhammad Waqas** — [github.com/Muhammadwaqas1234](https://github.com/Muhammadwaqas1234)

<div align="center">

<br>

*Local LLM · real tools · honest engineering.*

</div>
