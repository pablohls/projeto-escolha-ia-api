from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    cod_cultura: int = Field(..., alias="Cod_Cultura", description="Código da cultura.")
    cod_ciclo: int = Field(..., alias="Cod_Ciclo", description="Código do ciclo da cultura.")
    cod_solo: int = Field(..., alias="Cod_Solo", description="Código do tipo de solo.")
    cod_munic: int = Field(..., alias="Cod_Munic", description="Código do município.")
    cod_meso: int = Field(..., alias="Cod_Meso", description="Código da mesorregião.")
    cod_micro: int = Field(..., alias="Cod_Micro", description="Código da microrregião.")
    dec_number: int = Field(..., alias="dec_number", description="Decêndio do plantio.")
    safra_ini: int = Field(..., alias="SafraIni", description="Ano de início da safra.")

    class Config:
        populate_by_name = True
