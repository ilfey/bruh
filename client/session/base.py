import abc
import json
from http import HTTPStatus

from typing import Callable, Any

from pydantic import ValidationError


def _convert_dictionary_value(dict_value, data_dict: bool = False):
    if isinstance(dict_value, bool):
        return str(int(dict_value))
    elif isinstance(dict_value, int):
        return str(dict_value)
    elif isinstance(dict_value, (list, tuple)):
        if data_dict:
            return dict_value

        return ','.join([str(x) for x in dict_value])
    elif isinstance(dict_value, bytes):
        return dict_value
    else:
        # If something else passed, trying to convert to string
        return str(dict_value)


class BaseSession(abc.ABC):
    def __init__(
            self,
            json_loads: Callable[..., Any] = json.loads,
            json_dumps: Callable[..., str] = json.dumps,
            timeout: float = 60
    ):
        self.json_loads = json_loads
        self.json_dumps = json_dumps
        self.timeout = timeout

    def check_response[View](
            self,
            client,
            method,
            status_code: int,
            content: str,
    ) -> View:
        try:
            json_data = self.json_loads(content)
        except Exception as e:  # noqa: BLE001
            # Handled error type can't be classified as specific error
            # in due to decoder can be customized and raise any exception

            # msg = "Failed to decode object"
            # raise ClientDecodeError(msg, e, content) from e

            raise RuntimeError("decode error")

        try:
            response_type = method.__returning__

            response = response_type.model_validate(json_data, context={"client": client})
        except ValidationError as e:
            # msg = "Failed to deserialize object"
            # raise ClientDecodeError(msg, e, json_data) from e

            raise RuntimeError("deserialize object")

        if HTTPStatus.OK <= status_code <= HTTPStatus.IM_USED:
            return response

        return None

    @abc.abstractmethod
    async def close(self) -> None:
        """
        Close session
        """

    @abc.abstractmethod
    async def make_request[View](
            self,
            client,
            method,
            timeout: int | None = None
    ) -> View:
        """
        Make request to Jikan API

        :param client:
        :param method:
        :param timeout:
        :return:
        """

    def query_dict(self, **params_data):
        query_dict = {}

        for key, data in params_data.items():
            if data is None:
                continue
            query_dict.update({key: _convert_dictionary_value(data)})

        return query_dict

    async def __call__[View](
            self,
            client,
            method,
            timeout: int | None = None
    ) -> View:
        return await self.make_request(client, method, timeout)

    async def __aenter__(self):
        return self

    async def __aexit__(
            self,
            exc_type,
            exc_val,
            exc_tb
    ):
        await self.close()
