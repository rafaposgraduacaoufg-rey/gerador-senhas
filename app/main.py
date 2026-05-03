from fastapi import FastAPI, HTTPException, Query
from app.generator import PasswordGenerator, PasswordType
from app.schemas import PasswordResponse

app = FastAPI(
    title="Gerador de Senhas",
    description="API para geração de senhas seguras com várias rotas e documentação Swagger.",
    version="0.1.0"
)


@app.get("/", summary="Status da API")
def status_api() -> dict:
    return {"status": "online", "servico": "Gerador de Senhas"}


@app.get("/senha/aleatoria", response_model=PasswordResponse, summary="Senha aleatória")
def gerar_senha_aleatoria(
    comprimento: int = Query(16, ge=8, le=64, description="Quantidade de caracteres da senha")
) -> PasswordResponse:
    senha = PasswordGenerator.aleatoria(comprimento)
    return PasswordResponse(senha=senha, tipo=PasswordType.ALEATORIA.value, tamanho=len(senha))


@app.get("/senha/alfanumerica", response_model=PasswordResponse, summary="Senha alfanumérica")
def gerar_senha_alfanumerica(
    comprimento: int = Query(16, ge=8, le=64, description="Quantidade de caracteres da senha")
) -> PasswordResponse:
    senha = PasswordGenerator.alfanumerica(comprimento)
    return PasswordResponse(senha=senha, tipo=PasswordType.ALFANUMERICA.value, tamanho=len(senha))


@app.get("/senha/complexa", response_model=PasswordResponse, summary="Senha complexa")
def gerar_senha_complexa(
    comprimento: int = Query(16, ge=12, le=64, description="Quantidade de caracteres da senha")
) -> PasswordResponse:
    senha = PasswordGenerator.complexa(comprimento)
    return PasswordResponse(senha=senha, tipo=PasswordType.COMPLEXA.value, tamanho=len(senha))


@app.get("/senha/hexadecimal", response_model=PasswordResponse, summary="Senha hexadecimal")
def gerar_senha_hexadecimal(
    comprimento: int = Query(16, ge=8, le=64, description="Quantidade de caracteres da senha")
) -> PasswordResponse:
    senha = PasswordGenerator.hexadecimal(comprimento)
    return PasswordResponse(senha=senha, tipo=PasswordType.HEXADECIMAL.value, tamanho=len(senha))


@app.get("/senha/pin", response_model=PasswordResponse, summary="PIN seguro")
def gerar_pin(
    digitos: int = Query(6, ge=4, le=12, description="Quantidade de dígitos do PIN")
) -> PasswordResponse:
    senha = PasswordGenerator.pin(digitos)
    return PasswordResponse(senha=senha, tipo=PasswordType.PIN.value, tamanho=len(senha))


@app.get("/senha/gerar", response_model=PasswordResponse, summary="Gerar senha por tipo")
def gerar_senha_por_tipo(
    tipo: PasswordType = Query(PasswordType.ALEATORIA, description="Tipo de senha a ser gerada"),
    comprimento: int = Query(16, ge=8, le=64, description="Quantidade de caracteres da senha"),
    digitos: int = Query(6, ge=4, le=12, description="Quantidade de dígitos do PIN"),
) -> PasswordResponse:
    if tipo == PasswordType.PIN:
        senha = PasswordGenerator.pin(digitos)
        return PasswordResponse(senha=senha, tipo=tipo.value, tamanho=len(senha))

    if tipo == PasswordType.ALEATORIA:
        senha = PasswordGenerator.aleatoria(comprimento)
    elif tipo == PasswordType.ALFANUMERICA:
        senha = PasswordGenerator.alfanumerica(comprimento)
    elif tipo == PasswordType.COMPLEXA:
        senha = PasswordGenerator.complexa(comprimento)
    elif tipo == PasswordType.HEXADECIMAL:
        senha = PasswordGenerator.hexadecimal(comprimento)
    else:
        raise HTTPException(status_code=400, detail="Tipo de senha inválido.")

    return PasswordResponse(senha=senha, tipo=tipo.value, tamanho=len(senha))
