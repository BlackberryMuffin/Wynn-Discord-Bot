from typing import Any

import requests
from datetime import datetime
from json import loads
from time import sleep



def format_wevent(params: dict[str, dict[Any, Any]]) -> str:
    return \
f"# {params["name"]}"+\
f"\n_{params["lore"]}_"+\
f"\n### The event will begin <t:{params["schedule"]}:R> (<t:{params["schedule"]}:t>)"+\
(f" at `{params["location"][0]["event"]["x"]} {params["location"][0]["event"]["y"]} {params["location"][0]["event"]["z"]}`" if len(params["location"])==1 else "")


def send_messages(p_strings: dict[str, str]) -> None:
    # TODO
    pass


### "constants"
url:str = "https://api.wynncraft.com/v3/map/world-events"
timestamp_null = float("-inf")
debugging = False

### variables
prev:dict = {}


while True:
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
        cur[name]["schedule"] = \
            int(datetime.fromisoformat(cur[name]["schedule"]).timestamp()) if \
            cur[name]["schedule"] else \
            timestamp_null

        ### checks if a given schedule is new and uses it if it is formatted and saved in `strings`
        if (debugging or prev) and (
            name not in prev and cur[name]["schedule"] != timestamp_null or
            name in prev and prev[name] < cur[name]["schedule"]
        ):
            strings[name] = format_wevent(cur[name])

    send_messages(strings)

    ### re-set variables and then wait for 2 minutes
    prev = {k:v["schedule"] for k,v in cur.items()}
    the_list = []
    if debugging:
        break
    else:
        del cur, name, strings
        sleep(120)

if debugging:
    print(("\n"*5).join(strings.values()))