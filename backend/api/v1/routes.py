from fastapi import APIRouter
from backend.api.v1 import predict, model_info

router = APIRouter()
router.include_router(predict.router, tags=["Prediction"])
router.include_router(model_info.router, tags=["Model Information"])
