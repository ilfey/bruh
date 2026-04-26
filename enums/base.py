from enum import Enum


class JikanEnum(Enum):
    def __str__(self):
        return self.value
