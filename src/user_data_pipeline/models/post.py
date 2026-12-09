from pydantic import BaseModel, Field


class PostResponse(BaseModel):
    id: int = Field(strict=True)
    # strict tu nie potrzebny bo moze automatycznie przekonwertować
    title: str
    body: str
