from .base import JikanObject

__all__ = ["RelationEntry", "Relation"]

class RelationEntry(JikanObject):
    mal_id: int
    type: str
    name: str
    url: str


class Relation(JikanObject):
    relation: str
    entry: list[RelationEntry]
