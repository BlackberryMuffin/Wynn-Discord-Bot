import asyncio
import discord
from src.discord_stuff import setup_commands
from src.discord_stuff.custom_client import MyClient as Client
from src.world_events.manager import wevent_loop
from src.static_vars.tokens import DISCORD as token

intents = discord.Intents.default()
intents.message_content = True

client = Client(intents=intents)

@client.event
async def on_ready():
    await asyncio.gather(
        setup_commands.initialize(client).sync(),
        wevent_loop(client),
    )

# @client.event # dumb test function
# async def on_message(message):
#     print(message.author, client.user) # message.author is the author, client.user is the bot
#     if message.author == client.user:
#         return
#     await message.channel.send("ssdf", embed=discord.Embed(title="ABC"))


client.run(token)
