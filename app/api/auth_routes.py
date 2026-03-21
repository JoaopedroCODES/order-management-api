from fastapi import APIRouter # type: ignore 


auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.get("/")
async def auth() -> dict[str, str]:
    return {"message": "Você acessou a rota de autenticação."}
