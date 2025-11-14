from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import settings
from backend.api.v1.routes import router as api_router

api = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

# CORS
api.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=settings.CORS_ORIGIN_REGEX,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclui rotas da versão 1
api.include_router(api_router, prefix="/api/v1")

@api.get("/health", tags=["Health Check"])
def health_check():
    """Verifica se a API está operacional."""
    return {"status": "ok"}

# Ponto de entrada (opcional se rodar com uvicorn main:api)
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("backend.main:api", host="0.0.0.0", port=8000, reload=True)
