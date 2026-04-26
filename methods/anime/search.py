from enums import AnimeQueryType, AnimeQueryStatus, AnimeQueryRating, AnimeQueryOrderBy, QuerySort
from methods.base import JikanMethod
from models import Anime
from models.base import DynamicListResponse


class Search(JikanMethod):
    __endpoint__ = "/v4/anime"
    __returning__ = DynamicListResponse[Anime]

    unapproved: bool | None = None
    page: int | None = None
    limit: int | None = None
    q: str | None = None
    type: AnimeQueryType | None = None
    score: float | None = None
    min_score: float | None = None
    max_score: float | None = None
    status: AnimeQueryStatus | None = None
    rating: AnimeQueryRating | None = None
    sfw: bool | None = None
    genres: str | None = None
    genres_exclude: str | None = None
    order_by: AnimeQueryOrderBy | None = None
    sort: QuerySort | None = None
    letter: str | None = None
    producers: str | None = None
    start_date: str | None = None
    end_date: str | None = None

