import datetime

from pydantic import Field

from .base import JikanObject

__all__ = ["Date", "DateProp", "Daterange"]

class Date(JikanObject):
    day: int | None = Field(None, ge=1, le=31)
    month: int | None = Field(None, ge=1, le=12)
    year: int | None


class DateProp(JikanObject):
    from_: Date = Field(Date, alias="from")
    to: Date
    # string: str | None


class Daterange(JikanObject):
    from_: datetime.date | None = Field(None, alias="from")
    to: datetime.date | None
    prop: DateProp