from .base import JikanObject

__all__ = ["MalUrl"]

class MalUrl(JikanObject):
    mal_id: int
    type: str
    name: str
    url: str