from fastapi import APIRouter # type: ignore

order_router = APIRouter(prefix="/orders", tags=["orders"])


@order_router.get("/")
async def orders() -> dict[str, str]:
    """
    Rota inicial de pedidos. Em um próximo passo ela pode exigir autenticação.
    """

    return {"message": "Você acessou a rota de pedidos."}
