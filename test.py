import dataclasses


from enum import Enum


from typing import TypeVar, Any


from pydantic import BaseModel


M = TypeVar("M", bound="MethodMeta")


class MethodMeta(type):
    def __new__(
        mcs: type[M], name: str, bases: tuple[type, ...], namespace: dict[str, Any]
    ) -> M:

        if not bases:
            return super().__new__(mcs, name, bases, namespace)

        # Coordinate get_* and __*__ methods for url, view, and query

        for attr in ("url", "view"):
            prop = f"__{attr}__"
            getter = f"get_{attr}"

            if prop in namespace:
                value = namespace[prop]

                if isinstance(value, (str, type, list)):
                    namespace[getter] = lambda _: value
                else:
                    namespace[getter] = value

        new_class = super().__new__(mcs, name, bases, namespace)

        if namespace.get("__annotations__"):
            new_class = dataclasses.dataclass(new_class, repr=True, eq=True)

        return new_class


    def zxc(self):
        pass

class Method(metaclass=MethodMeta):
    pass


class Model(BaseModel):
    mal_id: int


class Filter(Enum):
    ALL = "all"
    ANIME = "anime"
    MANGA = "manga"


class AnimeEpisodes(Method):
    __view__ = Model
    __query__ = ["page"]

    mal_id: int
    query: 
    
    page: int | None = None

    def get_url(self) -> str:
        return f"anime/{self.mal_id}/episodes"


def main():
    search = AnimeEpisodes(mal_id=1, page=2)

    print("--- Jikan API Method (Clear Separation) ---")

    print(f"Object: {search}")

    print(f"Path (from get_url): {search.__url__}")


if __name__ == "__main__":
    main()
