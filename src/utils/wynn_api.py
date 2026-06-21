from dataclasses import dataclass

from src.static_vars.tokens import WYNN
import requests

from typing import Any, Iterable
from collections.abc import Callable

def factory() -> Callable[[str], Iterable]:
    get_response = requests.get
    token = WYNN
    def tmp(url: str) -> Iterable:
        return get_response(
          url,
          headers={"Authorization": f"Bearer {token}"},
        ).json()
    return tmp

make_request:Callable[[str], Iterable] = factory(); make_request.__name__ = "make_request"
del WYNN, requests, Any, Callable, factory




@dataclass
class URLs:
    generic: str = "https://api.wynncraft.com/v3/"

    world_events: str = generic + "map/world-events"