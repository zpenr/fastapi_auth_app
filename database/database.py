from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from config import settings
from typing import AsyncGenerator

engine = create_async_engine(settings.URL_DATABASE)

new_session = async_sessionmaker(engine)

async def sessions() -> AsyncGenerator[AsyncSession, None]:
    async with new_session() as session:
        yield session


class Base(DeclarativeBase):
    pass

async def db_init() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)