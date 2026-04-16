from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship


# Criação da conexão com o banco de dados SQLite.
db = create_engine("sqlite:///banco.db")

# Base declarativa do SQLAlchemy.
Base = declarative_base()
STATUS_PEDIDOS = ("PENDENTE", "CANCELADO", "FINALIZADO")

#Usuario
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column("id",Integer, primary_key=True, autoincrement=True)
    nome = Column("nome",String, nullable=False)
    email = Column("email",String, nullable=False, unique=True)
    senha = Column("senha",String, nullable=False)
    ativo = Column("ativo",Boolean, default=True)
    admin = Column("admin",Boolean, default=False)

    def __init__(self, nome, email, senha, ativo: bool =True , admin: bool = False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin

#pedidos
class Pedido(Base):
    __tablename__ = "pedidos"

   # STATUS_PEDIDOS = (
   #     ("PENDENTE", "PENDENTE"),
   #     ("CANCELADO", "CANCELADO"),
   #     ("FINALIZADO", "FINALIZADO"),
   # )

    id = Column("id",Integer, primary_key=True, autoincrement=True)
    status = Column("status", String, default="PENDENTE", nullable=False)
    usuario_id = Column("usuario",Integer, ForeignKey("usuarios.id"), nullable=False)
    valor = Column("valor",Float, default=0)
    data_criacao = Column("data_criacao", DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    itens = relationship("ItemPedido", back_populates="pedido_rel")
    
    def __init__(self, usuario_id, status: str = "PENDENTE", valor = 0, data_criacao=None):
        self.status = status
        self.usuario_id = usuario_id
        self.valor = valor
        self.data_criacao = data_criacao or datetime.now(timezone.utc)
        
    def calcular_preco(self):
        # percorre todos os itens do pedido
        # soma todos os pedidos de todos os itens dos pedidos
        # edita no campo "valor" o valor final do preco do pedido
        self.valor = 10
        

#ItensPedido
class ItemPedido(Base): 
    __tablename__ = "itens_pedidos"
    
    id = Column("id",Integer, primary_key=True, autoincrement=True)
    quantidade = Column("quantidade",Integer, nullable=False)
    sabor = Column("sabor",String, nullable=False)
    tamanho = Column("tamanho", String)
    preco_unitario = Column("preco_unitario",Float, nullable=False)
    pedido = Column("pedido", ForeignKey("pedidos.id"))
    pedido_rel = relationship("Pedido", back_populates="itens")
    
    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido):
        
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario
        self.pedido = pedido
