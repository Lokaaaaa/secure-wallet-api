from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.db.models import User
from app.services.auth_handle import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db) ) -> User:

    decoded_val = decode_access_token(token)
    if decoded_val is None:
        raise HTTPException(401, "Unauthorized")
    stmt = select(User).where(User.id == decoded_val)
    user = (await db.execute(stmt)).scalar_one_or_none()
    if user is None:
        raise HTTPException(401, "Unauthorized")
    return user

def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "admin":
        raise HTTPException(403, "Forbidden")
    else:
        return current_user
