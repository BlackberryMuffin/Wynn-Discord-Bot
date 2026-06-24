import asyncio

from discord import Intents, Embed

from src.discord_stuff import setup_commands
from src.discord_stuff.custom_client import MyClient as Client
from src.world_events.manager import wevent_loop
from src.static_vars.tokens import DISCORD as token

intents = Intents.default()
intents.message_content = True

client = Client(intents=intents)

@client.event
async def on_ready():
    await asyncio.gather(
        setup_commands.initialize(client).sync(),
        wevent_loop(client),
    )

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    await message.channel.send("ssdf", embed=Embed(title="ABC"))

class Stuff:
    class Person:
        def __init__(self, d_id: int):
            self.discord_id = d_id
    philip: Person = Person(d_id=628966762012082197)
    loren: Person = Person(d_id=697438012782411796)


client.run(token)
