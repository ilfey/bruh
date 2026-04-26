from methods.base import JikanMethod


class ById(JikanMethod):

    # __returning__:

    mal_id: int

    def __endpoint__(self) -> str:
        return f"/v4/anime/{self.mal_id}"
