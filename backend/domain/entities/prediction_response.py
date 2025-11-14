from pydantic import BaseModel, Field
from backend.domain.entities.risk_level import RiskLevel


class PredictionResponse(BaseModel):
    nivel_risco: RiskLevel = Field(..., description="Descrição textual do nível de risco.")
    classe_risco: int = Field(
        ..., description="A classe numérica do risco (0-3)."
    )