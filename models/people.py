from .base import JikanObject
from .image import Image

__all__ = ["PeopleImages", "People"]

class PeopleImages(JikanObject):
    jpg: Image


class People(JikanObject):
    mal_id: int
    url: str
    images: PeopleImages
    name: str
