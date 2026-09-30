from typing import Optional
from datetime import date
from sqlmodel import Field, SQLModel


class Rental(SQLModel, table=True):
    rental_id: Optional[int] = Field(default=None, primary_key=True)
    listing_id: int = Field(foreign_key="listing.listing_id")
    renter_id: int = Field(foreign_key="user.id")
    rental_date: date
    return_date: Optional[date] = None