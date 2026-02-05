import os
import requests
from datetime import datetime
import pytz
from langchain.tools import Tool


def get_weather(city: str) -> str:
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        return "Error: WEATHER_API_KEY not configured"
    
    try:
        print(f"🌐 Calling OpenWeatherMap API for: {city}")
        url = "http://api.openweathermap.org/data/2.5/weather"
        response = requests.get(url, params={"q": city, "appid": api_key, "units": "metric"}, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        return f"""Weather in {data['name']}, {data['sys']['country']}:
- Temperature: {data['main']['temp']}°C (feels like {data['main']['feels_like']}°C)
- Conditions: {data['weather'][0]['description'].capitalize()}
- Humidity: {data['main']['humidity']}%
- Wind: {data['wind']['speed']} m/s"""
    except Exception as e:
        return f"Error: {str(e)}"


def get_current_time(timezone: str = "UTC") -> str:
    try:
        tz = pytz.timezone(timezone)
        return f"Time in {timezone}: {datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S %Z')}"
    except Exception as e:
        return f"Error: {str(e)}"


def get_current_date(timezone: str = "UTC") -> str:
    try:
        tz = pytz.timezone(timezone)
        return f"Date in {timezone}: {datetime.now(tz).strftime('%A, %B %d, %Y')}"
    except Exception as e:
        return f"Error: {str(e)}"


def list_timezones() -> str:
    return "Common timezones:\n" + "\n".join([
        "- UTC", "- America/New_York", "- America/Los_Angeles",
        "- Europe/London", "- Europe/Paris", "- Asia/Tokyo", "- Australia/Sydney"
    ])


weather_tool = Tool(name="get_weather", func=lambda city: get_weather(city),
    description="Get weather for a city. Input: city name")

time_tool = Tool(name="get_current_time", func=get_current_time,
    description="Get time in timezone. Input: timezone string")

date_tool = Tool(name="get_current_date", func=get_current_date,
    description="Get date in timezone. Input: timezone string")

timezone_tool = Tool(name="list_timezones", func=lambda x="": list_timezones(),
    description="List common timezones")

ALL_TOOLS = [weather_tool, time_tool, date_tool, timezone_tool]
