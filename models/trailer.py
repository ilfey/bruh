from .base import JikanObject
from .image import Image, SmallImage, MediumImage, LargeImage, MaximumImage

__all__ = ["TrailerBase", "TrailerImages", "Trailer"]

class TrailerBase(JikanObject):
    youtube_id: str | None
    url: str | None
    embed_url: str | None


class TrailerImages(Image, SmallImage, MediumImage, LargeImage, MaximumImage):
    pass


class Trailer(TrailerBase):
    images: TrailerImages
