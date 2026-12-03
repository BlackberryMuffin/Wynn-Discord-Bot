from typing import Optional, Any

from discord import Interaction, app_commands
from discord.app_commands import CommandTree

from src.discord_stuff.custom_client import MyClient as Client
from src.discord_stuff.users import User
from src.static_vars.discord_users import ids, delete_user, get_user, schedule_save_users
from src.utils.discord_util import respond_to_interaction, auto_complete


def init(client: Client, tree: CommandTree) -> None:
    @tree.command(
        name="shutdown",
        description="Kill the bot!",
    )
    async def shutdown(interaction: Interaction) -> None:
        if interaction.user.id in ids.values():
            try:
                await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                        f"Shutting down now :robot::gun:"
                )
            finally:
                await client.close()
        else:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"lmao as if. You've been marked UwU"
            )

    @tree.command(
        name="delete_my_data",
        description="Delete all data associated with your discord user id",
    )
    async def delete_my_data(interaction: Interaction) -> None:
        deleted = delete_user(interaction.user.id)
        if deleted:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"Deleted all your data from our files. Goodbye :pleading_face:"
            )
        else:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"No data existed in the first place."
            )

    @tree.command(
        name="toggle_all_pings",
        description="Master toggle to turn off all pings.",
    )
    @app_commands.describe(value="enable/disable, leave empty to get current setting.")
    @app_commands.autocomplete(value=auto_complete(["enable", "disable"]))
    async def toggle_all_pings(interaction: Interaction, value: Optional[str]) -> Any:
        user: User = get_user(interaction.user.id)

        if value is not None and (type(value) != str or value not in ("enable", "disable")):
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"value must be either set to 'enable' or 'disable', or be left empty!"
            )
            value = None
        if value is None:
            await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                    f"Your global pings are currently turned **{"on" if user.settings.enabled else "off"}**."
            )
            return
        value = value == "enable"

        user.settings.enabled = value
        schedule_save_users()
        await respond_to_interaction(interaction=interaction, ephemeral=True, msg=
                f"Your global pings were successfully turned **{"on" if user.settings.enabled else "off"}**."
        )