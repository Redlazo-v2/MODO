"""
Servicio de configuración de clientes.
Fuente de verdad: archivos en clients/ → se cachean en Redis.
DB solo se usa para FK constraints (tabla clientes).
Al iniciar o al primer request, se sincroniza archivo → DB.
"""
import logging
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import Client
from core.redis_client import get_cached_client_config, cache_client_config
from clients import get_client_from_files

logger = logging.getLogger(__name__)


async def ensure_client_in_db(client_id: str, db: AsyncSession) -> bool:
    """Asegura que el cliente exista en la tabla clientes (para FK).
    Si existe en archivos, crea o actualiza el row en DB."""
    file_config = get_client_from_files(client_id)

    result = await db.execute(select(Client).where(Client.client_id == client_id))
    existing = result.scalar_one_or_none()

    if existing:
        if file_config:
            existing.nombre = file_config.get("nombre", client_id)
            existing.system_prompt = file_config.get("system_prompt", "")
            existing.modelo = file_config.get("modelo", "openai/gpt-6-luna")
            existing.tools_config = file_config.get("tools_config")
            await db.commit()
            logger.info(f"[config] DB updated from files: client_id={client_id}")
        return True

    if not file_config:
        return False

    logger.info(f"[config] Syncing client '{client_id}' from files to DB")
    db_client = Client(
        client_id=file_config.get("client_id", client_id),
        nombre=file_config.get("nombre", client_id),
        system_prompt=file_config.get("system_prompt", ""),
        modelo=file_config.get("modelo", "openai/gpt-6-luna"),
        tools_config=file_config.get("tools_config"),
    )
    db.add(db_client)
    await db.commit()
    return True


async def get_client_config(client_id: str, db: AsyncSession) -> dict | None:
    """Obtiene config del cliente. Prioridad: Redis cache → archivos → DB."""
    cached = await get_cached_client_config(client_id)
    if cached:
        logger.debug(f"[config] Redis cache hit: client_id={client_id}")
        return cached

    file_config = get_client_from_files(client_id)
    if file_config:
        logger.debug(f"[config] File hit: client_id={client_id}")
        await cache_client_config(client_id, file_config)
        return file_config

    result = await db.execute(select(Client).where(Client.client_id == client_id))
    client = result.scalar_one_or_none()
    if client:
        logger.debug(f"[config] DB hit: client_id={client_id}")
        config = {
            "client_id": client.client_id,
            "nombre": client.nombre,
            "system_prompt": client.system_prompt,
            "modelo": client.modelo,
            "tools_config": client.tools_config,
        }
        await cache_client_config(client_id, config)
        return config

    logger.warning(f"[config] Cliente no encontrado: {client_id}")
    return None
