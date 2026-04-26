from enums import Season, Type, Status, Rating
from .anime_meta import AnimeMeta
from .broadcast import Broadcast
from .daterange import Daterange
from .mal_url import MalUrl
from .title import Title
from .trailer import TrailerBase

__all__ = ["Anime"]


class Anime(AnimeMeta):
    trailer: TrailerBase | None
    approved: bool | None
    titles: list[Title]
    title_english: str | None
    title_japanese: str | None
    title_synonyms: list[str]
    type: Type | None
    source: str | None
    episodes: int | None
    status: Status | None
    airing: bool | None
    aired: Daterange | None
    duration: str | None
    rating: Rating | None
    score: float | None
    scored_by: int | None
    rank: int | None
    popularity: int | None
    members: int | None
    favorites: int | None
    synopsis: str | None
    background: str | None
    season: Season | None
    year: int | None
    broadcast: Broadcast | None
    producers: list[MalUrl]
    licensors: list[MalUrl]
    studios: list[MalUrl]
    genres: list[MalUrl]
    explicit_genres: list[MalUrl]
    themes: list[MalUrl]
    demographics: list[MalUrl]
