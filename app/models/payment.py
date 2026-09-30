from typing import Optional
from datetime import date
from sqlmodel import Field, SQLModel


class Payment(SQLModel, table=True):
    payment_id: Optional[int] = Field(default=None, primary_key=True)
    rental_id: int = Field(foreign_key="rental.rental_id")
    customer_id: int = Field(foreign_key="user.id")
    payment_date: date
    amount: float