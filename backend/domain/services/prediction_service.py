from joblib import load
import pandas as pd
from pathlib import Path

from backend.domain.entities.prediction_request import PredictionRequest

class PredictionService:
    def __init__(self, model_path: str):
        self.model_path = Path(model_path)
        self.model = self._load_model()

    def _load_model(self):
        if not self.model_path.exists():
            raise FileNotFoundError(f"Modelo não encontrado em: {self.model_path}")
        with open(self.model_path, "rb") as f:
            model = load(self.model_path)
        return model

    def predict(self, features: PredictionRequest) -> int:
        """Recebe uma lista de features e retorna a predição."""
        data_dict = features.model_dump(by_alias=True)

        # Transforma em DataFrame com 1 linha
        df = pd.DataFrame([data_dict])

        # Faz a predição
        prediction = self.model.predict(df)
        # Retorna o primeiro elemento da predição como um inteiro
        return int(prediction[0])
