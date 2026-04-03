import discord
from discord.ext import commands
import os
from utils.helpers import create_embed
from dotenv import load_dotenv  # <-- import dotenv

# Load environment variables from .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")  # <-- get your token

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            try:
                await bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"✅ Loaded cog: {filename}")
            except Exception as e:
                print(f"❌ Failed to load {filename}: {e}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("."):
        ctx = await bot.get_context(message)
        if ctx.command is None:
            embed = create_embed(
                title="# COMMAND ERROR",
                description="-# the command has not founded you can either do check the command or use correct text if you have access you can do .help to see all commands"
            )
            await message.channel.send(embed=embed)

    await bot.process_commands(message)


print(f"TOKEN loaded? {'Yes' if TOKEN else 'No'}")
bot.run(TOKEN)  # <-- use the token from .env