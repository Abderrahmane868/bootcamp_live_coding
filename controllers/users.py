from schemas import UserCreate, UserLogin
from config.hash import hash, verify
from models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from fastapi import HTTPException, Response
from datetime import datetime, UTC, timedelta
import jwt
from config.settings import settings


async def signup(user: UserCreate, db: AsyncSession, response: Response):
    new_user = User(username=user.username, password=hash(user.password))
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    data = {"sub": str(new_user.id), "exp": datetime.now(UTC) + timedelta(minutes=60)}
    encoded_data = jwt.encode(
        payload=data,
        key=settings.secret_key.get_secret_value(),
        algorithm=settings.algorithm,
    )
    response.set_cookie(
        key="token",
        value=encoded_data,
        expires=datetime.now(UTC) + timedelta(minutes=60),
        secure=True if settings.env == "prod" else False,
        httponly=True,
        samesite="none" if settings.env == "prod" else "lax",
    )

    return new_user


async def login(user: UserLogin, db: AsyncSession, response:Response):
    db_user = await db.execute(
        select(User).where(func.lower(User.username) == user.username.lower())
    )
    db_user = db_user.scalars().first()
    if db_user is None:
        raise HTTPException(status_code=401, detail="wrong credentials")
    if not verify(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="wrong credentials")
    data = {"sub": str(db_user.id), "exp": datetime.now(UTC) + timedelta(minutes=60)}
    encoded_data = jwt.encode(
        payload=data,
        key=settings.secret_key.get_secret_value(),
        algorithm=settings.algorithm,
    )
    response.set_cookie(
        key="token",
        value=encoded_data,
        expires=datetime.now(UTC) + timedelta(minutes=60),
        secure=True if settings.env == "prod" else False,
        httponly=True,
        samesite="none" if settings.env == "prod" else "lax",
    )
    return db_user


def get_info(user:User) : 
  return user