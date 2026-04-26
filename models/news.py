import datetime

from .base import JikanObject
from .image import Image

__all__ = ["NewsImages", "News"]

class NewsImages(JikanObject):
    jpg: Image


class News(JikanObject):
    mal_id: int
    url: str
    title: str
    date: datetime.datetime
    author_username: str
    author_url: str
    forum_url: str
    images: object
    comments: int
    excerpt: str
