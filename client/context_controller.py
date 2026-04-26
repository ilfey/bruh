from typing import Any

from pydantic import BaseModel, PrivateAttr

from .client import Client


class ContextController(BaseModel):
    _client: Client | None = PrivateAttr()

    def model_post_init(self, context: Any, /) -> None:
        self._client = context.get("client") if context else None

    def as_(self, client: Client):
        self._client = client

        return self