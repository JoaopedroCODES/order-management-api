from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types import ChoiceType 

#CRIAÇÃO DA CONEXÃO DO BANCO DE DADOS
db = create_engine("sqlite:/// banco.db")

# cria a base do banco de dados
Base = declarative_base

# criar as classes/tabelas do banco
# Usuarios
class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String, nullable=False)
    email = Column("email", String, nullable=False)
    senha = Column("senha", String, nullable=False)
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=True)
    
    def __init__ (self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.emial = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin

# Pedidos
class Pedidos(Base):
    __tablename__ = "pedidos"
    
    STATUS_PEDIDOS = (
        ("PENDENTE", "PENDENTE"),
        ("CANCELADO", "CANCELADO")
        ("FINALIZADO", "FINALIZADO")
    )
    
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", ChoiceType(STATUS_PEDIDOS)) #pendente, cancelado, finalizado
    usuario = Column("usuario", ForeignKey("usuarios.id"))
    valor = Column("valor", Float)
    #itens =  
    
    def __init__ (self, usuario, status="PENDENTE", valor=0):
        self.status = status
        self.usuario = usuario
        self.valor = valor 
    
# ItenPedido

# Esecuta a criação do metadados do seu banco (Cria efetivamente o banco de dados)
