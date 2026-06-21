import discord

class MyClient(discord.Client):
    async def send_dm(self, user_id: int, message: str):
        user = await self.fetch_user(user_id)
        try:
            await user.send(message)
        except discord.errors.NotFound:
            ### TODO add ERROR LOGGER
            pass

