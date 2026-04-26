from pydantic import BaseModel, ConfigDict

from client.context_controller import ContextController


class JikanObject(ContextController, BaseModel):
    model_config = ConfigDict(
        use_enum_values=True,
        frozen=True,
        validate_assignment=True,
    )

class DataResponse[Data](JikanObject):
    data: Data

class ListResponse[Item](JikanObject):
    data: list[Item]


class StaticPagination(JikanObject):
    last_visible_page: int
    has_next_page: bool


class StaticListResponse[Data](JikanObject):
    data: list[Data]
    pagination: StaticPagination


class Item(JikanObject):
    count: int
    total: int
    per_page: int


class DynamicPagination(StaticPagination):
    items: Item


class DynamicListResponse[Data](JikanObject):
    data: list[Data]
    pagination: DynamicPagination

    def __iter__(self):
        return iter(self.data)

    def __getitem__(self, item: int):
        return self.data[item]

    def __len__(self):
        return len(self.data)
