from abc import ABC, abstractmethod

from pydantic import BaseModel, ConfigDict

from client.context_controller import ContextController


class JikanMethod(ContextController, BaseModel, ABC):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
        arbitrary_types_allowed=True,
    )

    @property
    @abstractmethod
    def __endpoint__(self) -> str:
        pass

    async def emit(self, client):
        return await client(self)

    def __await__(self):
        if self._client is None:
            raise RuntimeError(
                "This method is not mounted to a any bot instance, please call it explicilty "
                "with bot instance `await bot(method)`\n"
                "or mount method to a bot instance `method.as_(bot)` "
                "and then call it `await method`"
            )

        return self.emit(self._client).__await__()
