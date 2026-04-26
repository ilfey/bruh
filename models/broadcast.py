from .base import JikanObject

__all__ = ["Broadcast"]

class Broadcast(JikanObject):
    day: str | None
    time: str | None
    timezone: str | None
    string: str | None
