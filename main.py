import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv, find_dotenv
import os
import asyncio
from datetime import datetime, timedelta
import json
from weather import WeatherController
from bot import MorningApp

load_dotenv(find_dotenv())
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

handler = logging.FileHandler(filename="discord.log", encoding="utf-8", mode="w")


app = MorningApp()
weather = WeatherController(WEATHER_API_KEY)


@app.command()
async def test(ctx):
    # await ctx.send(f"You're a sucker {arg}")
    # await ctx.send(embed=WeatherEmbed(place, weather.get_weather(place)))
    await ctx.send(weather.get_weather())


@app.command()
async def maxwell(ctx):
    e = discord.Embed()
    e.set_image(url="https://media.tenor.com/X5ATMhUr7PgAAAAj/blu-zushi-cat.gif")
    await ctx.send(embed=e)


@app.event
async def on_command_error(ctx, error):
    print("Command error:", error)
    await ctx.send("ERROR")


app.run(DISCORD_TOKEN, log_handler=handler, log_level=logging.DEBUG)
