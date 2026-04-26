from .base import JikanObject

__all__ = ["Score"]

class Score(JikanObject):
    score: int
    votes: int
    percentage: float
