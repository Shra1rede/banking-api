from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.database import get_db
from app.services.loan_service import LoanService
from app.schemas.loan_schema import LoanResponse

router = APIRouter(prefix="/api/v1", tags=["Loan"])

@router.get("/loans/{loan_id}", response_model=LoanResponse)
async def get_loan(loan_id: int, db: AsyncSession = Depends(get_db)):
    return await LoanService(db).get(loan_id)

@router.get("/customers/{customer_id}/loans", response_model=list[LoanResponse])
async def list_loans(customer_id: int, db: AsyncSession = Depends(get_db)):
    return await LoanService(db).list_by_parent(customer_id)
