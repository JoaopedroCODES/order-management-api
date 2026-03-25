from fastapi import APIRouter, Depends, HTTPException  
from app.models.models import Usuario
from app.dependencies.auth import pegar_sessao
from app.security import bcrypt_context
from app.schemas.schemas import usuario_schema

auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.get("/")
async def home() -> dict[str, str]:
    """
    Essa é a rota padrão de autenticação do nosso sistema
    """
    return {"message": "Você acessou a rota de autenticação.", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: usuario_schema, session= Depends(pegar_sessao) ):
    usuario =  session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()
    if usuario:
        "Já existe um usuário com esse E-mail"
        raise HTTPException(status_code=400, detail="E-mail do usuário já cadastarado")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_criptografada, usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": f"Novo usuário cadastrado: {usuario_schema.email}"}
