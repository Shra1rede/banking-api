from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.config.database import engine
from sqlalchemy.exc import SQLAlchemyError
from app.controllers import customer_controller, loan_controller, payment_controller
from app.exceptions.exception_handler import NotFoundError, not_found_handler, database_error_handler

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        await engine.dispose()

app = FastAPI(title="Banking API", version="1.1.0", lifespan=lifespan)
for controller in (customer_controller, loan_controller, payment_controller):
    app.include_router(controller.router)
app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(SQLAlchemyError, database_error_handler)

@app.get("/health")
async def health():
    return {"service": "banking-api", "status": "UP"}
