from typing import Annotated

from pydantic import BaseModel, StringConstraints

TrimmedNonEmptyText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1)
]


class PostResponse(BaseModel):
    userId: int
    id: int
    title: TrimmedNonEmptyText
    body: str
