from typing import Callable, Any, Coroutine, Awaitable

from discord import Interaction, app_commands, Message
from discord.app_commands import Choice


def auto_complete(source: dict[str, str] | list[str] | tuple[str] | set[str])\
        -> Callable[[Interaction, str], Coroutine[Any, Any, list[Choice[str]]]]:
    print(source)
    """
    A generator function, returning a function to be used for discord command auto-completion.
    The returned function is intended for the use with @app_commands.autocomplete annotations like\n
    - @app_commands.autocomplete(world_event=auto_complete(<object with strings>))
    Args:
        source (source: dict[str, str] | list[str] | tuple[str] | set[str]:
            The source object to pull options from.

            - Simply lists the values as they are for lists, tuples, sets, etc.
            - For dicts, the value-strings are listed with the keys being the actual internal return value
    """
    async def result_function(interaction: Interaction, current: str) -> list[app_commands.Choice[str]]:
        print(1, source)
        out = []
        if isinstance(source, dict):
            out = [
                app_commands.Choice(name=ingame_name, value=internal_name)
                for internal_name, ingame_name in source.items() if current.lower() in ingame_name.lower()
            ]
        elif any(isinstance(source, t) for t in [list,tuple,set]):
            out = [
                app_commands.Choice(name=value, value=value)
                for value in source if current.lower() in value.lower()
            ]
        return out [:25]
    return result_function



def split_up_message(message: str, *, max_length: int = 2000) -> tuple[str]:
    messages_to_send = []
    while message:
        if len(message) <= max_length:
            messages_to_send.append(message)
            break
        cur = message[:max_length].split("\n")
        dump_last_element = (
                message[max_length] != "\n" and
                len(cur) > 1
        )
        cur_combined = "\n".join(cur[:-1 if dump_last_element else None])
        messages_to_send.append(cur_combined)

        message = message[len(cur_combined):]
    return tuple(messages_to_send)



async def respond_to_interaction(interaction: Interaction, msg :str, ephemeral=False) -> None:
    list_to_send = split_up_message(msg)
    await interaction.response.send_message(list_to_send[0], ephemeral=ephemeral)
    for msg_segment in list_to_send[1:]:
        await interaction.followup.send(msg_segment, ephemeral=ephemeral)



### you can get those ids from a message: Message like this:
#     server_id = message.guild.id
#     channel_id = message.channel.id
#     message_id = message.id
def get_message_url(server_id: int, channel_id: int, message_id: int) -> str:
    return f"https://discord.com/channels/{server_id}/{channel_id}/{message_id}"

def get_message_url_from_message(msg: Message) -> str:
    return get_message_url(msg.guild.id, msg.channel.id, msg.id)