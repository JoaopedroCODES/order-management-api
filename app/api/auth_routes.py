from fastapi import APIRouter, Depends, HTTPException  
from app.models.models import Usuario
from app.dependencies.dependencies import pegar_sessao, verificar_token
from app.config import ALGORITHM, ACCSESS_TOKEN_TIME, SECRET_KEY
from app.security import bcrypt_context
from app.schemas.schemas import Usuario_Schema, LoginSchema
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm

auth_router = APIRouter(prefix="/auth", tags=["auth"])

def criar_token(id_usuario, duracao_token=timedelta(minutes=(ACCSESS_TOKEN_TIME))):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    payload = {
        "sub": str(id_usuario),
        "exp": int(data_expiracao.timestamp())
        }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def autenticar_usuario(email, senha, session):
    usuario = session.query(Usuario).filter(Usuario.email==email).first()
    if not usuario:
        return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False        
    return usuario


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
    usuario = autenticar_usuario(login_schema.email, login_schema.senha, session)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuário não encontrado ou credenciais inválidas")
    else:
        access_token = criar_token(usuario.id)
        refresh_token = criar_token(usuario.id, duracao_token=timedelta(days=7))
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer"
            }

@auth_router.post("/login-form")
async def login_form(dados_formulario: OAuth2PasswordRequestForm = Depends(), session: Session= Depends(pegar_sessao)):
    usuario = autenticar_usuario(dados_formulario.username, dados_formulario.password, session)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuário não encontrado ou credenciais inválidas")
    else:
        access_token = criar_token(usuario.id)
        return {
            "access_token": access_token,
            "token_type": "Bearer"
            }

@auth_router.get("/refresh")
async def use_refresh_token(usuario: Usuario = Depends(verificar_token)):
    # Verificar o token
    access_token = criar_token(usuario.id)
    return {
            "access_token": access_token,
            "token_type": "Bearer"
            }

    