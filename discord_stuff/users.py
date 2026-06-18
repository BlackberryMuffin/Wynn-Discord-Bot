from dataclasses import dataclass
from typing import Any

from utils.file_stuff import read_file, write_file_safe
from utils.specific_generics import SpecificGenericList

class Tags:
    @dataclass(frozen=True)
    class WEventTag:
        min:int = 0
        max:int = 2**31
        def to_dict(self):
            return [self.min, self.max]

        @staticmethod
        def normalize(n:int) -> int:
            return 0 if n < 0 else (999 if n > 999 else n)

        @staticmethod
        def factory(p_min: int, p_max: int) -> Tags.WEventTag | None:
            p_min, p_max = Tags.WEventTag.normalize(p_min), Tags.WEventTag.normalize(p_max)
            if p_min == p_max:
                return None
            if p_min > p_max:
                return Tags.WEventTag(p_max, p_min)
            return Tags.WEventTag(p_min, p_max)

        def __str__(self):
            return f"[{self.min}, {self.max}]"




@dataclass(frozen=True, init=False)
class User:
    class Settings:
        __slots__ = ("enabled", "we_messages_enabled", "enabled_wevents", "we_tags")
        def __init__(self):
            self.enabled:bool = True
            self.we_messages_enabled:bool = True
            self.enabled_wevents:SpecificGenericList[str] = SpecificGenericList(dtype=str)
            self.we_tags:SpecificGenericList[Tags.WEventTag] = SpecificGenericList(dtype=Tags.WEventTag)

        def to_dict(self):
            return {
                slot:
                    getattr(self, slot).to_dict()
                    if "to_dict" in dir(getattr(self, slot)) else
                    getattr(self, slot)
                for slot in self.__slots__
            }

        def from_dict(self, data: dict[str,Any]):
            if not data: return
            if "enabled" in data: self.enabled:bool =data["enabled"]
            if "we_messages_enabled" in data: self.we_messages_enabled:bool = data["we_messages_enabled"]
            if "enabled_wevents" in data: self.enabled_wevents += data["enabled_wevents"]
            if "we_tags" in data: self.we_tags += [Tags.WEventTag.factory(p_min=_min, p_max=_max) for _min, _max in data["we_tags"]]

    __slots__ = ("uid", "settings")
    def __init__(self, uid: int) -> None:
        object.__setattr__(self, "uid", uid)
        object.__setattr__(self, "settings", User.Settings())

    def to_dict(self):
        return {
            "id":self.uid,
            "settings": self.settings.to_dict(),
        }
