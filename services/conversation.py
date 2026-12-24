"""
Servicio de gestión de conversaciones, usuarios y mensajes.
"""
import logging
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import User, Conversation, Message
from core.redis_client import (
    get_messages as redis_get_messages,
    push_message,
    set_last_response,
)

logger = logging.getLogger(__name__)


# ─── User management ────────────────────────────────────────────

async def get_or_create_user(user_id: str, client_id: str, db: AsyncSession) -> User:
    result = await db.execute(
        select(User).where(User.user_id == user_id, User.client_id == client_id)
    )
    user = result.scalar_one_or_none()
    if user:
        return user

    user = User(user_id=user_id, client_id=client_id)
    db.add(user)
    await db.flush()
    return user


# ─── Conversation management ────────────────────────────────────

async def get_or_create_conversation(
    conversacion_id: str, client_id: str, user_db_id: int, db: AsyncSession
) -> Conversation:
    result = await db.execute(
        select(Conversation).where(Conversation.conversacion_id == conversacion_id)
    )
    conv = result.scalar_one_or_none()
    if conv:
        return conv

    conv = Conversation(
        conversacion_id=conversacion_id,
        client_id=client_id,
        user_id=user_db_id,
    )
    db.add(conv)
    await db.flush()
    return conv


# ─── History management ─────────────────────────────────────────

async def get_conversation_history(conversacion_id: str, db: AsyncSession) -> list[dict]:
    history = await redis_get_messages(conversacion_id)
    if history:
        logger.debug(f"[history] Redis hit: conv_id={conversacion_id}, {len(history)} msgs")
        return history

    logger.debug(f"[history] Redis miss: conv_id={conversacion_id}, querying DB")
    result = await db.execute(
        select(Message)
        .where(Message.conversacion_id == conversacion_id)
        .order_by(Message.timestamp)
    )
    messages = result.scalars().all()

    history = []
    for msg in messages:
        entry = {"role": msg.role, "content": msg.content or ""}
        if msg.tool_name:
            entry["tool_name"] = msg.tool_name
        if msg.tool_call_id:
            entry["tool_call_id"] = msg.tool_call_id
        if msg.tool_args:
            entry["arguments"] = msg.tool_args.get("arguments", "{}")
            entry["call_id"] = msg.tool_args.get("call_id", "")
        if msg.tool_result:
            entry["call_id"] = msg.tool_result.get("call_id", "")
            entry["id"] = msg.tool_result.get("id", "")
        history.append(entry)

    for h in history:
        await push_message(conversacion_id, h)

    return history


# ─── Save messages ──────────────────────────────────────────────

async def save_messages(
    conversacion_id: str,
    new_messages: list[dict],
    db: AsyncSession,
):
    for msg in new_messages:
        role = msg.get("role", "")
        content = msg.get("content", "")

        db_msg = Message(
            conversacion_id=conversacion_id,
            role=role,
            content=content,
            tool_name=msg.get("tool_name"),
            tool_call_id=msg.get("tool_call_id"),
            tool_args={"arguments": msg.get("arguments", ""), "call_id": msg.get("call_id", "")} if msg.get("tool_name") else None,
            tool_result={"call_id": msg.get("call_id", ""), "id": msg.get("id", "")} if role == "function_call_output" else None,
        )
        db.add(db_msg)
        await push_message(conversacion_id, msg)

    await db.flush()


async def save_and_set_response(
    conversacion_id: str,
    response_text: str,
    new_messages: list[dict],
    db: AsyncSession,
):
    await save_messages(conversacion_id, new_messages, db)
    await set_last_response(conversacion_id, response_text)
    await db.commit()
