
from fastapi import FastAPI

app = FastAPI(
    title="Estilo & Tradição API",
    description="API da revista digital Estilo & Tradição.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Bem-vindo à API da Estilo & Tradição!",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
