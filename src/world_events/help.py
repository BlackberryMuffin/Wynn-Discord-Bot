from typing import Any

from src.discord_stuff.users import User


class FormattedWorldEvent:
    def __init__(self, event: dict[str, Any]):
        self.internalName = event["internalName"]
        self.level = event["level"]
        self.discord_string = FormattedWorldEvent.__format_wevent(event)

    @staticmethod
    def __format_wevent(event: dict[str, dict[Any, Any]]) -> str:
        return (
            f"# {event["name"]}    [level {event["level"]}]" +
            f"\n### _{event["lore"]}_" +
            f"\n### The event will begin <t:{event["schedule"]}:R> (<t:{event["schedule"]}:t>)" +
            (f" at `{event["location"][0]["event"]["x"]} {event["location"][0]["event"]["y"]} {event["location"][0]["event"]["z"]}`" if len(event["location"])==1 else "")
        )

    def match_user_settings(self, user_settings: User.Settings) -> bool:
        return (
                (self.internalName in user_settings.enabled_wevents) or
                any(tag.min <= self.level <= tag.max for tag in user_settings.we_tags)
        )

    def __str__(self):
        return self.discord_string
