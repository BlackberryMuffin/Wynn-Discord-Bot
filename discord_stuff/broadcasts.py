from discord_stuff.custom_client import MyClient
from discord_stuff.users import user_list

#TODO add the range tag thingies
async def broadcast_world_events_dm(client: MyClient, strings: dict[str, str]):
    for user in user_list:
        if not user.settings.enabled or not user.settings.we_messages_enabled: continue
        for key, value in strings.items():
            if key in user.settings.enabled_wevents:
                await client.send_dm(user.id, value)
