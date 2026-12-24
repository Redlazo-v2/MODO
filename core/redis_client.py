import json
import redis.asyncio as redis

from config import get_settings

settings = get_settings()

redis_pool = redis.ConnectionPool.from_url(settings.redis_url, decode_responses=True)


def get_redis() -> redis.Redis:
    return redis.Redis(connection_pool=redis_pool)


# ─── Key builders ───────────────────────────────────────────────

def conv_messages_key(conversacion_id: str) -> str:
    return f"conv:{conversacion_id}:messages"


def conv_last_response_key(conversacion_id: str) -> str:
    return f"conv:{conversacion_id}:last_response"


def conv_status_key(conversacion_id: str) -> str:
    return f"conv:{conversacion_id}:status"


def client_config_key(client_id: str) -> str:
    return f"client:{client_id}:config"


# ─── Conversation helpers ───────────────────────────────────────

async def push_message(conversacion_id: str, message: dict):
    r = get_redis()
    await r.rpush(conv_messages_key(conversacion_id), json.dumps(message, ensure_ascii=False))
    await r.expire(conv_messages_key(conversacion_id), settings.redis_conversation_ttl)


async def get_messages(conversacion_id: str) -> list[dict]:
    r = get_redis()
    raw = await r.lrange(conv_messages_key(conversacion_id), 0, -1)
    return [json.loads(m) for m in raw]


async def set_last_response(conversacion_id: str, response_text: str):
    r = get_redis()
    await r.set(conv_last_response_key(conversacion_id), response_text, ex=settings.redis_conversation_ttl)
    await r.set(conv_status_key(conversacion_id), "completed", ex=settings.redis_conversation_ttl)


async def set_status(conversacion_id: str, status: str):
    r = get_redis()
    await r.set(conv_status_key(conversacion_id), status, ex=settings.redis_conversation_ttl)


async def get_last_response(conversacion_id: str) -> dict:
    r = get_redis()
    response = await r.get(conv_last_response_key(conversacion_id))
    status = await r.get(conv_status_key(conversacion_id))
    return {"response": response, "status": status or "pending"}


# ─── Client config cache ───────────────────────────────────────

async def cache_client_config(client_id: str, config: dict):
    r = get_redis()
    await r.set(client_config_key(client_id), json.dumps(config, ensure_ascii=False), ex=settings.redis_config_ttl)


async def get_cached_client_config(client_id: str) -> dict | None:
    r = get_redis()
    raw = await r.get(client_config_key(client_id))
    if raw:
        return json.loads(raw)
    return None
