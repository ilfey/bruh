from .base import JikanObject
from .image import Image

__all__ = ["UserImages", "UserMeta"]

class UserImages(JikanObject):
    jpg: Image
    webp: Image


class UserMeta(JikanObject):
    username: str
    url: str
    images: UserImages
