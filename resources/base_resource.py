from client import Client


class BaseResource:
    def __init__(self, client: Client):
        self._client: Client = client