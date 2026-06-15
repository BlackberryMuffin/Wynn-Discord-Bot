from typing import Any

import requests
from datetime import datetime
from json import loads
from time import sleep
from os.path import exists as path_exists
import threading
from utils.file_stuff import read_file, write_file_safe

def format_wevent(params: dict[str, dict[Any, Any]]) -> str:
    return \
f"# {params["name"]}"+\
f"\n_{params["lore"]}_"+\
f"\n### The event will begin <t:{params["schedule"]}:R> (<t:{params["schedule"]}:t>)"+\
(f" at `{params["location"][0]["event"]["x"]} {params["location"][0]["event"]["y"]} {params["location"][0]["event"]["z"]}`" if len(params["location"])==1 else "")

### "constants"
url:str = "https://api.wynncraft.com/v3/map/world-events"
debugging = True

### variables
prev:dict = read_file(file_name="shutdown_resistance/we_prev.json", decode_json=True, decoding_fallback={})
we_names:dict = read_file(file_name="shutdown_resistance/we_names.json", decode_json=True, decoding_fallback={})

def chaos() -> dict[str, str]:
    global prev
    ### request the api contents and convert them to a native python object
    ### then turns the contents into a dict, to account for possible shuffling
    ### TODO there is currently no error handling for if the response is faulty or there is no response
    cur = (
        {e["internalName"]:(e, e.pop("internalName"))[0] for e in loads(open("tmp_world_event_example.json", "r").read())}
        if debugging else
        {e["internalName"]:(e, e.pop("internalName"))[0] for e in requests.get(url).json()}
    )

    strings = {}
    for name in cur:
        ### convert string timestamps to unix timestamps, with None turning into -infinity
        if cur[name]["schedule"]:
            cur[name]["schedule"] = int(datetime.fromisoformat(cur[name]["schedule"]).timestamp())

        ### checks if the scheduling a given event is new and if it is, saves a derived discord-formatted string to `strings`
        if (debugging or prev) and cur[name]["schedule"] is not None and (
            name not in prev or
            name in prev and prev[name] < cur[name]["schedule"]
        ):
            strings[name] = format_wevent(cur[name])

    ### re-set variables and then wait for 2 minutes
    prev = {k:v["schedule"] for k,v in cur.items() if v["schedule"]}
    write_file_safe(file_name=f"shutdown_resistance/we_prev.json", content=prev, encode_json=True)
    return strings


def control():
    while True:
        strings = chaos()
        if debugging:
            print(("\n" * 5).join(strings.values()))
            break
        else:
            sleep(120)


we_thread = threading.Thread(target=control)
we_thread.start()