from pydantic import BaseModel
from typing import Optional


class usuario_schema(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: Optional[bool]
    admin: Optional[bool]
    
    class Config:
        from_atributes = True