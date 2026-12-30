import discord
from discord.ext import commands, tasks
import logging
from dotenv import load_dotenv, find_dotenv
import os
import asyncio
from datetime import datetime, timedelta, time
import json
from email_comp import Mailing
from weather import WeatherController
from bot import MorningApp

load_dotenv(find_dotenv())
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
EMAIL_KEY = os.getenv("EMAIL_KEY")

handler = logging.FileHandler(filename="discord.log", encoding="utf-8", mode="w")

app = MorningApp()
weather = WeatherController(WEATHER_API_KEY)
mailing = Mailing(SENDER_EMAIL, EMAIL_KEY)

dailyUpdateTime = time(hour=13, minute=24, second=30)


@tasks.loop(time=dailyUpdateTime)
async def dailyUpdate():
    channel = app.get_channel() # channel where update should appear
    mailing.update_daily()
    await channel.send("HI THERE EVERYONE")
    mailing.send_mail([""]) # list of the emails you wish to sent to
    print("Sent daily update")


app.background_loop = dailyUpdate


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
