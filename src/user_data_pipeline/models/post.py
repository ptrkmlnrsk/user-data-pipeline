from pydantic import BaseModel


class PostResponse(BaseModel):
    user_id: int
    id: int
    title: str
    body: str
