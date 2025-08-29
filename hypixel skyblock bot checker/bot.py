import discord
from discord.ext import commands
import json

# Load config
with open("config.json") as f:
    config = json.load(f)

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Load cogs
initial_extensions = ["cogs.skyblock_check"]

if __name__ == "__main__":
    for ext in initial_extensions:
        bot.load_extension(ext)

bot.run(config["discord_token"])
