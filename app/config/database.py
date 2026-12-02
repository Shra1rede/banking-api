from sqlalchemy import URL
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from collections.abc import AsyncIterator
from app.config.settings import settings

class Base(DeclarativeBase):
    pass

engine = create_async_engine(URL.create("mysql+asyncmy", username=settings.DB_USERNAME,
    password=settings.DB_PASSWORD, host=settings.DB_HOST, port=settings.DB_PORT,
    database=settings.DB_NAME), pool_pre_ping=True)
SessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)

async def get_db() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session
