from datetime import datetime
from decimal import Decimal

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.db.models import Transaction, User


async def transfer_funds(
    db: AsyncSession,
    sender_id: int,
    to_email: str,
    amount: Decimal,
) -> Transaction:
    # идет перевод от одного пользователя к другому:
    # получаем пользователя который получает:
    stmt1 = select(User).where(User.email == to_email)
    receiver = (await db.execute(stmt1)).scalar_one_or_none()
    if receiver is None:
        raise HTTPException(404, "Recipient not found")
    if receiver.id == sender_id:
        raise HTTPException(400,
        "Cannot transfer to yourself")
    stmt = select(User).where(User.id.in_([sender_id, receiver.id])).order_by(User.id).with_for_update()
    users_by_id = {u.id: u for u in (await db.execute(stmt)).scalars().all()}
    sender, receiver = users_by_id[sender_id], users_by_id[receiver.id]
    if sender.balance < amount:
        raise HTTPException(400, "Insufficient funds")

    sender.balance -= amount
    receiver.balance += amount
    new_trans = Transaction(sender_id=sender.id, receiver_id=receiver.id, amount=amount)
    db.add(new_trans)
    await db.commit()
    await db.refresh(new_trans)
    return new_trans









    # 1. Найди получателя: select(User).where(User.email == to_email). Если None -> 404 "Recipient not found"
    # 2. Проверь: if receiver.id == sender_id -> 400 "Cannot transfer to yourself"
    # 3. Заблокируй ОБЕ строки в строгом порядке по id (защита от Deadlock):
    #    stmt = select(User).where(User.id.in_([sender_id, receiver.id])).order_by(User.id).with_for_update()
    #    users_by_id = {u.id: u for u in (await db.execute(stmt)).scalars().all()}
    #    sender, receiver = users_by_id[sender_id], users_by_id[receiver.id]
    # 4. Проверь баланс: if sender.balance < amount -> 400 "Insufficient funds"
    # 5. Обнови sender.balance -= amount, receiver.balance += amount, создай Transaction, db.add(tx), await db.commit(), await db.refresh(tx), return tx


async def deposit_funds(db: AsyncSession, user_email: str, amount: Decimal) -> User:
    stmt = select(User).where(User.email == user_email).with_for_update()
    user = (await db.execute(stmt)).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.balance += amount
    tx = Transaction(sender_id=None, receiver_id=user.id, amount=amount)
    db.add(tx)
    await db.commit()
    await db.refresh(user)
    return user
