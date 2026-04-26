from .base import JikanObject
from .character import Character

__all__ = ["MangaCharacter"]

class MangaCharacter(JikanObject):
    character: Character
    role: str
