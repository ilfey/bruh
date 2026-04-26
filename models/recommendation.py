from .base import JikanObject
from .image import Image, SmallImage, LargeImage
__all__ = ["RecommendationImage", "RecommendationEntry", "Recommendation"]
class RecommendationImage(Image, SmallImage, LargeImage):
    pass


class RecommendationImages(JikanObject):
    jpg: RecommendationImage
    webp: RecommendationImage


class RecommendationEntry(JikanObject):
    mal_id: int
    url: str
    images: RecommendationImages
    title: str


class Recommendation(JikanObject):
    entry: RecommendationEntry
