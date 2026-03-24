from fastapi import APIRouter # type: ignore 
from app.models.models import Usuario, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.get("/")
async def home() -> dict[str, str]:
    """
    Essa é a rota padrão de autenticação do nosso sistema
    """
    return {"message": "Você acessou a rota de autenticação.", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(email: str, senha: str, nome: str):
    Session = sessionmaker(bind=db)
    session = Session()
    usuario =  session.query(Usuario).filter(Usuario.email==email).first()
    if usuario:
        "Já existe um usuário com esse E-mail"
        return{"mensagem": "Já existe um usuário com esse E-mail"}
    else:
        novo_usuario = Usuario(nome, email, senha)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": "Usuário cadastrado"}
