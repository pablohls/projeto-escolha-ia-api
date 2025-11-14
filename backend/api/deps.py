from functools import lru_cache
from backend.domain.services.prediction_service import PredictionService
from backend.core.config import settings

@lru_cache
def get_prediction_service() -> PredictionService:
    """Cria uma instância única (singleton) do serviço de predição."""
    return PredictionService(model_path=settings.MODEL_PATH)
