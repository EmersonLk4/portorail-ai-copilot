from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.chat import router as chat_router

app = FastAPI(
    title="Portorail AI Copilot",
    description="API de visibilidade e coordenação ferro-portuária no Corredor de Nacala",
    version="0.1.0",
)

# TODO(fase 1): ler as origens permitidas da configuração (pydantic-settings).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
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
    return {"status": "ok"}
