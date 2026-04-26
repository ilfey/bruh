
import asyncio

from aiohttp import ClientSession, ClientError

from client.session.base import BaseSession


class AiohttpSession(BaseSession):
    def __init__(self, base_url: str, **kwargs):
        super().__init__(**kwargs)

        self._base_url = base_url
        self._session: ClientSession | None = None

    async def create_session(self):
        if self._session is None or self._session.closed:
            self._session = ClientSession(base_url=self._base_url)

        return self._session

    async def close(self) -> None:
        if self._session is not None and self._session.closed:
            await self._session.close()

            await asyncio.sleep(0.25)

    async def make_request(
            self,
            client,
            method,
            timeout: int | None = None
    ):
        session = await self.create_session()

        try:
            endpoint = method.__endpoint__ if isinstance(method.__endpoint__, str) else method.__endpoint__()

            async with session.get(
                url = endpoint,
                params=self.query_dict(**method.__dict__),
                timeout = self.timeout if timeout is None else timeout,
            ) as resp:
                raw_result = await resp.text()
        except asyncio.TimeoutError as e:
            raise RuntimeError("timeout") from e
        except ClientError as e:
            raise RuntimeError("client error") from e

        response = self.check_response(
            client=client,
            method=method,
            status_code=resp.status,
            content=raw_result
        )

        return response