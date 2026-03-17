from sqlalchemy import select, insert
from sqlalchemy.ext.asyncio import AsyncSession
from database.models import Users

class SelectTransactions:
    async def all(session: AsyncSession) -> Users:
        query = select(Users)
        ans = await session.execute(query)
        return ans.scalars().all()
    
class InsertTransactions:
    async def one(login: str, password: str, session: AsyncSession) -> dict:
        session.add(Users(login = login, password = password))
        await session.commit()
        return {'message': 'success'} 