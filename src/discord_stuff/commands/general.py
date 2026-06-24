from discord import app_commands, Interaction
from discord.app_commands import CommandTree

from src.discord_stuff.custom_client import MyClient as Client
from src.static_vars.discord_users import get_user, schedule_save_users, ids, delete_user
from src.utils.discord_util import respond_to_interaction


def init(client: Client, tree: CommandTree) -> None:
    @tree.command(
        name="shutdown",
        description="Kill the bot!",
    )
    async def shutdown(interaction: Interaction) -> None:
        if interaction.user.id in ids.values():
            await client.close()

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

