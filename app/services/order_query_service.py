from __future__ import annotations

from datetime import date, datetime, time, timezone
from math import ceil

from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload

from app.models.models import Pedido, STATUS_PEDIDOS, Usuario

DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100


def _validate_pagination(page: int, page_size: int) -> tuple[int, int]:
    if page < 1:
        raise HTTPException(status_code=422, detail="O parâmetro 'page' deve ser maior ou igual a 1.")
    if page_size < 1 or page_size > MAX_PAGE_SIZE:
        raise HTTPException(
            status_code=422,
            detail=f"O parâmetro 'page_size' deve estar entre 1 e {MAX_PAGE_SIZE}.",
        )
    return page, page_size


def _validate_status(status: str | None) -> str | None:
    if status is None:
        return None
    normalized_status = status.upper()
    if normalized_status not in STATUS_PEDIDOS:
        raise HTTPException(status_code=422, detail="Status de pedido inválido.")
    return normalized_status


def _validate_date_range(start_date: date | None, end_date: date | None) -> tuple[datetime | None, datetime | None]:
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="O parâmetro 'start_date' não pode ser posterior a 'end_date'.",
        )

    start_at = datetime.combine(start_date, time.min).replace(tzinfo=timezone.utc) if start_date else None
    end_at = datetime.combine(end_date, time.max).replace(tzinfo=timezone.utc) if end_date else None
    return start_at, end_at


def _apply_visibility(query, usuario: Usuario):
    if usuario.admin:
        return query
    return query.filter(Pedido.usuario_id == usuario.id)


def serialize_order_item(item) -> dict:
    return {
        "id": item.id,
        "quantity": item.quantidade,
        "flavor": item.sabor,
        "size": item.tamanho,
        "unit_price": item.preco_unitario,
    }


def serialize_order_summary(order: Pedido) -> dict:
    return {
        "id": order.id,
        "status": order.status,
        "user_id": order.usuario_id,
        "total_amount": order.valor,
        "created_at": order.data_criacao,
    }


def serialize_order_detail(order: Pedido) -> dict:
    payload = serialize_order_summary(order)
    payload["items"] = [serialize_order_item(item) for item in order.itens]
    return payload


def list_orders(
    session: Session,
    usuario: Usuario,
    page: int = 1,
    page_size: int = DEFAULT_PAGE_SIZE,
    status: str | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
) -> dict:
    page, page_size = _validate_pagination(page, page_size)
    normalized_status = _validate_status(status)
    start_at, end_at = _validate_date_range(start_date, end_date)

    query = _apply_visibility(session.query(Pedido), usuario)

    if normalized_status:
        query = query.filter(Pedido.status == normalized_status)
    if start_at:
        query = query.filter(Pedido.data_criacao >= start_at)
    if end_at:
        query = query.filter(Pedido.data_criacao <= end_at)

    total_items = query.count()
    total_pages = ceil(total_items / page_size) if total_items else 0
    orders = (
        query.order_by(Pedido.data_criacao.desc(), Pedido.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "items": [serialize_order_summary(order) for order in orders],
        "page": page,
        "page_size": page_size,
        "total_items": total_items,
        "total_pages": total_pages,
    }


def get_order_by_id(session: Session, usuario: Usuario, order_id: int) -> dict:
    order = (
        session.query(Pedido)
        .options(selectinload(Pedido.itens))
        .filter(Pedido.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado.")
    if not usuario.admin and usuario.id != order.usuario_id:
        raise HTTPException(status_code=401, detail="Você não tem autorização para visualizar este pedido.")

    return serialize_order_detail(order)
