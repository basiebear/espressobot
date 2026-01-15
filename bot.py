import discord
from discord.ext import commands
import json
import os
import random

# Set intents
intents = discord.Intents.default()
intents.message_content = True

# Create bot
bot = commands.Bot(command_prefix="!", intents=intents)

# Load messages from JSON
with open("data/messages.json", "r") as f:
    messages = json.load(f)

# Event: bot is ready
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# Simple ping command
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# Greet command (random message)
@bot.command()
async def greet(ctx):
    msg = random.choice(messages["hello"])
    await ctx.send(msg)

# Bye command (random message)
@bot.command()
async def bye(ctx):
    msg = random.choice(messages["goodbye"])
    await ctx.send(msg)

# Run the bot
bot.run(os.getenv("DISCORD_TOKEN"))
