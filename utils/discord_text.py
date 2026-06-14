from datetime import datetime


def to_discord_timestamp(dt: datetime):
    return f"<t:{round(dt.timestamp())}:f>"