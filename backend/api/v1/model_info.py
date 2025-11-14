from fastapi import APIRouter, Depends
from backend.api.deps import get_prediction_service
from backend.domain.services.prediction_service import PredictionService
from typing import Dict, List, Any

router = APIRouter()


@router.get("/model/info", response_model=Dict[str, Any])
async def get_model_info(
    service: PredictionService = Depends(get_prediction_service),
):
    """
    Retorna informações detalhadas sobre o modelo, incluindo as categorias
    válidas que podem ser usadas em cada campo.
    """
    model = service.model
    
    info = {
        "model_type": type(model).__name__,
        "pipeline_steps": [],
        "features": None,
        "categories": {}
    }
    
    # Listar etapas do pipeline
    if hasattr(model, 'steps'):
        for name, transformer in model.steps:
            step_info = {
                "name": name,
                "type": type(transformer).__name__
            }
            info["pipeline_steps"].append(step_info)
            
            # Se for um ColumnTransformer, extrair informações dos encoders
            if hasattr(transformer, 'transformers_'):
                for trans_name, trans, cols in transformer.transformers_:
                    # Se for um encoder, obter as categorias
                    if hasattr(trans, 'categories_'):
                        for idx, col_name in enumerate(cols):
                            categories = trans.categories_[idx]
                            info["categories"][col_name] = {
                                "valid_values": categories.tolist(),
                                "count": len(categories)
                            }
    
    # Features esperadas
    if hasattr(model, 'feature_names_in_'):
        info["features"] = model.feature_names_in_.tolist()
    
    return info


@router.get("/model/categories/{field_name}", response_model=Dict[str, Any])
async def get_field_categories(
    field_name: str,
    service: PredictionService = Depends(get_prediction_service),
):
    """
    Retorna as categorias válidas para um campo específico.
    
    Campos disponíveis: Cod_Cultura, Cod_Ciclo, Cod_Solo, Cod_Munic, Cod_Meso, Cod_Micro
    """
    model = service.model
    
    # Procurar pelas categorias do campo
    if hasattr(model, 'steps'):
        for name, transformer in model.steps:
            if hasattr(transformer, 'transformers_'):
                for trans_name, trans, cols in transformer.transformers_:
                    if hasattr(trans, 'categories_') and field_name in cols:
                        idx = cols.index(field_name)
                        categories = trans.categories_[idx]
                        return {
                            "field": field_name,
                            "valid_values": categories.tolist(),
                            "count": len(categories),
                            "description": f"Valores válidos para o campo {field_name}"
                        }
    
    return {
        "error": f"Campo '{field_name}' não encontrado ou não possui categorias definidas",
        "available_fields": ["Cod_Cultura", "Cod_Ciclo", "Cod_Solo", "Cod_Munic", "Cod_Meso", "Cod_Micro"]
    }


@router.get("/model/version")
async def get_model_version(
    service: PredictionService = Depends(get_prediction_service),
):
    """
    Retorna informações sobre a versão do modelo e das bibliotecas utilizadas.
    """
    import sklearn
    import pandas as pd
    import numpy as np
    
    model = service.model
    
    version_info = {
        "scikit_learn_version": sklearn.__version__,
        "pandas_version": pd.__version__,
        "numpy_version": np.__version__,
        "model_sklearn_version": getattr(model, '_sklearn_version', 'Não disponível'),
        "model_type": type(model).__name__
    }
    
    return version_info
