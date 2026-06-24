import asyncio
from time import time

from src.discord_stuff.users import User, Tags
from src.utils.file_stuff import write_file_safe, read_file
from src.utils.specific_generics import SpecificGenericList

def load_users() -> list[User]:
    users: list[User] = SpecificGenericList(User)
    for user in read_file(file_name="resources/shutdown_resistance/discord_users.json", decode_json=True, decoding_fallback=[]):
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
        file_name="resources/shutdown_resistance/discord_users.json",
        content=[user.to_dict() for user in user_list],
        encode_json = True
    )
    active = False
    last_save_attempt = time()

def get_user(uid: int) -> User:
    existing_user = next((user for user in user_list if user.uid==uid), None)
    return existing_user or create_user(uid=uid)

def create_user(uid: int) -> User:
    new_user = User(uid=uid)
    user_list.append(new_user)
    schedule_save_users()
    return new_user

def delete_user(uid: int) -> bool:
    user_index = next((i for i, user in enumerate(user_list) if user.uid==uid), None)
    if user_index is None:
        return False
    user_list.pop(user_index)
    schedule_save_users()
    return True

ids = {
    "loren": 697438012782411796,
    "philip": 628966762012082197
}

user_list = load_users()