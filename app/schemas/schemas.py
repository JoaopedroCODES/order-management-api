from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class Usuario_Schema(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: Optional[bool]
    admin: Optional[bool]

    model_config = ConfigDict(from_attributes=True)


class PedidoSchema(BaseModel):
    usuario_id: int

    model_config = ConfigDict(from_attributes=True)


class LoginSchema(BaseModel):
    email: str
    senha: str

    model_config = ConfigDict(from_attributes=True)


class ItemPedidoSchema(BaseModel):
    quantidade: int
    sabor: str
    tamanho: str
    preco_unitario: float

    model_config = ConfigDict(from_attributes=True)


class OrderQuerySchema(BaseModel):
    page: int = 1
    page_size: int = 10
    status: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class OrderItemResponseSchema(BaseModel):
    id: int
    quantity: int
    flavor: str
    size: Optional[str] = None
    unit_price: float

    model_config = ConfigDict(from_attributes=True)


class OrderSummaryResponseSchema(BaseModel):
    id: int
    status: str
    user_id: int
    total_amount: float
    created_at: datetime


class OrderDetailResponseSchema(OrderSummaryResponseSchema):
    items: list[OrderItemResponseSchema]


class PaginatedOrdersResponseSchema(BaseModel):
    items: list[OrderSummaryResponseSchema]
    page: int
    page_size: int
    total_items: int
    total_pages: int
