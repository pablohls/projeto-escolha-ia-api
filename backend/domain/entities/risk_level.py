from enum import Enum


class RiskLevel(str, Enum):
    """Enumeração para os níveis de risco da predição."""

    NENHUM = "nenhum"
    BAIXO = "baixo"
    MEDIANO = "mediano"
    ALTO = "alto"