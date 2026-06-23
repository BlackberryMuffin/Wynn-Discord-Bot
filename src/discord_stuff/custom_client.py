import discord
from src.utils.discord_util import split_up_message


class MyClient(discord.Client):
    async def send_dm(self, user_id: int, message: str):
        user = await self.fetch_user(user_id)
        try:
            msg_list = split_up_message(message)
            prev_msg = await user.send(msg_list[0])
            for msg in msg_list[1:]:
                prev_msg = await prev_msg.reply(msg)
        except discord.errors.NotFound as e:
            ### TODO add proper ERROR LOGGER
            print(str(e))

