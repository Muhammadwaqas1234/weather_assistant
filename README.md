# Weather AI Assistant 🌦️

A **smart, AI-powered Weather Assistant** built with **FastAPI**, **LangChain**, and **LLaMA 3.2**, capable of understanding natural language queries and providing **real-time weather updates**.  

---

## Features

- ✅ Detects weather-related questions automatically using keywords like:
  `weather, temperature, rain, forecast, storm, climate, sunny, cloudy, hot, cold, humidity`
- ✅ Fetches **real-time weather data** for any city worldwide using the **OpenWeatherMap API**
- ✅ Corrects minor city name typos automatically
- ✅ Responds politely to **non-weather queries**
- ✅ Fully responsive **chat interface** with typing animations and professional design

---

## Technologies Used

- **FastAPI** – Modern, fast backend framework for building APIs  
- **Jinja2 Templates** – Serving a responsive HTML frontend  
- **LangChain & ChatOllama (LLaMA 3.2)** – AI reasoning for understanding user queries  
- **OpenWeatherMap API** – Real-time weather data  
- **JavaScript, CSS3** – Frontend interactions and animations  
- **Python 3.12** – Backend development  

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/weather-ai-assistant.git
cd weather-ai-assistant



Create a virtual environment and activate it:

python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


⚠️ If using form data in FastAPI, install:
pip install python-multipart

Set your OpenWeatherMap API key in main.py:

appid = "YOUR_OPENWEATHERMAP_API_KEY"

Running the Application
uvicorn main:app --reload


Open your browser at http://127.0.0.1:8000

Start chatting with your Weather AI Assistant


weather-ai-assistant/
├── main.py           # FastAPI backend & AI agent setup
├── templates/
│   └── index.html    # Frontend HTML
├── static/
│   ├── style.css     # Chat UI styles
│   └── script.js     # Frontend logic
├── README.md
├── requirements.txt
