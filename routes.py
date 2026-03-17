from fastapi import APIRouter, Depends
from typing import Annotated
from database.database import sessions, db_init
from sqlalchemy.ext.asyncio import AsyncSession
from database.crud import InsertTransactions, SelectTransactions
import schemas as shms
auth_router = APIRouter()

session = Annotated[AsyncSession, Depends(sessions)]

@auth_router.get('/init')
async def init_db(session:session):
    await db_init()

@auth_router.post('/users')
async def add_user(user: shms.UserSchema, session: session):
    return await InsertTransactions.one(login = user.login, password = user.password, session = session)

@auth_router.get('/users')
async def get_users(session: session):
    return await SelectTransactions.all(session = session)