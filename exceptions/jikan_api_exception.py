
class JikanApiException(Exception):
    def __init__(self, method: str, url: str, status: int, text: str):
        message = f"{method} {url} -> {status}\n{text}"

        super().__init__(message)