from .base import JikanObject

__all__ = ["Image", "SmallImage", "MediumImage", "LargeImage", "MaximumImage"]


class Image(JikanObject):
    image_url: str | None


class SmallImage(JikanObject):
    small_image_url: str | None


class MediumImage(JikanObject):
    medium_image_url: str | None


class LargeImage(JikanObject):
    large_image_url: str | None


class MaximumImage(JikanObject):
    maximum_image_url: str | None
