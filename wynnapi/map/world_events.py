from dataclasses import dataclass
from datetime import datetime

import requests
from json import dumps, loads

@dataclass
class Coordinates:
    x: int
    y: int
    z: int

@dataclass
class WorldEventGeneral:
    name: str
    lore: str
    difficulty: str
    recommended_level: int
    length: str
    reward_per_level: dict[str, list[str]] # for some reason the level in the json is also a str
    requirements: dict[str, str] #eg: 1. "combat level" "110", "quest" "Revelations in Fall"

@dataclass
class WorldEventLocations:
    event: Coordinates
    spawn: Coordinates
    reward: Coordinates
    event_radius: int
    mob_spawn_radius: int

@dataclass
class WorldEvent:
    general_info: WorldEventGeneral
    location_info: list[WorldEventLocations]
    schedule: datetime

def get_response_dictionary() -> list[dict]:
    # List world events (GET /map/world-events)
    return requests.get(
        "https://api.wynncraft.com/v3/map/world-events",
        headers={},
    ).json()

def get_available_world_events():
    d = [a for a in get_response_dictionary() if a['schedule'] is not None]

    l = []

    for w in d:
        general = WorldEventGeneral(
            name=w["name"],
            lore=w["lore"],
            difficulty=w["difficulty"],
            recommended_level=w["level"],
            length=w["length"],
            reward_per_level=w["rewardPerLevel"],
            requirements={req["type"]: req["value"] for req in w["requirements"]}
        )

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

        dt = datetime.fromisoformat(w['schedule'])

        l.append(WorldEvent(general_info=general, location_info=locations, schedule=dt))

    return l
