import datetime

from .base import JikanObject
__all__ = ["Comment", "Forum"]

class Comment(JikanObject):
    url: str
    author_username: str
    author_url: str
    date: datetime.date


class Forum(JikanObject):
    mal_id: int
    url: str
    title: str
    date: datetime.datetime
    author_username: str
    author_url: str
    comments: int
    # last_comment: Comment
