from .base import JikanObject
from .manga_character import MangaCharacter
from .people import People

__all__ = ["VoiceActor", "AnimeCharacter"]

class VoiceActor(JikanObject):
    person: People
    language: str


class AnimeCharacter(MangaCharacter):
    voice_actors: list[VoiceActor]
