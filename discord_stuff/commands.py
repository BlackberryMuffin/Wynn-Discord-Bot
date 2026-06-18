from discord import app_commands, Client, Interaction


def commands_idk(client: Client):
    tree = app_commands.CommandTree(client=client)

    @tree.command(
        name="add_world_event",
        description="Choose a world event to add",
    )
    async def first_command(interaction: Interaction, number: int, string: str):
        await interaction.response.send_message(f"Done! (not really) {number} {string}")

    return tree
