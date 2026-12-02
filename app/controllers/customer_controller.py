from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.database import get_db
from app.services.customer_service import CustomerService
from app.schemas.customer_schema import CustomerResponse

router = APIRouter(prefix="/api/v1", tags=["Customer"])

@router.get("/customers/{customer_id}", response_model=CustomerResponse)
async def get_customer(customer_id: int, db: AsyncSession = Depends(get_db)):
    return await CustomerService(db).get(customer_id)
