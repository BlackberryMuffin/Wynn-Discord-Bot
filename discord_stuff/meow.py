from discord import Intents

from discord_stuff.custom_client import MyClient as Client
from src.world_event_manager import wevent_loop
from static_vars.tokens import DISCORD as token

intents = Intents.default()
intents.message_content = True

client = Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')
    await wevent_loop(client)

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    await client.send_dm(628966762012082197, "Henlo")

client.run(token)
