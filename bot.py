import discord
from discord.ext import commands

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

