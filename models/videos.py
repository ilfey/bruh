from .episode import Episode
from .base import JikanObject
from .trailer import Trailer

__all__ = ["PromoVideo", "MusicVideoMeta", "MusicVideo", "Videos"]

class PromoVideo(JikanObject):
    title: str
    trailer: Trailer


class MusicVideoMeta(JikanObject):
    title: str | None
    author: str | None


class MusicVideo(JikanObject):
    title: str
    video: Trailer
    meta: MusicVideoMeta


class Videos(JikanObject):
    promo: list[PromoVideo]
    episodes: list[Episode]
    music_videos: list[MusicVideo]
