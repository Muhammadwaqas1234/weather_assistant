from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import requests

from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain.agents import create_agent

# -----------------------------------
# FASTAPI SETUP
# -----------------------------------
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# -----------------------------------
# LLM MODEL
# -----------------------------------
llm = ChatOllama(
    model="llama3.2",
    temperature=0.2
)

# -----------------------------------
# TOOL
# -----------------------------------
@tool
def weather_tool(location: str):
    """Get real-time weather for a city."""
    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={location}&appid=USE_KEY_HERE"
    )
    r = requests.get(url).json()

    if r.get("cod") != 200:
        return "City not found."

    return f"Weather in {r['name']}: {r['main']['temp']}°C, {r['weather'][0]['description']}"

# -----------------------------------
# AGENT
# -----------------------------------
agent = create_agent(
    model=llm,
    tools=[weather_tool],
    system_prompt = """
You are ONLY a weather assistant.

WEATHER DETECTION (VERY IMPORTANT):
A question MUST be treated as a weather question if it includes ANY of these words:
- weather
- temperature
- temp
- climate
- hot
- cold
- rain
- sunny
- cloudy
- humidity
- heat
- forecast
- storm
- conditions

IF any of these words appear in the user message, it IS a weather question. Do NOT treat it as non-weather.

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

)


# -----------------------------------
# AGENT CALL FUNCTION
# -----------------------------------
def ask_agent(user_message: str) -> str:
    try:
        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_message}]}
        )

        # FIX: Extract only the last AI message content
        if "messages" in result:
            last_msg = result["messages"][-1]
            return last_msg.content
        
        return str(result)

    except Exception as e:
        return f"Error calling agent: {e}"



# -----------------------------------
# ROUTES
# -----------------------------------
@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/ask")
async def ask_question(message: str = Form(...)):
    response = ask_agent(message)
    return JSONResponse({"response": response})

