from .base import JikanObject
from .image import Image

__all__ = ["VideoEpisodeImages", "VideoEpisode"]

class VideoEpisodeImages(JikanObject):
    jpg: Image


class VideoEpisode(JikanObject):
    mal_id: int
    title: str
    episode: str
    url: str
    images: VideoEpisodeImages
