from dataclasses import dataclass
from datetime import datetime

import requests

@dataclass(frozen=True)
class Coordinates:
    x: int
    y: int
    z: int

@dataclass(frozen=True)
class WorldEventLocations:
    event: Coordinates
    spawn: Coordinates
    reward: Coordinates
    event_radius: int
    mob_spawn_radius: int

@dataclass(frozen=True)
class WorldEvent:
    internal_name: str
    name: str
    lore: str
    difficulty: str
    recommended_level: int
    length: str
    reward_per_level: dict[str, list[str]]  # for some reason the level in the json is also a str
    requirements: dict[str, str]  # eg: 1. "combat level" "110", "quest" "Revelations in Fall"

    location_info: list[WorldEventLocations]
    schedule: int

    def __str__(self):
        return \
                f"# {self.name}" + \
                f"\n_{self.lore}_" + \
                f"\n### The event will begin <t:{self.schedule}:R> (<t:{self.schedule}:t>)" + \
                (f" at `{self.location_info[0].event.x} {self.location_info[0].event.y} {self.location_info[0].event.z}`"
                 if len(self.location_info) == 1 else "")


def get_response_dictionary() -> list[dict]:
    url = "https://api.wynncraft.com/v3/map/world-events"
    return requests.get(url).json()

def get_available_world_events() -> list[WorldEvent]:
    d = [a for a in get_response_dictionary() if a['schedule'] is not None]

    l = []

    for w in d:
        locations = [
            WorldEventLocations(
                event=Coordinates(x=loc['event']['x'], y=loc['event']['y'], z=loc['event']['z']),
                spawn=Coordinates(x=loc['spawn']['x'], y=loc['spawn']['y'], z=loc['spawn']['z']),
                reward=Coordinates(x=loc['reward']['x'], y=loc['reward']['y'], z=loc['reward']['z']),
                event_radius=loc['radius'],
                mob_spawn_radius=loc['spawnRadius']
            )
            for loc in w['location']
        ]

        dt = int(datetime.fromisoformat(w['schedule']).timestamp())

        l.append(WorldEvent(
            internal_name=w["internalName"],
            name=w["name"],
            lore=w["lore"],
            difficulty=w["difficulty"],
            recommended_level=w["level"],
            length=w["length"],
            reward_per_level=w["rewardPerLevel"],
            requirements={req["type"]: req["value"] for req in w["requirements"]},

            location_info=locations,
            schedule=dt)
        )

    return l

previous:dict = {}

def get_new_world_events(we: list[WorldEvent]) -> list[WorldEvent]:
    global previous
    new = []
    for event in we:
        key = event.internal_name
        schedule = event.schedule

        if previous.get(key) != schedule:
            previous[key] = schedule
            new.append(event)
    return new

print("\n".join([str(e) for e in get_available_world_events()]))