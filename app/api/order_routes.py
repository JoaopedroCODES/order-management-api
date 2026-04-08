from fastapi import APIRouter, Depends # type: ignore
from sqlalchemy.orm import Session 
from app.dependencies.dependencies import pegar_sessao
from app.schemas.schemas import PedidoSchema
from app.models.models import Pedido

order_router = APIRouter(prefix="/orders", tags=["orders"])


@order_router.get("/")
async def orders() -> dict[str, str]:
    """
    Rota inicial de pedidos. Em um próximo passo ela pode exigir autenticação.
    """

    return {"message": "Você acessou a rota de pedidos."}

@order_router.post("/pedidos")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario_id=pedido_schema.usuario_id)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem": f"Pedido criado com sucesso. ID do pedido: {novo_pedido.id}"}