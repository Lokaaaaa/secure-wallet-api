from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import Transaction, User
from app.schemas.user import UserRead
from app.schemas.wallet import TransactionRead, TransferRequest
from app.services.wallet_handle import transfer_funds

router = APIRouter(prefix="/wallet", tags=["Wallet"])


@router.get("/me", response_model=UserRead, status_code=status.HTTP_200_OK)
async def get_profile(current_user: User = Depends(get_current_user)) -> User:
    return current_user


@router.post("/transfer", response_model=TransactionRead, status_code=status.HTTP_200_OK)
async def send_balance(
    transfer_in: TransferRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Transaction:
    return await transfer_funds(
        db=db,
        sender_id=current_user.id,
        to_email=transfer_in.to_email,
        amount=transfer_in.amount,
    )
