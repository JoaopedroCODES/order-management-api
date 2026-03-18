from fastapi import FastAPI 

app = FastAPI()

from order_routes import order_router
from auth_routes import auth_router

app.include_router(auth_router)
app.include_router(order_router)

#para criar uma rota precisa defini um EndPoint e o tipo de Requisição

