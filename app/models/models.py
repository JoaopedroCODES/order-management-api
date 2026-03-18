from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types.choice import ChoiceType

# Criação da conexão com o banco de dados SQLite.
db = create_engine("sqlite:///banco.db")

# Base declarativa do SQLAlchemy.
Base = declarative_base()


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    senha = Column(String, nullable=False)
    ativo = Column(Boolean, default=True)
    admin = Column(Boolean, default=False)

    def __init__(self, nome: str, email: str, senha: str, ativo: bool = True, admin: bool = False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin


class Pedido(Base):
    __tablename__ = "pedidos"

    STATUS_PEDIDOS = (
        ("PENDENTE", "PENDENTE"),
        ("CANCELADO", "CANCELADO"),
        ("FINALIZADO", "FINALIZADO"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    status = Column(ChoiceType(STATUS_PEDIDOS), default="PENDENTE", nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    valor = Column(Float, default=0)

    def __init__(self, usuario_id: int, status: str = "PENDENTE", valor: float = 0):
        self.status = status
        self.usuario_id = usuario_id
        self.valor = valor


Base.metadata.create_all(db)
