from typing import Any
from discord import app_commands, Client, Interaction

from discord_stuff.users import User
from static_vars.discord_users import get_user, schedule_save_users, ids
from static_vars.word_event_storage import we_names
from utils.discord_util import AutoComplete

def commands_idk(client: Client):
    tree = app_commands.CommandTree(client=client)

    @tree.command(
        name="shutdown",
        description="Kill the bot!",
    )
    async def shutdown(interaction: Interaction) -> None:
        if interaction.user.id in ids.values():
            await client.close()

    @tree.command(
        name="subscribe_to_world_event",
        description="Add a world event to your subscriptions",
    )
    @app_commands.describe(world_event="The world event to be added")
    @app_commands.autocomplete(world_event=AutoComplete(we_names).__call__)
    async def subscribe_to_world_event(interaction: Interaction, world_event:str) -> Any:
        if world_event not in we_names:
            return await interaction.response.send_message(
                f"# Sorryyyyyy, but I've never heard of a world event called '{world_event}', try again!",
                ephemeral=True
            )
        user:User = get_user(interaction.user.id)
        if world_event in user.settings.enabled_wevents:
            return await interaction.response.send_message(
                f"# You were already subscribed to `{we_names[world_event]}` ! :D",
                ephemeral=True
            )
        user.settings.enabled_wevents.append(world_event)
        schedule_save_users()
        return await interaction.response.send_message(
            f"# Successfully added `{we_names[world_event]}` to your subscriptions! :sparkles:",
            ephemeral=True
        )

    @tree.command(
        name="unsubscribe_from_world_event",
        description="Removes a world event from your subscriptions",
    )
    @app_commands.describe(world_event="The world event to be removed")
    @app_commands.autocomplete(world_event=AutoComplete(we_names).__call__)
    async def unsubscribe_from_world_event(interaction: Interaction, world_event:str) -> Any:
        if world_event not in we_names:
            return await interaction.response.send_message(
                f"# Sorryyyyyy, but I've never heard of a world event called '{world_event}', try again!",
                ephemeral=True
            )
        user:User = get_user(interaction.user.id)
        index:int = next((i for i, v in enumerate(user.settings.enabled_wevents) if v==world_event), None)
        if index is None:
            return await interaction.response.send_message(
                f"# You were not subscribed to `{we_names[world_event]}` in the first place... :face_with_spiral_eyes:",
                ephemeral=True
            )
        user.settings.enabled_wevents.pop(index)
        schedule_save_users()
        return await interaction.response.send_message(
            f"# Successfully removed `{we_names[world_event]}` from your subscriptions! :sparkles:",
            ephemeral=True
        )

    @tree.command(
        name="list_subscribed_world_events",
        description="Lists all world events you are subscribed to",
    )
    async def unsubscribe_from_world_event(interaction: Interaction) -> Any:
        user:User = get_user(interaction.user.id)
        if not user.settings.enabled_wevents and not user.settings.we_tags:
            return await interaction.response.send_message(
                f"# You have no subscribed world nor any active tags :pensive:"
            )
        return await interaction.response.send_message(
            f"# You're currently subscribed to the world events:\n### - {"\n### - ".join([we_names[event_id] for event_id in user.settings.enabled_wevents])}\n\n"+
            f"# Your active tags are:\n### - {"\n### - ".join([str(tag) for tag in user.settings.we_tags])}"
        )





    return tree
