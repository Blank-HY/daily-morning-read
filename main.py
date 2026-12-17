import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import asyncio
from datetime import datetime, timedelta
import json
from weather import get_weather

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


handler = logging.FileHandler(filename="discord.log", encoding="utf-8", mode="w")


class MorningApp(commands.Bot):

    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)

    async def on_ready(self):
        print("Bot ready")
        await self.change_presence(
            status=discord.Status.online,
            activity=discord.Game("Waiting to tell you about the day"),
        )


app = MorningApp()

@app.command()
async def test(ctx):
    # await ctx.send(f"You're a sucker {arg}")
    await ctx.send(get_weather())

@app.event
async def on_command_error(ctx, error):
    print("Command error:", error)

app.run(token, log_handler=handler, log_level=logging.DEBUG)
