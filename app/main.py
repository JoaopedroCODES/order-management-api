from fastapi import FastAPI # type: ignore
from app.api.auth_routes import auth_router
from app.api.order_routes import order_router
from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

app = FastAPI(
    title="Order Management API",
    description="API inicial para autenticação e gerenciamento de pedidos.",
    version="0.1.0",
)


app.include_router(auth_router)
app.include_router(order_router)


@app.get("/", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"message": "Order Management API online"}
