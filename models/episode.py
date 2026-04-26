import datetime

from pydantic import Field

from .base import JikanObject

__all__ = ["Episode"]

class Episode(JikanObject):
    mal_id: int
    url: str | None
    title: str
    title_japanese: str | None = Field(None)
    title_romanji: str | None = Field(None)
    aired: datetime.date | None = Field(None)
    score: float | None = Field(None)
    filler: bool | None = Field(None)
    recap: bool | None = Field(None)
    forum_url: str | None = Field(None)
