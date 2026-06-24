from typing import Any, Optional
from src.discord_stuff.custom_client import MyClient as Client
from discord import app_commands, Interaction
from discord.app_commands import CommandTree
from src.discord_stuff.users import User, Tags
from src.static_vars.discord_users import get_user, schedule_save_users, ids
from src.static_vars.word_event_storage import we_names, we_all
from src.utils.discord_util import auto_complete, respond_to_interaction
from src.utils.simple_stuff import pretty_wevent, filtered_list_from_dict


def init(client: Client, tree: CommandTree):
    @tree.command(
        name="toggle_world_event_pings",
        description="Gets/sets rather you want to receive pings for world events.",
    )
    @app_commands.describe(value="enable/disable, leave empty to get current setting.")
    @app_commands.autocomplete(value=auto_complete(["enable", "disable"]))
    async def toggle_world_event_pings(interaction: Interaction, value: Optional[str]) -> Any:
        user: User = get_user(interaction.user.id)

        if value is not None and (type(value) != str or value not in ("enable", "disable")):
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"value must be either set to 'enable' or 'disable', or be left empty!"
            )
            value = None
        if value is None:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"Your world event pings are currently turned **{"on" if user.settings.we_messages_enabled else "off"}**."
            )
            return
        value = value == "enable"

        user.settings.we_messages_enabled = value
        schedule_save_users()
        await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"Your world event pings were successfully turned **{"on" if user.settings.we_messages_enabled else "off"}**."
        )


    @tree.command(
        name="subscribe_to_world_event",
        description="Add a world event to your subscriptions",
    )
    @app_commands.describe(world_event="The world event to be added")
    @app_commands.autocomplete(world_event=auto_complete(we_names))
    async def subscribe_to_world_event(interaction: Interaction, world_event: str) -> Any:
        if world_event not in we_names:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"# Sorryyyyyy, but I've never heard of a world event called '{world_event}', try again!"
            )
            return
        user: User = get_user(interaction.user.id)
        if world_event in user.settings.enabled_wevents:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"# You were already subscribed to `{we_names[world_event]}` ! :D"
            )
            return
        user.settings.enabled_wevents.append(world_event)
        schedule_save_users()
        await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
            f"# Successfully added `{we_names[world_event]}` to your subscriptions! :sparkles:"
        )

    @tree.command(
        name="unsubscribe_from_world_event",
        description="Removes a world event from your subscriptions",
    )
    @app_commands.describe(world_event="The world event to be removed")
    @app_commands.autocomplete(world_event=auto_complete(we_names))
    async def unsubscribe_from_world_event(interaction: Interaction, world_event: str) -> Any:
        if world_event not in we_names:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"# Sorryyyyyy, but I've never heard of a world event called '{world_event}', try again!"
            )
            return
        user: User = get_user(interaction.user.id)
        index: int = next((i for i, v in enumerate(user.settings.enabled_wevents) if v == world_event), None)
        if index is None:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"# You were not subscribed to `{we_names[world_event]}` in the first place... :face_with_spiral_eyes:"
            )
            return
        user.settings.enabled_wevents.pop(index)
        schedule_save_users()
        await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"# Successfully removed `{we_names[world_event]}` from your subscriptions! :sparkles:"
        )

    @tree.command(
        name="list_followed_world_events",
        description="Lists all world events you are following (including following via tags)",
    )
    async def list_followed_world_events(
            interaction: Interaction
    ) -> Any:
        user: User = get_user(interaction.user.id)
        if not user.settings.enabled_wevents and not user.settings.we_tags:
            await respond_to_interaction(interaction=interaction, msg=
                    f"# You have no subscribed world nor any active tags :pensive:"
            )
            return

        enabled_world_events = filtered_list_from_dict(
            we_all,
            lambda event_id, event:
                event_id in user.settings.enabled_wevents
        )
        enabled_world_events.sort(key=lambda event: event["level"])
        enabled_world_events = [pretty_wevent(event) for event in enabled_world_events]
        await respond_to_interaction(interaction=interaction, msg=
            f"# You're currently subscribed to the world events:\n- {"\n- ".join(enabled_world_events or ["> You are not subscribed to any world events"])}\n\n" +
            f"# Your active tags are:\n1. {"\n1. ".join([str(tag) for tag in user.settings.we_tags] or ["> You have no active Tags"])}"
        )

    @tree.command(
        name="list_non-followed_world_events",
        description="Lists all world events you are not following (including following via tags)"
    )
    @app_commands.describe(
        lvl_min="Minimum level the world events shown should be",
        lvl_max="Maximum level the world events shown should be"
    )
    async def list_non_followed_world_events(
            interaction: Interaction,
            lvl_min: int = 0,
            lvl_max: int = 999
    ) -> None:
        user: User = get_user(interaction.user.id)

        disabled_world_events = filtered_list_from_dict(
            we_all,
            lambda event_id, event:
                event_id not in user.settings.enabled_wevents and
                lvl_min <= event["level"] <= lvl_max
        )
        disabled_world_events.sort(key=lambda event: event["level"])
        disabled_world_events = [pretty_wevent(event) for event in disabled_world_events]

        if not user.settings.enabled_wevents:
            await respond_to_interaction(interaction=interaction, msg=
                    f"# to enable world events, type /enable world_events" +  # TODO add enable/disable <feature> commands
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
        lvl_min="Minimum level the world events shown should be",
        lvl_max="Maximum level the world events shown should be"
    )
    async def list_all_world_events(
            interaction: Interaction,
            lvl_min: int = 0,
            lvl_max: int = 999
    ) -> None:
        world_events = filtered_list_from_dict(
            we_all,
            lambda _, event:
                lvl_min <= event["level"] <= lvl_max
        )
        world_events.sort(key=lambda event: event["level"])
        world_events = [pretty_wevent(event) for event in world_events]

        await respond_to_interaction(interaction=interaction, msg=
                f"# All world events:\n- {"\n- ".join(world_events)}"
        )

    @tree.command(
        name="add_world_event_tag",
        description="Add a tag. All events matching any tag will be treated as though they were subscribed."
    )
    @app_commands.describe(
        lvl_min="Minimum level a world event must be. (inclusive)",
        lvl_max="Maximum level a world event must be. (inclusive)"
    )
    async def add_world_event_tag(
            interaction: Interaction,
            lvl_min: int,
            lvl_max: int
    ) -> None:
        if lvl_min > lvl_max:
            await respond_to_interaction(interaction, ephemeral=True, msg=
                    f"Minimum should not be higher than maximum"
            )
            return

        user: User = get_user(interaction.user.id)

        new_tag = Tags.WEventTag(min=lvl_min, max=lvl_max)
        already_present = next(([tag.min, tag.max] for tag in user.settings.we_tags if tag == new_tag), False)

        if already_present:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"Tag {already_present} is already present as a world event tag"
            )
            return
        user.settings.we_tags.append(new_tag)
        schedule_save_users()
        await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"Added world event tag {new_tag}! :head_shaking_vertically: "
        )


    @tree.command(
        name="remove_world_event_tag",
        description="Remove a tag either by its index or its values (use /list_followed_world_events to get either)."
    )
    @app_commands.describe(
        index="The index of the world event tag to remove. (1-indexed)",
        lvl_min="Minimum level a world event must be. (inclusive)",
        lvl_max="Maximum level a world event must be. (inclusive)"
    )
    async def remove_world_event_tag(
            interaction: Interaction,
            index: Optional[int] = None,
            lvl_min: Optional[int] = None,
            lvl_max: Optional[int] = None
    ) -> None:
        user: User = get_user(interaction.user.id)

        if index is not None:
            if index > len(user.settings.we_tags):
                await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                        f"Tag {index} is out of range. Use /list_followed_world_events to list all tags and their indices!"
                )
            else:
                tag = user.settings.we_tags.pop(index-1)
                schedule_save_users()
                await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                        f"Tag {str(tag)} was removed from your tags!"
                )
            return
        if lvl_min is None or lvl_max is None:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"Disallowed input! Either input or both lvl_min and lvl_max must be set"
            )
            return
        test_tag = Tags.WEventTag(min=lvl_min, max=lvl_max)
        index = next((i for i, tag in enumerate(user.settings.we_tags) if tag == test_tag), None)
        if index is None:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"No tag present matching {str(test_tag)}."
            )
            return
        tag = user.settings.we_tags.pop(index)
        schedule_save_users()
        await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"Tag {str(tag)} was removed from your tags!"
        )