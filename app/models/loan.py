from datetime import date
from decimal import Decimal
from sqlalchemy import Integer, String, Numeric, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.config.database import Base

class Loan(Base):
    __tablename__ = "loan"
    loan_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(Integer, ForeignKey("customer.customer_id"))
    loan_type: Mapped[str] = mapped_column(String(30))
    loan_amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    outstanding_balance: Mapped[Decimal] = mapped_column(Numeric(12, 2))
