from models import DynamicListResponse, Anime as AnimeModel, ListResponse
from enums import AnimeQueryOrderBy, AnimeQueryRating, AnimeQueryStatus, AnimeQueryType, QuerySort, BaseResource
from utils import Utils


class Anime(BaseResource):
    async def search(
            self,
            unapproved: bool | None = None,
            page: int | None = None,
            limit: int | None = None,
            q: str | None = None,
            type_: AnimeQueryType | None = None,
            score: float | None = None,
            min_score: float | None = None,
            max_score: float | None = None,
            status: AnimeQueryStatus | None = None,
            rating: AnimeQueryRating | None = None,
            sfw: bool | None = None,
            genres: str | None = None,
            genres_exclude: str | None = None,
            order_by: AnimeQueryOrderBy | None = None,
            sort: QuerySort | None = None,
            letter: str | None = None,
            producers: str | None = None,
            start_date: str | None = None,
            end_date: str | None = None,
    ):
        query_dict = Utils.query_dict(
            unapproved=unapproved,
            page=page,
            limit=limit,
            q=q,
            type=type_,
            score=score,
            min_score=min_score,
            max_score=max_score,
            status=status,
            rating=rating,
            sfw=sfw,
            genres=genres,
            genres_exclude=genres_exclude,
            order_by=order_by,
            sort=sort,
            letter=letter,
            producers=producers,
            start_date=start_date,
            end_date=end_date,
        )
        return Utils.validate(
            await self._client.request("/v4/anime", query_dict),
            DynamicListResponse[AnimeModel],
            {"client": self._client}
        )
