from fastapi import APIRouter, Depends
from backend.api.deps import get_prediction_service
from backend.domain.entities.prediction_request import PredictionRequest
from backend.domain.services.prediction_service import PredictionService
from backend.domain.entities.prediction_response import PredictionResponse
from backend.domain.entities.risk_level import RiskLevel

router = APIRouter()

RISK_CLASS_TO_LEVEL_MAP = {
    0: RiskLevel.NENHUM,
    1: RiskLevel.BAIXO,
    2: RiskLevel.MEDIANO,
    3: RiskLevel.ALTO,
}


@router.post("/predict", response_model=PredictionResponse)
async def predict(
    request: PredictionRequest,
    service: PredictionService = Depends(get_prediction_service),
):
    """Recebe os dados e retorna o nível e a classe de risco da predição."""
    risk_class = service.predict(request)
    risk_level = RISK_CLASS_TO_LEVEL_MAP.get(risk_class)

    if risk_level is None:
        # Decide como lidar com uma classe de risco inesperada
        # Por exemplo, lançar um erro ou retornar um valor padrão.
        # Por enquanto, vamos manter o retorno do DTO.
        # Em um cenário real, um log de erro seria apropriado aqui.
        return PredictionResponse(nivel_risco="desconhecido", classe_risco=risk_class)

    return PredictionResponse(nivel_risco=risk_level, classe_risco=risk_class)
