from fastapi import APIRouter

from backend.app.api.v1.endpoints import predict, player

router = APIRouter(prefix="/api")

router.include_router(player.router, tags=["players"], prefix="/v1")
router.include_router(predict.router, tags=["predict"], prefix="/v1")

