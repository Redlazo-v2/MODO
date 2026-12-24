import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from config import get_settings
from core.database import init_db
from clients import load_all_clients
from routers import webhook, response, clients

settings = get_settings()

logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Inicializando base de datos...")
    await init_db()
    loaded = load_all_clients()
    logger.info(f"Clientes cargados desde archivos: {list(loaded.keys())}")
    logger.info("Bot de consultas MODO listo.")
    yield
    logger.info("Apagando...")


app = FastAPI(
    title="MODO - Bot de consultas",
    description="Agente de consultas para comercios e integraciones online de MODO",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(webhook.router)
app.include_router(response.router)
app.include_router(clients.router)

FRONTEND_DIR = Path(__file__).parent / "frontend"
if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
async def frontend():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok", "client": "modo"}
