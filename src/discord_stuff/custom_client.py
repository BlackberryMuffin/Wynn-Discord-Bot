from typing import Optional

import discord
from discord import Embed

from src.utils.discord_util import split_up_message


class MyClient(discord.Client):
    # checking elif message instead of else incase we are somehow gonna expand on this function (also incase both were empty)
    async def send_dm(self, user_id: int, embed: Embed = None, message: str = None):
        if embed: await self.send_dm_embed(user_id, embed)
        elif message: await self.send_dm_msg(user_id, message)
        else: print("Both message and embed was empty!")

    async def send_dm_msg(self, user_id: int, message: str):
        user = await self.fetch_user(user_id)
        try:
            msg_list = split_up_message(message)
            prev_msg = await user.send(msg_list[0])
            for msg in msg_list[1:]:
                prev_msg = await prev_msg.reply(msg)
        except discord.errors.NotFound as e:
            ### TODO add proper ERROR LOGGER
            print(str(e))

    async def send_dm_embed(self, user_id: int, embed: Embed):
        user = await self.fetch_user(user_id)
        try:
            await user.send(embed=embed)
        except discord.errors.NotFound as e:
            ### TODO add proper ERROR LOGGER
            print(str(e))