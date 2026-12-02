from app.repositories.customer_repository import CustomerRepository
from app.exceptions.exception_handler import NotFoundError

class CustomerService:
    def __init__(self, db):
        self.db = db
        self.repository = CustomerRepository(db)

    async def get(self, record_id: int):
        result = await self.repository.get(record_id)
        if result is None:
            raise NotFoundError("Customer not found")
        return result
