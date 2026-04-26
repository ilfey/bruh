import datetime

from .user_meta import UserMeta
from .base import JikanObject

__all__ = ["AnimeUserUpdate"]

class AnimeUserUpdate(JikanObject):
    user: UserMeta
    score: int | None
    status: str
    episodes_seen: int | None
    episodes_total: int | None
    date: datetime.datetime
