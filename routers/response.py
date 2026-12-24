from fastapi import APIRouter

from core.redis_client import get_last_response
from schemas.webhook import GetResponseOut

router = APIRouter()


@router.get("/response/{conversacion_id}", response_model=GetResponseOut)
async def get_response(conversacion_id: str):
    data = await get_last_response(conversacion_id)
    status = data.get("status") or "pending"
    response = data.get("response") if status == "completed" else None
    return GetResponseOut(
        conversacion_id=conversacion_id,
        response=response,
        status=status,
    )
