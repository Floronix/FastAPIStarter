from typing import Optional
from sqlmodel import Field, SQLModel


class Game(SQLModel, table=True):
    game_id: Optional[int] = Field(default=None, primary_key=True)
    title: str