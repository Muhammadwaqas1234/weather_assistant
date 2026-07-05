"""Capture the weather assistant UI with a staged conversation."""
from playwright.sync_api import sync_playwright

OUT = r"C:\Users\raiwa\weather_assistant\docs\ui.png"

STAGE = """
document.getElementById('statusPill').className = 'pill online';
document.getElementById('statusText').textContent = 'Agent ready · llama3.2';
removeWelcome();
addMessage("what's the weather today in new york?", 'user');
addMessage("Right now in New York it's 12°C (feels like 10°C) with scattered clouds. Humidity is at 58% and there's a light 4.1 m/s breeze — a light jacket kind of day!", 'bot');
addMessage('and how humid is it in dubai?', 'user');
addMessage("Dubai is sitting at 33°C (feels like 37°C) with clear skies. Humidity is 61%, so it feels quite muggy — stay hydrated!", 'bot');
addMessage('who won the football match yesterday?', 'user');
addMessage('I am only a weather assistant. Please ask me about weather.', 'bot');
document.getElementById('messages').scrollTop = 0;
"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1600, "height": 1000}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto("http://127.0.0.1:8000/", wait_until="networkidle")
    page.wait_for_timeout(800)
    page.evaluate(STAGE)
    page.wait_for_timeout(500)
    page.screenshot(path=OUT, full_page=True)
    print("captured ui.png")
    browser.close()
