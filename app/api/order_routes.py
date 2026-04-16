from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query  # type: ignore
from sqlalchemy.orm import Session

from app.dependencies.dependencies import pegar_sessao, verificar_token
from app.models.models import ItemPedido, Pedido, Usuario
from app.schemas.schemas import (
    ItemPedidoSchema,
    OrderDetailResponseSchema,
    PaginatedOrdersResponseSchema,
    PedidoSchema,
)
from app.services.order_query_service import get_order_by_id, list_orders

order_router = APIRouter(prefix="/orders", tags=["orders"], dependencies=[Depends(verificar_token)])


@order_router.get("", response_model=PaginatedOrdersResponseSchema)
async def orders(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1),
    status: str | None = Query(None),
    start_date: date | None = Query(None),
    end_date: date | None = Query(None),
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token),
):
    return list_orders(
        session=session,
        usuario=usuario,
        page=page,
        page_size=page_size,
        status=status,
        start_date=start_date,
        end_date=end_date,
    )


@order_router.post("/pedidos")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario_id=pedido_schema.usuario_id)
    session.add(novo_pedido)
    session.commit()
    session.refresh(novo_pedido)
    return {"mensagem": f"Pedido criado com sucesso. ID do pedido: {novo_pedido.id}"}


@order_router.post("/pedido/cancelar/{id_pedido}")
async def cancelar_pedido(
    id_pedido: int,
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token),
):
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado!")
    if not usuario.admin and usuario.id != pedido.usuario_id:
        raise HTTPException(status_code=401, detail="Você não tem autorização para realizar esta ação!")
    pedido.status = "CANCELADO"
    session.commit()
    return {
        "mensagem": f"Número do Pedido: {pedido.id} cancelado com sucesso!",
        "pedido": pedido,
    }


@order_router.get("/{order_id}", response_model=OrderDetailResponseSchema)
async def detalhar_pedido(
    order_id: int,
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token),
):
    return get_order_by_id(session=session, usuario=usuario, order_id=order_id)


@order_router.post("/pedido/adicionar-item/{id_pedido}")
async def adicionar_item_pedido(
    id_pedido: int,
    item_pedido_schema: ItemPedidoSchema,
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token),
):
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não existente.")
    if not usuario.admin and usuario.id != pedido.usuario_id:
        raise HTTPException(status_code=401, detail="Você não tem autorização para realizar esta ação")
    item_pedido = ItemPedido(
        item_pedido_schema.quantidade,
        item_pedido_schema.sabor,
        item_pedido_schema.tamanho,
        item_pedido_schema.preco_unitario,
        id_pedido,
    )
    pedido.calcular_preco()
    session.add(item_pedido)
    session.commit()
    return {
        "mensagem": "Item criado com sucesso!",
        "item_id": item_pedido.id,
        "preco_pedido": pedido.valor,
    }
