import time
from dataclasses import dataclass
from discord import Interaction, app_commands

@dataclass(frozen=True)
class AutoComplete:
    source:dict[str, str]|list[str]|tuple[str]|set[str]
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