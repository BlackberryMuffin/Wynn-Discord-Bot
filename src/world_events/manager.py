import asyncio

from datetime import datetime

from src.discord_stuff.broadcasts import broadcast_world_events_dm
from src.discord_stuff.custom_client import MyClient
from src.world_events.help import FormattedWorldEvent
from src.utils.wynn_api import URLs, make_request
from src.utils.file_stuff import read_file
from src.static_vars.word_event_storage import we_names, prev

def get_events(*, debugging=False) -> list[FormattedWorldEvent]:
    ### request the api contents and convert them to a native python object
    ### then turns the contents into a dict, to account for possible shuffling
    ### TODO there is currently no error handling for if the response is faulty or there is no response
    cur = (

        {e["internalName"]: e for e in read_file(file_name="tmp_world_event_example.json", decode_json=True, decoding_fallback={})}
        if debugging else
        {e["internalName"]: e for e in make_request(URLs.world_events)}
    )
    formatted_wevents = []
    for event_id, event in cur.items():
        ### Stores the actual names corresponding to internal names
        we_names[event_id] = event["name"]

        ### convert string timestamps to unix timestamps, with None turning into -infinity
        if not event["schedule"]:
            continue
        event["schedule"] = int(datetime.fromisoformat(event["schedule"]).timestamp())

        ### checks if the scheduling a given event is new and if it is, saves a derived discord-formatted string to `strings`
        if debugging or prev and ( event_id not in prev    or    prev[event_id] < event["schedule"] ):
            formatted_wevents.append(FormattedWorldEvent(event))

    ### prevent bugged api scheduling (all schedules = null) from clearing prev
    ### This is mostly to prevent double-pings for the same event
    current_time = datetime.now().timestamp()
    for event_id, scheduled_time in prev.items():
        if scheduled_time > current_time:
            if not event_id in cur:
                cur[event_id] = {"schedule" : scheduled_time}
            elif not not cur[event_id]["schedule"]:
                cur[event_id]["schedule"] = scheduled_time

    ### re-set variables and then wait for 2 minutes
    prev.clear()
    prev.ior({k: v["schedule"] for k, v in cur.items() if v["schedule"]})
    prev.save_file()
    we_names.save_file()
    return formatted_wevents


async def wevent_loop(client: MyClient):
    debugging = False
    while True:
        formatted_wevents = get_events(debugging=debugging)
        if formatted_wevents:
            await broadcast_world_events_dm(client, formatted_wevents)
        else:
            print("no events to report")
        if debugging:
            #print(("\n"*3).join((str(e) for e in formatted_wevents)))
            break
        else:
            await asyncio.sleep(120 if formatted_wevents else 7)