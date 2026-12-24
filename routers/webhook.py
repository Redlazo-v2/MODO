import asyncio
import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from config import get_settings
from core.database import get_db, async_session
from core.redis_client import set_status
from schemas.webhook import WebhookRequest, WebhookResponse
from services.client_config import get_client_config, ensure_client_in_db
from services.conversation import (
    get_or_create_user,
    get_or_create_conversation,
    get_conversation_history,
    save_and_set_response,
)
from services.media import process_message_media
from services.openrouter import call_openrouter
from services.tools import get_tools_for_client

logger = logging.getLogger(__name__)
settings = get_settings()

router = APIRouter()

MANYCHAT_TIMEOUT = 8.5


async def _process_message(
    client_id: str,
    conversacion_id: str,
    message: str,
    config: dict,
    history: list[dict],
    tools: list[dict],
    db: AsyncSession,
):
    processed_content, has_media, has_audio = await process_message_media(message)
    if has_media:
        logger.info(f"[webhook] Mensaje con medios detectado para conv={conversacion_id}")

    response_text, new_messages = await call_openrouter(
        model=config.get("modelo", settings.openrouter_default_model),
        system_prompt=config.get("system_prompt", ""),
        history=history,
        new_message=message,
        tools=tools,
        client_id=client_id,
        new_content=processed_content,
        has_audio=has_audio,
        conversation_id=conversacion_id,
    )
    await save_and_set_response(conversacion_id, response_text, new_messages, db)
    logger.info(f"[webhook] Respuesta guardada: conv={conversacion_id}")
    return response_text


@router.post("/chat", response_model=WebhookResponse)
async def chat(payload: WebhookRequest, db: AsyncSession = Depends(get_db)):
    """Endpoint de prueba para el frontend: espera la respuesta completa."""
    return await _handle_message(payload, db, timeout=90)


@router.post("/webhook_v2", response_model=WebhookResponse)
@router.post("/webhook", response_model=WebhookResponse)
async def webhook(payload: WebhookRequest, db: AsyncSession = Depends(get_db)):
    return await _handle_message(payload, db, timeout=MANYCHAT_TIMEOUT)


async def _handle_message(payload: WebhookRequest, db: AsyncSession, timeout: float):
    logger.info(f"[webhook] client={payload.client_id}, user={payload.user_id}, conv={payload.conversacion_id}")

    await set_status(payload.conversacion_id, "processing")

    config = await get_client_config(payload.client_id, db)
    if not config:
        raise HTTPException(status_code=404, detail=f"Cliente '{payload.client_id}' no encontrado")

    if not await ensure_client_in_db(payload.client_id, db):
        raise HTTPException(status_code=404, detail=f"Cliente '{payload.client_id}' no pudo sincronizarse a DB")

    user = await get_or_create_user(payload.user_id, payload.client_id, db)
    await get_or_create_conversation(payload.conversacion_id, payload.client_id, user.id, db)
    await db.commit()

    history = await get_conversation_history(payload.conversacion_id, db)
    tools = get_tools_for_client(payload.client_id, config.get("tools_config"))

    task = asyncio.create_task(
        _process_message(
            payload.client_id, payload.conversacion_id, payload.message,
            config, history, tools, db,
        )
    )

    try:
        response_text = await asyncio.wait_for(asyncio.shield(task), timeout=timeout)
        return WebhookResponse(
            conversacion_id=payload.conversacion_id,
            status="completed",
            response=response_text,
        )
    except asyncio.TimeoutError:
        logger.info(f"[webhook] Timeout {timeout}s, continuando en background: conv={payload.conversacion_id}")
        asyncio.create_task(_background_continue(task, payload.conversacion_id))
        return WebhookResponse(
            conversacion_id=payload.conversacion_id,
            status="processing",
        )


async def _background_continue(task: asyncio.Task, conversacion_id: str):
    try:
        await task
    except Exception as e:
        logger.error(f"[webhook:bg] Error en background conv={conversacion_id}: {e}")
        await set_status(conversacion_id, "error")
