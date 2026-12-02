import asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.pool import StaticPool
from app.main import app
from app.config.database import Base, get_db
from app.models.customer import Customer
from app.models.loan import Loan
from app.models.payment import Payment
from datetime import date

def test_endpoints():
    asyncio.run(check_endpoints())

async def check_endpoints():
    engine = create_async_engine("sqlite+aiosqlite://", poolclass=StaticPool)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with AsyncSession(engine, expire_on_commit=False) as db:
        db.add(Customer(customer_id=1001, customer_name="Demo", email="demo@example.test", status="ACTIVE"))
        db.add(Loan(loan_id=501, customer_id=1001, loan_type="Personal", loan_amount=30000, outstanding_balance=25000))
        db.add(Payment(payment_id=901, loan_id=501, next_due_date=date(2026,12,15), payment_amount=850, payment_status="PENDING"))
        await db.commit()
    async def override():
        async with AsyncSession(engine, expire_on_commit=False) as db:
            yield db
    app.dependency_overrides[get_db] = override
    try:
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            assert (await client.get("/health")).status_code == 200
            assert (await client.get("/api/v1/customers/1001")).json()["customer_name"] == "Demo"
            assert (await client.get("/api/v1/customers/1001/loans")).json()[0]["loan_id"] == 501
            assert (await client.get("/api/v1/loans/501")).status_code == 200
            assert (await client.get("/api/v1/loans/501/payments")).json()[0]["payment_id"] == 901
            assert (await client.get("/api/v1/customers/9999")).status_code == 404
    finally:
        app.dependency_overrides.clear()
        await engine.dispose()
