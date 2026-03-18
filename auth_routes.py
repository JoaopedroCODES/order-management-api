from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get ("/")
async def auth():
    return{"Você acessou a aba de autenticação"}

