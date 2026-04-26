from client import Client
from resources.anime import Anime


class API(Client):
    def __init__(self):
        super().__init__()

        self.anime = Anime(self)