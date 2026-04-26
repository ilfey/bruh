from .score import Score
from .base import JikanObject

__all__ = ["AnimeStatistics"]

class AnimeStatistics(JikanObject):
    watching: int
    completed: int
    on_hold: int
    dropped: int
    plan_to_watch: int
    total: int
    scores: list[Score]
