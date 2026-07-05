"""Weather AI Assistant — FastAPI + LangChain agent over a local Ollama LLM."""

import logging
import os
import threading

from pathlib import Path

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

app = FastAPI(
    title="Weather AI Assistant",
    description="A tool-using LLM agent that answers weather questions with live data.",
    version="2.0.0",
)
app.mount("/static", StaticFiles(directory="static"), name="static")

INDEX_HTML = Path(__file__).resolve().parent / "templates" / "index.html"

# ---------------------------------------------------------------------------
# Weather tool
# ---------------------------------------------------------------------------

def fetch_weather(location: str) -> str:
    """Fetch current conditions from OpenWeatherMap (metric units)."""
    if not OPENWEATHER_API_KEY:
        return (
            "Weather data is not configured on this server "
            "(missing OPENWEATHER_API_KEY)."
        )
    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": location, "appid": OPENWEATHER_API_KEY, "units": "metric"},
            timeout=8,
        ).json()
    except requests.RequestException as exc:
        logger.warning("Weather API error: %s", exc)
        return "The weather service is unreachable right now. Please try again."

    if r.get("cod") != 200:
        return f"I couldn't find a city called '{location}'."

    main = r["main"]
    return (
        f"Weather in {r['name']}: {main['temp']:.0f}°C "
        f"(feels like {main['feels_like']:.0f}°C), "
        f"{r['weather'][0]['description']}, "
        f"humidity {main['humidity']}%, "
        f"wind {r.get('wind', {}).get('speed', 0)} m/s."
    )


# ---------------------------------------------------------------------------
# LLM agent — lazy singleton so the server starts even when Ollama is down
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """
You are ONLY a weather assistant.

WEATHER DETECTION (VERY IMPORTANT):
A question MUST be treated as a weather question if it includes ANY of these words:
weather, temperature, temp, climate, hot, cold, rain, sunny, cloudy,
humidity, heat, forecast, storm, conditions.

IF any of these words appear in the user message, it IS a weather question.

WEATHER RULES:
- If no city name is included, ask: "Which city should I check the weather for?"
- If the city is misspelled, correct it and call weather_tool.
- Never guess location from IP.
- If a valid city is included, ALWAYS call weather_tool.

NON-WEATHER RULES:
- ONLY trigger this if the message has ZERO weather-related words.
- In that case reply: "I am only a weather assistant. Please ask me about weather."

Your responses must be short, friendly, and ONLY about weather.
"""

_lock = threading.Lock()
_agent = None
_agent_error = None


def _get_agent():
    global _agent, _agent_error
    if _agent is not None or _agent_error is not None:
        return _agent
    with _lock:
        if _agent is not None or _agent_error is not None:
            return _agent
        try:
            from langchain.agents import create_agent
            from langchain.tools import tool
            from langchain_ollama import ChatOllama

            @tool
            def weather_tool(location: str) -> str:
                """Get real-time weather for a city."""
                return fetch_weather(location)

            llm = ChatOllama(model=OLLAMA_MODEL, temperature=0.2)
            _agent = create_agent(model=llm, tools=[weather_tool], system_prompt=SYSTEM_PROMPT)
            logger.info("Agent ready (model=%s)", OLLAMA_MODEL)
        except Exception as exc:
            _agent_error = str(exc)
            logger.exception("Failed to initialize agent")
    return _agent


def ask_agent(user_message: str) -> str:
    agent = _get_agent()
    if agent is None:
        raise RuntimeError(
            f"The assistant is unavailable: {_agent_error}. "
            f"Is Ollama running with the '{OLLAMA_MODEL}' model pulled?"
        )
    result = agent.invoke({"messages": [{"role": "user", "content": user_message}]})
    if "messages" in result:
        return result["messages"][-1].content
    return str(result)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/health")
def health():
    return {
        "status": "ok",
        "agent_ready": _get_agent() is not None,
        "agent_error": _agent_error,
        "weather_api_configured": bool(OPENWEATHER_API_KEY),
        "model": OLLAMA_MODEL,
    }


@app.get("/", response_class=HTMLResponse)
def index():
    return INDEX_HTML.read_text(encoding="utf-8")


@app.post("/ask")
async def ask_question(message: str = Form(..., min_length=1, max_length=500)):
    try:
        response = ask_agent(message.strip())
        return JSONResponse({"response": response})
    except RuntimeError as exc:
        return JSONResponse({"detail": str(exc)}, status_code=503)
    except Exception:
        logger.exception("Agent invocation failed")
        return JSONResponse(
            {"detail": "Something went wrong while answering. Please try again."},
            status_code=500,
        )
