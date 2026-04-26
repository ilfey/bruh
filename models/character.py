from .base import JikanObject
from .image import Image

__all__ = ["CharacterImages", "Character"]

class CharacterImages(JikanObject):
    jpg: Image
    webp: Image


class Character(JikanObject):
    mal_id: int
    url: str
    images: CharacterImages
    name: str
