import discord
from discord.ext import commands
import random
import os

TOKEN = os.getenv("TOKEN")  # <-- important (no hardcoding!)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

events = [
    "Family-Friendly Mode -PVP is closed and building is encouraged!",
    "Blodmoon Hour -You steal 2X more lives and can break any rule",
    "King -A random player gets a bounty on their head. İf the player survives it gets +1 life"
]

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def eventroll(ctx):
    await ctx.send(f"This sessions event is🎲: {random.choice(events)}")

bot.run(TOKEN)