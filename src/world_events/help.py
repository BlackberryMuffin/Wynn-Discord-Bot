from typing import Any

from discord import Embed, Colour

import src.utils.url
from src.discord_stuff.users import User
from src.static_vars.word_event_storage import we_images
from src.utils.url import verify_url


class FormattedWorldEvent:
    def __init__(self, event: dict[str, Any]):
        self.internalName = event["internalName"]
        self.level = event["level"]
        self.discord_string = FormattedWorldEvent.__format_wevent(event)
        self.discord_embed = FormattedWorldEvent.__format_wevent_embed(event)

    @staticmethod
    def __format_wevent(event: dict[str, dict[Any, Any]]) -> str:
        return (
            f"# {event["name"]}    [level {event["level"]}]" +
            f"\n### _{event["lore"]}_" +
            f"\n### The event will begin <t:{event["schedule"]}:R> (<t:{event["schedule"]}:t>)" +
            (f" at `{event["location"][0]["event"]["x"]} {event["location"][0]["event"]["y"]} {event["location"][0]["event"]["z"]}`" if len(event["location"])==1 else "")
        )

    @staticmethod
    def __format_wevent_embed(event: dict[str, dict[Any, Any]]) -> Embed:
        embed = Embed(
            description=f"# {event["name"]}    [level {event["level"]}]" +
            f"\n### _{event["lore"]}_" +
            f"\n### The event will begin <t:{event["schedule"]}:R> (<t:{event["schedule"]}:t>)" +
            (f"\nat `{event["location"][0]["event"]["x"]} {event["location"][0]["event"]["y"]} {event["location"][0]["event"]["z"]}`" if len(event["location"])==1 else ""),
            colour=Colour.red() if event["internalName"] == "a63b2c02" else Colour.blue()
        )
        image_url = we_images.get(event["internalName"])
        if image_url is not None and verify_url(image_url):
            embed.set_image(url=image_url)

        return embed

    def match_user_settings(self, user_settings: User.Settings) -> bool:
        return (
                (self.internalName in user_settings.enabled_wevents) or
                any(tag.min <= self.level <= tag.max for tag in user_settings.we_tags)
        )

    def __str__(self):
        return self.discord_string
