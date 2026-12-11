from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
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

app.include_router(chat_router)


@app.get("/")
def root():
    return {"message": "Portorail AI Copilot API"}


@app.get("/health")
def health():
    return {"status": "ok", "ai_enabled": settings.ai_enabled}
