import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os 
from discord import requests
import asyncio
from datetime import datetime, timedelta
import json

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default() 
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event 
async def on_ready():
    print(f"Whats up bruv, {bot.user.name}")

# WeatherAPI configuration
WEATHER_BASE_URL = 'https://api.weatherapi.com/v1'

bot.run(token, log_handler=handler, log_level=logging.DEBUG)

