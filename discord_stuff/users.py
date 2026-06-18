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




@dataclass(frozen=True)
class User:
    class Settings:
        __slots__ = ("enabled", "we_messages_enabled", "enabled_wevents", "we_tags")
        def __init__(self):
            self.enabled:bool = True
            self.we_messages_enabled:bool = True
            self.enabled_wevents:list[str] = SpecificGenericList(dtype=str)
            self.we_tags:list[Tags.WEventTag] = SpecificGenericList(dtype=Tags.WEventTag)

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
    id:int
    settings = Settings()

    def to_dict(self):
        return {
            "id":self.id,
            "settings": self.settings.to_dict(),
        }

def load_users() -> list[User]:
    users: list[User] = SpecificGenericList(User)
    for user in read_file(file_name="shutdown_resistance/discord_users.json", decode_json=True, decoding_fallback=[]):
        new_user = User(id=user["id"])
        new_user.settings.from_dict(user["settings"])
        users.append(new_user)
    return users
user_list = load_users()

def save_users() -> None:
    write_file_safe(
        file_name="shutdown_resistance/discord_users.json",
        content=[user.to_dict() for user in user_list],
        encode_json = True
    )

ids = {
    "loren": 697438012782411796,
    "philip": 628966762012082197
}
if not user_list:
    debug_user = User(id=ids["philip"])
    we = ["822c3aab", "684f6dbd", "7bb39bb7", "b160c4d0", "3eb18e7c", "7f9027c1", "09ec1104", "7799c809", "198fd616", "fb7d73c4", "0d7134e4", "9eb85d6c", "1c622fe3", "0d44f6ba", "7077eddd", "3d6d651f", "ff90f901", "0b3840c9", "914ac5eb", "4db055c7", "324d28be", "58dbb304", "ef2a0ccc", "177c836c", "ee38ecf3", "97e0fa5e", "227d4a9e", "1e9c59ff", "c1a78dcb", "466d1628", "79a8f14e", "3a308d32", "81431a09", "c4d54fb2", "48d5999a", "112e83d4", "44ed8e15", "0d86c72b", "43cb6b68", "91e62e1a", "0d2a3ba7", "f684b1a6", "319c5cdc", "44b6091b", "5ae99426", "6d77275e", "a3254864", "1f3d66ca", "4ebcdc8a", "91f55c50", "78f4df24", "00a06b61", "e168c466", "f375604f", "c6abe690", "a63b2c02", "855e1c62", "8e4a4b61", "44b556b8", "835558fd", "7d51d09e", "4bbc8340", "82a7dd7a", "468d25a5", "9b87ac78", "450d42d1", "5d234863", "686d5e69", "892cd4ce", "bda68656" ]
    wet = [Tags.WEventTag.factory(0,5), Tags.WEventTag.factory(1000000, 100)]

    #debug_user.settings.enabled_wevents += we
    debug_user.settings.we_tags += wet

    user_list.append(debug_user)

save_users()