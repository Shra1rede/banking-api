from app.repositories.loan_repository import LoanRepository
from app.exceptions.exception_handler import NotFoundError
from app.services.customer_service import CustomerService

class LoanService:
    def __init__(self, db):
        self.db = db
        self.repository = LoanRepository(db)

    async def get(self, record_id: int):
        result = await self.repository.get(record_id)
        if result is None:
            raise NotFoundError("Loan not found")
        return result

    async def list_by_parent(self, parent_id: int):
        await CustomerService(self.db).get(parent_id)
        return await self.repository.list_by_parent(parent_id)
