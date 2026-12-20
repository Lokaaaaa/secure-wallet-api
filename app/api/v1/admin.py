from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import require_admin
from app.db.database import get_db
from app.db.models import User
from app.schemas.user import UserRead
from app.schemas.wallet import DepositRequest
from app.services.wallet_handle import deposit_funds

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/deposit", response_model=UserRead)
async def deposit(
    deposit_in: DepositRequest,
    admin: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> User:
    return await deposit_funds(db, deposit_in.user_email, deposit_in.amount)
