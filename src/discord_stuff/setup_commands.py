from discord import app_commands

from src.discord_stuff.custom_client import MyClient as Client
from src.discord_stuff.commands import general, world_event

def initialize(client: Client):
    tree = app_commands.CommandTree(client=client)
    (
        general.init(client, tree),
        world_event.init(client, tree)
    )
    return tree