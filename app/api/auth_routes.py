from fastapi import APIRouter, Depends, HTTPException  
from app.models.models import Usuario
from app.dependencies.auth import pegar_sessao
from app.security import bcrypt_context
from app.schemas.schemas import Usuario_Schema, LoginSchema
from sqlalchemy.orm import Session

auth_router = APIRouter(prefix="/auth", tags=["auth"])

def criar_token(email):
    token = f"asçldjbafk230{email}"
    return token


@auth_router.get("/")
async def home() -> dict[str, str]:
    """
    Essa é a rota padrão de autenticação do nosso sistema
    """
    return {"message": "Você acessou a rota de autenticação.", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: Usuario_Schema, session: Session= Depends(pegar_sessao) ):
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
    
# Login -> email e senha -> Token JWT (Jason Web Token)
@auth_router.post("/login")
async def login(login_schema: LoginSchema , session: Session= Depends(pegar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==login_schema.email).first()
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuário não encontrado")
    else:
        access_token = criar_token(usuario.id)
        return {
            "access_token": access_token,
            "token_type": "Bearer"
            }
