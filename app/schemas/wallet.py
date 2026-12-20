from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.user import StrictEmail

class TransferRequest(BaseModel):
    to_email: StrictEmail
    amount: Decimal = Field(..., gt=0, max_digits=12, decimal_places=2)

class DepositRequest(BaseModel):
    user_email: StrictEmail
    amount: Decimal = Field(..., gt=0, max_digits=12, decimal_places=2)

class TransactionRead(BaseModel):
    id: int
    sender_id: int | None
    receiver_id: int
    amount: Decimal
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
