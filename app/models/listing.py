from typing import Optional
from sqlmodel import Field, SQLModel


class Listing(SQLModel, table=True):
    listing_id: Optional[int] = Field(default=None, primary_key=True)
    game_id: int = Field(foreign_key="game.game_id")
    owner_id: int = Field(foreign_key="user.id")
    condition: str
    availability: str
    price: float