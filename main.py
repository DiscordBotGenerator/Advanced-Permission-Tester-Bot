import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio

# Load environment variables
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# Ensure cogs directory exists
if not os.path.exists('./cogs'):
    os.makedirs('./cogs')

# Bot setup
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    await bot.load_extension('cogs.permissions')

async def main():
    async with bot:
        try:
            await bot.start(TOKEN)
        except discord.errors.LoginFailure:
            print("Invalid Discord token provided.")
            exit(1)

if __name__ == "__main__":
    asyncio.run(main())
