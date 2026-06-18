from discord_stuff.custom_client import MyClient
from src.world_events.help import FormattedWorldEvent
from static_vars.discord_users import user_list


#TODO add the range tag thingies
async def broadcast_world_events_dm(client: MyClient, formatted_wevents: list[FormattedWorldEvent]):
    for user in user_list:
        print(f"the current user is: {user}")
        if (not user.settings.enabled or not user.settings.we_messages_enabled or
                not user.settings.enabled_wevents and not user.settings.we_tags):
            continue

        for event in formatted_wevents:
            if event.match_user_settings(user.settings):
                print(f"sent\n\t{event.discord_string}\n")
                await client.send_dm(user.uid, event.discord_string)
