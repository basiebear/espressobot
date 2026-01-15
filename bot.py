import discord
from discord.ext import commands
import json
import os
import random
from flask import Flask
import threading

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

with open("data/messages.json", "r") as f:
    messages = json.load(f)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

@bot.command()
async def greet(ctx):
    msg = random.choice(messages["hello"])
    await ctx.send(msg)

@bot.command()
async def bye(ctx):
    msg = random.choice(messages["goodbye"])
    await ctx.send(msg)


app = Flask("")

@app.route("/")
def home():
    return "Bot is running!"

def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

# Start Flask server in a separate thread
threading.Thread(target=run_flask).start()

bot.run(os.getenv("DISCORD_TOKEN"))
