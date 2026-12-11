from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import Engine

from app.core.config import get_settings
from app.db.session import check_database, get_engine
from app.routers.chat import router as chat_router

# Lida no arranque: uma configuração inválida impede a API de arrancar.
settings = get_settings()

app = FastAPI(
    title="Portorail AI Copilot",
    description="API de visibilidade e coordenação ferro-portuária no Corredor de Nacala",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Respostas comprimidas: menos dados em ligações móveis lentas ou caras.
app.add_middleware(GZipMiddleware, minimum_size=1000)

app.include_router(chat_router)


@app.get("/")
def root():
    return {"message": "Portorail AI Copilot API"}


@app.get("/health")
def health():
    """Liveness: a API está a correr (não depende da base de dados)."""
    return {"status": "ok", "ai_enabled": settings.ai_enabled}


@app.get("/health/ready")
def ready(engine: Annotated[Engine, Depends(get_engine)]):
    """Readiness: a API consegue falar com a base de dados."""
    if check_database(engine):
        return {"status": "ok", "database": "ok"}
    return JSONResponse(status_code=503, content={"status": "error", "database": "unavailable"})
