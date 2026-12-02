from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict

class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    customer_id: int
    customer_name: str
    email: str
    status: str
