from dataclasses import dataclass
from utils.specific_generics import SpecificGenericList


@dataclass(frozen=True)
class User:
    class Settings:
        def __init__(self):
            self.enabled:bool = True
            self.only_message_when_online:bool = False
            self.we_messages_enabled:bool = True
            self.enabled_wevents:dict = {}
            self.we_tags:list[Tags.WEventTag] = SpecificGenericList(dtype=Tags.WEventTag)
    id:int
    settings = Settings


class Tags(frozen=True):
    @dataclass
    class WEventTag:
        min:int = 0
        max:int = 2**31