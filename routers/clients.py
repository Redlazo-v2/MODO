from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_db
from core.models import Client
from schemas.webhook import ClientCreate, ClientOut
from services.client_config import get_client_config
from clients import get_all_file_clients

router = APIRouter(prefix="/clients", tags=["clients"])


@router.post("", response_model=ClientOut)
async def create_client(payload: ClientCreate, db: AsyncSession = Depends(get_db)):
    client = Client(
        client_id=payload.client_id,
        nombre=payload.nombre,
        system_prompt=payload.system_prompt,
        modelo=payload.modelo,
        tools_config=payload.tools_config,
    )
    db.add(client)
    await db.commit()
    await db.refresh(client)
    return client


@router.get("/{client_id}", response_model=ClientOut)
async def get_client(client_id: str, db: AsyncSession = Depends(get_db)):
    config = await get_client_config(client_id, db)
    if not config:
        raise HTTPException(status_code=404, detail=f"Cliente '{client_id}' no encontrado")
    return config


@router.get("", response_model=list[ClientOut])
async def list_clients(db: AsyncSession = Depends(get_db)):
    """Lista clientes registrados en archivos (clients/)."""
    file_clients = get_all_file_clients()
    return [
        ClientOut(
            client_id=c.get("client_id", k),
            nombre=c.get("nombre", k),
            system_prompt=c.get("system_prompt", ""),
            modelo=c.get("modelo", "openai/gpt-6-luna"),
            tools_config=c.get("tools_config"),
        )
        for k, c in file_clients.items()
    ]
