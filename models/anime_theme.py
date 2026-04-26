from .base import JikanObject

__all__ = ["AnimeTheme"]

class AnimeTheme(JikanObject):
    openings: list[str]
    endings: list[str]
