from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    PROJECT_NAME: str = "Escolha iA API"
    VERSION: str = "0.1.0"
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    MODEL_PATH: Path = BASE_DIR / "ml_models" / "prediction_model.pkl"
    # MODEL_PATH: str = "ml_models/prediction_model.pkl"
    # CORS
    # Defina CORS_ORIGINS como uma lista JSON em produção, por exemplo:
    # CORS_ORIGINS='["https://seu-dominio.com", "https://app.seu-dominio.com"]'
    # Atenção: evitar "*" quando allow_credentials=True no CORSMiddleware.
    # Permitindo explicitamente Firebase Hosting (ambiente dev) e o localhost para depuração.
    CORS_ORIGINS: list[str] = [
        "https://escolha-ia-app-dev.web.app",
        "https://escolha-ia-app-dev.firebaseapp.com",
    ]
    # Opcional: regex para liberar localhost/127.0.0.1 em qualquer porta no debug
    # Exemplo de uso em produção: CORS_ORIGIN_REGEX='^https?://(localhost|127\\.0\\.0\\.1)(:\\d+)?$'
    CORS_ORIGIN_REGEX: str | None = r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$"

    class Config:
        env_file = ".env"


settings = Settings()
