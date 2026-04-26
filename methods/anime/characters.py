from methods.base import JikanMethod
from models import AnimeCharacter
from models.base import ListResponse


class Characters(JikanMethod):
    __returning__ = ListResponse[AnimeCharacter]

    mal_id: int

    def __endpoint__(self):
        return f"/v4/anime/{self.mal_id}/characters"
