from pydantic import BaseModel, Field


class PasswordResponse(BaseModel):
    senha: str = Field(..., description="Senha gerada pela API")
    tipo: str = Field(..., description="Tipo de senha gerada")
    tamanho: int = Field(..., description="Comprimento ou quantidade de dígitos da senha")
