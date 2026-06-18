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
