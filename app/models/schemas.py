from pydantic import BaseModel


class UserInput(BaseModel):
    username: str
    location: str
    user_id: int

class QueryInput(BaseModel):
    query: str
    user_id: int
