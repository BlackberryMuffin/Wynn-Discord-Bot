from json import dumps
from typing import Any

def print_json(data: Any) -> None:
    print(dumps(data, indent=4))