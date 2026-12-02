from app.repositories.payment_repository import PaymentRepository
from app.exceptions.exception_handler import NotFoundError
from app.services.loan_service import LoanService

class PaymentService:
    def __init__(self, db):
        self.db = db
        self.repository = PaymentRepository(db)

    async def get(self, record_id: int):
        result = await self.repository.get(record_id)
        if result is None:
            raise NotFoundError("Payment not found")
        return result

    async def list_by_parent(self, parent_id: int):
        await LoanService(self.db).get(parent_id)
        return await self.repository.list_by_parent(parent_id)
