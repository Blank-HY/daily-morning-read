import os
import requests

def get_weather():
    key = os.getenv("WEATHER_API_KEY")
    data = requests.get("https://api.weatherapi.com/v1/current.json",
                        params={"key": key, "q": "London"}).json()
    temp = data["current"]["temp_c"]
    condition = data ["current"]["condition"]["text"]
    return f"London:{temp}°C, {condition}"

