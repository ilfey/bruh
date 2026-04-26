from .base import JikanObject
from .people import People

__all__ = ["AnimeStaff"]

class AnimeStaff(JikanObject):
    person: People
    positions: list[str]
