import asyncio
from os import path
from typing import Any

from datetime import datetime
from time import sleep

from discord_stuff.broadcasts import broadcast_world_events_dm
from discord_stuff.custom_client import MyClient
from utils.wynn_api import URLs, make_request
from utils.file_stuff import read_file, write_file_safe

def format_wevent(params: dict[str, dict[Any, Any]]) -> str:
    return \
f"# {params["name"]}"+\
f"\n_{params["lore"]}_"+\
f"\n### The event will begin <t:{params["schedule"]}:R> (<t:{params["schedule"]}:t>)"+\
(f" at `{params["location"][0]["event"]["x"]} {params["location"][0]["event"]["y"]} {params["location"][0]["event"]["z"]}`" if len(params["location"])==1 else "")

### variables
prev:dict = read_file(file_name="shutdown_resistance/we_prev.json", decode_json=True, decoding_fallback={})
we_names:dict = read_file(file_name="shutdown_resistance/we_names.json", decode_json=True, decoding_fallback={})

def get_events(*, debugging=False) -> dict[str, str]:
    global prev
    ### request the api contents and convert them to a native python object
    ### then turns the contents into a dict, to account for possible shuffling
    ### TODO there is currently no error handling for if the response is faulty or there is no response
    cur = (
        {e["internalName"]:(e, e.pop("internalName"))[0] for e in read_file(file_name="tmp_world_event_example.json", decode_json=True, decoding_fallback={})}
        if debugging else
        {e["internalName"]:(e, e.pop("internalName"))[0] for e in make_request(URLs.world_events)}
    )
    strings = {}
    for event_id in cur:
        ### Stores the actual names corresponding to internal names
        we_names[event_id] = cur[event_id]["name"]

        ### convert string timestamps to unix timestamps, with None turning into -infinity
        if cur[event_id]["schedule"]:
            cur[event_id]["schedule"] = int(datetime.fromisoformat(cur[event_id]["schedule"]).timestamp())
        ### checks if the scheduling a given event is new and if it is, saves a derived discord-formatted string to `strings`
        if (debugging or prev) and cur[event_id]["schedule"] is not None and (
            event_id not in prev or
            event_id in prev and prev[event_id] < cur[event_id]["schedule"]
        ):
            strings[event_id] = format_wevent(cur[event_id])

    ### re-set variables and then wait for 2 minutes
    prev = {k:v["schedule"] for k,v in cur.items() if v["schedule"]}
    write_file_safe(file_name=f"shutdown_resistance/we_prev.json", content=prev, encode_json=True)
    write_file_safe(file_name=f"shutdown_resistance/we_names.json", content=we_names, encode_json=True)
    return strings


async def wevent_loop(client: MyClient):
    debugging = False
    while True:
        strings = get_events(debugging=debugging)
        await broadcast_world_events_dm(client, strings)
        if debugging:
            print(("\n" * 5).join(strings.values()))
            break
        else:
            await asyncio.sleep(13)