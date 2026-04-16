from __future__ import annotations

import os
from collections.abc import Generator
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

os.environ.setdefault("SECRET_KEY", "test-secret")
os.environ.setdefault("ALGORITHM", "HS256")

from app.api.auth_routes import criar_token
from app.dependencies.dependencies import pegar_sessao
from app.main import app
from app.models.models import Base, ItemPedido, Pedido, Usuario
from app.security import bcrypt_context


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture()
def session() -> Generator[Session, None, None]:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db_session = TestingSessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()


@pytest.fixture()
def client(session: Session) -> Generator[TestClient, None, None]:
    def override_get_session():
        yield session

    app.dependency_overrides[pegar_sessao] = override_get_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture()
def create_user(session: Session):
    def _create_user(
        name: str,
        email: str,
        password: str = "senha123",
        active: bool = True,
        admin: bool = False,
    ) -> Usuario:
        user = Usuario(name, email, bcrypt_context.hash(password), active, admin)
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

    return _create_user


@pytest.fixture()
def create_order(session: Session):
    def _create_order(
        user: Usuario,
        status: str = "PENDENTE",
        total_amount: float = 0,
        created_at: datetime | None = None,
    ) -> Pedido:
        order = Pedido(
            usuario_id=user.id,
            status=status,
            valor=total_amount,
            data_criacao=created_at or datetime.now(timezone.utc),
        )
        session.add(order)
        session.commit()
        session.refresh(order)
        return order

    return _create_order


@pytest.fixture()
def create_item(session: Session):
    def _create_item(
        order: Pedido,
        quantity: int = 1,
        flavor: str = "Calabresa",
        size: str = "M",
        unit_price: float = 20.0,
    ) -> ItemPedido:
        item = ItemPedido(quantity, flavor, size, unit_price, order.id)
        session.add(item)
        session.commit()
        session.refresh(item)
        session.refresh(order)
        return item

    return _create_item


@pytest.fixture()
def auth_headers():
    def _auth_headers(user: Usuario) -> dict[str, str]:
        return {"Authorization": f"Bearer {criar_token(user.id)}"}

    return _auth_headers
