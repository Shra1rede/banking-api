from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.database import get_db
from app.services.payment_service import PaymentService
from app.schemas.payment_schema import PaymentResponse

router = APIRouter(prefix="/api/v1", tags=["Payment"])

@router.get("/loans/{loan_id}/payments", response_model=list[PaymentResponse])
async def list_payments(loan_id: int, db: AsyncSession = Depends(get_db)):
    return await PaymentService(db).list_by_parent(loan_id)
