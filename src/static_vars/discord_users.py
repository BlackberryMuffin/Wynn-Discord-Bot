import asyncio
from time import time

from src.discord_stuff.users import User, Tags
from src.utils.file_stuff import write_file_safe, read_file
from src.utils.specific_generics import SpecificGenericList

def load_users() -> list[User]:
    users: list[User] = SpecificGenericList(User)
    for user in read_file(file_name="shutdown_resistance/discord_users.json", decode_json=True, decoding_fallback=[]):
        new_user = User(uid=user["id"])
        new_user.settings.from_dict(user["settings"])
        users.append(new_user)
    return users



time_between_saves=10; big_lenience=time_between_saves*5; small_lenience=time_between_saves*0.8
active: bool = False
last_save_attempt: float = 0
def schedule_save_users() -> None:
    global active, last_save_attempt

    current_time = time()
    time_since_save = current_time - last_save_attempt
    if active and time_since_save < big_lenience:
        return
    if (
            time_since_save >= big_lenience or
            not active and time_since_save >= small_lenience
    ):
        __save_users()
        return

    active = True
    last_save_attempt = current_time
    asyncio.sleep(time_between_saves-time_since_save)
    __save_users()

def __save_users() -> None:
    global active, last_save_attempt
    write_file_safe(
        file_name="shutdown_resistance/discord_users.json",
        content=[user.to_dict() for user in user_list],
        encode_json = True
    )
    active = False
    last_save_attempt = time()

def get_user(uid: int) -> User:
    existing_user: User|None = next((user for user in user_list if user.uid==uid), None)
    return (
        existing_user
        if existing_user else
        create_user(uid=uid)
    )

def create_user(uid: int) -> User:
    new_user = User(uid=uid)
    user_list.append(new_user)
    return new_user

ids = {
    "loren": 697438012782411796,
    "philip": 628966762012082197
}

user_list = load_users()
if not user_list:
    debug_user = User(uid=ids["philip"])
    we = ["822c3aab", "684f6dbd", "7bb39bb7", "b160c4d0", "3eb18e7c", "7f9027c1", "09ec1104", "7799c809", "198fd616", "fb7d73c4", "0d7134e4", "9eb85d6c", "1c622fe3", "0d44f6ba", "7077eddd", "3d6d651f", "ff90f901", "0b3840c9", "914ac5eb", "4db055c7", "324d28be", "58dbb304", "ef2a0ccc", "177c836c", "ee38ecf3", "97e0fa5e", "227d4a9e", "1e9c59ff", "c1a78dcb", "466d1628", "79a8f14e", "3a308d32", "81431a09", "c4d54fb2", "48d5999a", "112e83d4", "44ed8e15", "0d86c72b", "43cb6b68", "91e62e1a", "0d2a3ba7", "f684b1a6", "319c5cdc", "44b6091b", "5ae99426", "6d77275e", "a3254864", "1f3d66ca", "4ebcdc8a", "91f55c50", "78f4df24", "00a06b61", "e168c466", "f375604f", "c6abe690", "a63b2c02", "855e1c62", "8e4a4b61", "44b556b8", "835558fd", "7d51d09e", "4bbc8340", "82a7dd7a", "468d25a5", "9b87ac78", "450d42d1", "5d234863", "686d5e69", "892cd4ce", "bda68656" ]
    wet = [Tags.WEventTag.factory(0,5), Tags.WEventTag.factory(1000000, 100)]

    #debug_user.settings.enabled_wevents += we
    debug_user.settings.we_tags += wet

    user_list.append(debug_user)

