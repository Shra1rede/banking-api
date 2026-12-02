from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.loan import Loan

class LoanRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get(self, record_id: int):
        return await self.db.get(Loan, record_id)

    async def list_by_parent(self, parent_id: int):
        return list(await self.db.scalars(select(Loan).where(Loan.customer_id == parent_id).order_by(Loan.loan_id)))
