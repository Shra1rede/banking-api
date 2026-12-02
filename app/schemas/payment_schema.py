from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict

class PaymentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    payment_id: int
    loan_id: int
    next_due_date: date
    payment_amount: Decimal
    payment_status: str
