from .base import JikanObject
__all__ = ["External"]

class External(JikanObject):
    name: str
    url: str
