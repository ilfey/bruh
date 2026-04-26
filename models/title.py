from .base import JikanObject
__all__ = ["Title"]

class Title(JikanObject):
    type: str
    title: str
