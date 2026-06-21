from typing import Any
from discord import app_commands, Client, Interaction

from src.discord_stuff.users import User
from src.static_vars.discord_users import get_user, schedule_save_users, ids
from src.static_vars.word_event_storage import we_names, we_all
from src.utils.discord_util import AutoComplete, respond_to_interaction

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
    async def subscribe_to_world_event(interaction: Interaction, world_event: str) -> Any:
        if world_event not in we_names:
            return await interaction.response.send_message(
                f"# Sorryyyyyy, but I've never heard of a world event called '{world_event}', try again!",
                ephemeral=True
            )
        user: User = get_user(interaction.user.id)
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
    async def unsubscribe_from_world_event(interaction: Interaction, world_event: str) -> Any:
        if world_event not in we_names:
            return await interaction.response.send_message(
                f"# Sorryyyyyy, but I've never heard of a world event called '{world_event}', try again!",
                ephemeral=True
            )
        user: User = get_user(interaction.user.id)
        index: int = next((i for i, v in enumerate(user.settings.enabled_wevents) if v==world_event), None)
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
    @app_commands.describe(
        minimum_level="Minimum level the world events shown should be (Optional)",
        maximum_level="Maximum level the world events shown should be (Optional)"
    )
    async def list_subscribed_world_events(
            interaction: Interaction,
            minimum_level: int = 0,
            maximum_level: int = 999
    ) -> Any:
        user: User = get_user(interaction.user.id)
        if not user.settings.enabled_wevents and not user.settings.we_tags:
            return await respond_to_interaction(interaction=interaction, msg=

                f"# You have no subscribed world nor any active tags :pensive:"
            )
        enabled_world_events = [f"{event["name"]}   [{event["level"]}]" for event in we_all if event["internalName"] in user.settings.enabled_wevents and minimum_level <= event["level"] <= maximum_level]

        return await respond_to_interaction(interaction=interaction, msg=

            f"# You're currently subscribed to the world events:\n- {"\n- ".join(enabled_world_events)}\n\n"+

            f"# Your active tags are:\n### - {"\n### - ".join([str(tag) for tag in user.settings.we_tags])}"
        )

    @tree.command(
        name="list_unsubscribed_world_events",
        description="Lists all world events you are not subscribed to (world events in a tag are not shown)"
    )
    @app_commands.describe(
        minimum_level="Minimum level the world events shown should be (Optional)",
        maximum_level="Maximum level the world events shown should be (Optional)"
    )
    async def list_unsubscribed_world_events(
            interaction: Interaction,
            minimum_level: int = 0,
            maximum_level: int = 999
    ) -> None:
        user: User = get_user(interaction.user.id)

        disabled_world_events = [f"{event["name"]}   [{event["level"]}]" for event in we_all if event["internalName"] not in user.settings.enabled_wevents and minimum_level <= event["level"] <= maximum_level]

        if not user.settings.enabled_wevents:
            await respond_to_interaction(interaction=interaction, msg=
                f"# to enable world events, type /enable world_events"+ # TODO add enable/disable <feature> commands
                f"# You are not subscribed to the world events:\n- {"\n- ".join(disabled_world_events)}"
            )
            return
        await respond_to_interaction(interaction=interaction, msg=
            f"# You are not subscribed to the world events:\n- {"\n- ".join(disabled_world_events)}"
        )

    @tree.command(
        name="list_all_world_events",
        description="Lists all world events"
    )
    @app_commands.describe(
        minimum_level="Minimum level the world events shown should be (Optional, required with maximum_level)",
        maximum_level="Maximum level the world events shown should be (Optional, required with minimum)level)"
    )
    async def list_all_world_events(
            interaction: Interaction,
            minimum_level: int = 0,
            maximum_level: int = 999
    ) -> None:
        disabled_world_events = [f"{event["name"]}   [{event["level"]}]" for event in we_all if minimum_level <= event["level"] <= maximum_level]

        await respond_to_interaction(interaction=interaction, msg=

            f"# All world events:\n- {"\n- ".join(disabled_world_events)}"
        )

    # TODO something something lambda world event list function

    # TODO commands to manage tags

    return tree
