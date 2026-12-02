from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.payment import Payment

class PaymentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get(self, record_id: int):
        return await self.db.get(Payment, record_id)

    async def list_by_parent(self, parent_id: int):
        return list(await self.db.scalars(select(Payment).where(Payment.loan_id == parent_id).order_by(Payment.payment_id)))
