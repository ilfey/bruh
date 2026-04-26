import datetime

from .user_meta import UserMeta
from .base import JikanObject

__all__ = ["Reactions", "Review"]

class Reactions(JikanObject):
    overall: int
    nice: int
    love_it: int
    funny: int
    confusing: int
    informative: int
    well_written: int
    creative: int


class Review(JikanObject):
    user: UserMeta
    mal_id: int
    url: str
    type: str
    reactions: Reactions
    date: datetime.datetime
    review: str
    score: int
    tags: list[str]
    is_spoiler: bool
    is_preliminary: bool
    episodes_watched: int | None
