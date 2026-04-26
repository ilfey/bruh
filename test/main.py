import asyncio
from typing import Any

import aiohttp
from pydantic import BaseModel, PrivateAttr

from enums import AnimeQueryType, AnimeQueryStatus, AnimeQueryRating, AnimeQueryOrderBy, QuerySort


class Client:
    def __init__(self):
        self._session = aiohttp.ClientSession(base_url="https://api.jikan.moe/v4/")

    async def __call__(self, method):
        return async self._session.
        print(type(method))


class ContextManager(BaseModel):
    _client: Client | None = PrivateAttr()

    def model_post_init(self, context: Any) -> None:
        self._client = context.get("client") if context else None

    def as_(self, client: Client):
        self._client = client

        return self


class Method[Response](ContextManager, BaseModel):
    async def emit(self, client: Client) -> Response:
        return await client(self)

    def __await__(self):
        if not self._client:
            raise RuntimeError("zxc")

        return self.emit(self._client)

class Search(Method[Any]):

    __endpoint__ = "/v4/search"

    unapproved: bool | None = None
    page: int | None = None
    limit: int | None = None
    q: str | None = None
    type_: AnimeQueryType | None = None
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


async def main():
    client = Client()

    try:
        res = await client(Search())

    finally:
        await client._session.close()

if __name__ == "__main__":
    asyncio.run(main())