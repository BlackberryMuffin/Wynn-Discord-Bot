# This example requires the 'message_content' intent.

import discord
from discord import Message, Guild, client, Interaction


class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith('$hello'):
            await message.reply('Hello!')



intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(open(".TOKEN", "r").read())

Guild
Message
Interaction