from .base import JikanObject
from .image import Image

__all__ = ["AnimePictureImages", "AnimePicture"]

class AnimePictureImages(JikanObject):
    jpg: Image


class AnimePicture(JikanObject):
    images: AnimePictureImages
