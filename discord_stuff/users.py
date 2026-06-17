from dataclasses import dataclass
from utils.specific_generics import SpecificGenericList

class Tags:
    @dataclass(frozen=True)
    class WEventTag:
        min:int = 0
        max:int = 2**31

@dataclass(frozen=True)
class User:
    class Settings:
        __slots__ = ("enabled", "only_message_when_online", "we_messages_enabled", "enabled_wevents", "we_tags")
        def __init__(self):
            self.enabled:bool = True
            self.only_message_when_online:bool = False
            self.we_messages_enabled:bool = True
            self.enabled_wevents:list = [str]
            self.we_tags:list[Tags.WEventTag] = SpecificGenericList(dtype=Tags.WEventTag)
    id:int
    settings = Settings()


user_list: list[User] = []

loren = User(id=697438012782411796)
user_list.append(loren)

we = ["822c3aab", "684f6dbd", "7bb39bb7", "b160c4d0", "3eb18e7c", "7f9027c1", "09ec1104", "7799c809", "198fd616", "fb7d73c4", "0d7134e4", "9eb85d6c", "1c622fe3", "0d44f6ba", "7077eddd", "3d6d651f", "ff90f901", "0b3840c9", "914ac5eb", "4db055c7", "324d28be", "58dbb304", "ef2a0ccc", "177c836c", "ee38ecf3", "97e0fa5e", "227d4a9e", "1e9c59ff", "c1a78dcb", "466d1628", "79a8f14e", "3a308d32", "81431a09", "c4d54fb2", "48d5999a", "112e83d4", "44ed8e15", "0d86c72b", "43cb6b68", "91e62e1a", "0d2a3ba7", "f684b1a6", "319c5cdc", "44b6091b", "5ae99426", "6d77275e", "a3254864", "1f3d66ca", "4ebcdc8a", "91f55c50", "78f4df24", "00a06b61", "e168c466", "f375604f", "c6abe690", "a63b2c02", "855e1c62", "8e4a4b61", "44b556b8", "835558fd", "7d51d09e", "4bbc8340", "82a7dd7a", "468d25a5", "9b87ac78", "450d42d1", "5d234863", "686d5e69", "892cd4ce", "bda68656" ]
loren.settings.enabled_wevents += we


