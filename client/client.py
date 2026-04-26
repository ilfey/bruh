from client.session.aiohttp import AiohttpSession
from client.session.base import BaseSession


class Client:
    def __init__(
            self,
            session: BaseSession | None = None
    ):
        if session is None:
            session = AiohttpSession("https://api.jikan.moe/v4/")

        self.session = session

    async def __call__(self, method, request_timeout: int | None = None):
        return await self.session(self, method, timeout=request_timeout)

    async def __aenter__(self):
        return self

    async def __aexit__(
            self,
            exc_type,
            exc_value,
            traceback,
    ):
        await self.session.close()

    # async def request(self, url: str, query: dict[str, str] | None = None):
    #     if self._session.closed:
    #         return None
    #
    #     response = await self._session.get(url, params=query)
    #
    #     try:
    #         if not response.ok:
    #             raise JikanApiException(
    #                 method=response.method,
    #                 url=repr(response.request_info.real_url),
    #                 status=response.status,
    #                 text=await response.text(),
    #             )
    #
    #         try:
    #             return await response.json()
    #         except aiohttp.ContentTypeError:
    #             raise Exception("zxc") # TODO
    #     finally:
    #         response.release()
