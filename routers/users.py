from fastapi import APIRouter, Depends, Response
from config.db import get_db
from schemas import UserResponse, UserCreate, UserLogin
from controllers import users
from dependencies.auth import check_auth

router = APIRouter()


@router.post("/signup", status_code=201, response_model=UserResponse)
async def signup(user: UserCreate, response: Response, db=Depends(get_db)):
    return await users.signup(user, db, response)


@router.post("/login", response_model=UserResponse)
async def login(user: UserLogin, response: Response, db=Depends(get_db)):
    return await users.login(user, db, response)


@router.get("/me", response_model=UserResponse)
def get_info(user=Depends(check_auth)):
    return users.get_info(user)

