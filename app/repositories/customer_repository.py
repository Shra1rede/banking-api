from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.customer import Customer

class CustomerRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get(self, record_id: int):
        return await self.db.get(Customer, record_id)
