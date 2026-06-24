from json import dumps
from typing import Any, Callable


def print_json(data: Any) -> None:
    return print(dumps(data, indent=4))

def pretty_wevent(event: dict[str, Any]) -> str:
    return f"{event["name"]}   [{event["level"]}]"

### Defunct for now
def filtered_list_from_dict(data: dict[Any, Any], condition: Callable[[Any, Any], bool]) -> list[Any]:
    return [value for key, value in data.items() if condition(key, value)]