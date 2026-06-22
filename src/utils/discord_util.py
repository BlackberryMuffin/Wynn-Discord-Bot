import time
from dataclasses import dataclass
from discord import Interaction, app_commands, Message


@dataclass(frozen=True)
class AutoComplete: # TODO? make this more readable i dont wanna refactor this myself. (yes yes you are good at python with comprehensions and ternaries mixed all together with other python stuff but i really dont wanna deal with reading stuff like this pls ok ty <3
    source: dict[str, str] | list[str] | tuple[str] | set[str]
    async def __call__(self, interaction: Interaction, current: str) -> list[app_commands.Choice[str]]:
        print(type(self.source))
        return ([
            app_commands.Choice(name=ingame_name, value=internal_name)
            for internal_name, ingame_name in self.source.items() if current.lower() in ingame_name.lower()
        ] if isinstance(self.source, dict) else [
            app_commands.Choice(name=cur, value=cur)
            for cur in self.source if current.lower() in self.source.lower()
        ] if any(isinstance(self.source, t) for t in [list,tuple,set]) else [
        ])[:25]

async def respond_to_interaction(interaction: Interaction, msg :str, ephemeral=False):
    cur_time = time.time()
    list_to_send = []
    while msg:
        cur = msg[:2000].split("\n")
        cur_combined = "\n".join(cur[:-1 if len(msg) > 2000 and msg[2000] != "\n" else None])
        list_to_send.append(cur_combined)

        msg = msg[len(cur_combined):]

    await interaction.response.send_message(list_to_send[0], ephemeral=ephemeral)

    for msg_segment in list_to_send[1:]:
        await interaction.followup.send(msg_segment, ephemeral=ephemeral)

    print(time.time() - cur_time)

### you can get those ids from a message: Message like this:
#     server_id = message.guild.id
#     channel_id = message.channel.id
#     message_id = message.id
def get_message_url(server_id: int, channel_id: int, message_id: int) -> str:
    return f"https://discord.com/channels/{server_id}/{channel_id}/{message_id}"

def get_message_url_from_message(msg: Message) -> str:
    return get_message_url(msg.guild.id, msg.channel.id, msg.id)