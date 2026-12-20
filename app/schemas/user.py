from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

StrictEmail = Annotated[
    str,
    Field(
        min_length=5,
        max_length=254,
        pattern=r"^[a-zA-Z0-9._%+-]+@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,63}$",
    ),
]



class UserCreate(BaseModel):
    email: StrictEmail
    password: str = Field(..., min_length=6, max_length=100)


class UserRead(BaseModel):
    id: int
    email: StrictEmail
    role: str
    balance: Decimal
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
