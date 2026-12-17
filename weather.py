import discord
import requests

"""
This class creates our own embed with info about the weather
details should be a dict which contains temp: temp for the name and value
so we can display them using a quick loop


In theory then weather controls can return of type WeatherEmbed and we can just push to the screen
create, put the place and the details got inside get weather then return embed
"""


class WeatherEmbed(discord.Embed):
    def __init__(self, place: str, details: dict):
        super().__init__(title=f"Weather - {place}")
        # self.add_field(name="Temp: ", value=f"{details["temp"]}")
        # self.add_field(name="Condition: ", value=f"{details["condition"]}")
        # self.set_thumbnail(url=f"https:{details["icon"]}")


class WeatherController:
    def __init__(self, key):
        self.key = key

    def get_weather(self):
        data = requests.get(
            "https://api.weatherapi.com/v1/current.json",
            params={"key": self.key, "q": "London"},
        ).json()
        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        return f"London:{temp}°C, {condition}"
