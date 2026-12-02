from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict

class LoanResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    loan_id: int
    customer_id: int
    loan_type: str
    loan_amount: Decimal
    outstanding_balance: Decimal
