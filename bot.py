import discord
from discord.ext import commands, tasks


class MorningApp(commands.Bot):

    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        self.background_loop = None
        super().__init__(command_prefix="!", intents=intents)

    async def send_dm(self, user_id):
        # channel = await member.create_dm()
        # , member, *, content
        channel = self.get_user(user_id)
        await channel.send("😀")

    async def on_ready(self):
        print("Bot ready")
        await self.change_presence(
            status=discord.Status.online,
            activity=discord.Game("Waiting to tell you about the day"),
        )

        # await self.send_dm()
        users = [i for i in self.get_guild().members if not i.bot] # put the id for the server
        print(users)

        if self.background_loop and not self.background_loop.is_running():
            self.background_loop.start()
