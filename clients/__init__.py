"""
Client loader: descubre automáticamente los clientes desde sus carpetas.
Cada carpeta en clients/ que tenga un config.py es un cliente registrado.
"""
import importlib
import os
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

CLIENTS_DIR = Path(__file__).parent
_loaded_clients: dict[str, dict] = {}


def load_all_clients() -> dict[str, dict]:
    global _loaded_clients
    if _loaded_clients:
        return _loaded_clients

    for entry in sorted(CLIENTS_DIR.iterdir()):
        if not entry.is_dir():
            continue
        if entry.name.startswith("_") or entry.name.startswith("."):
            continue

        config_file = entry / "config.py"
        if not config_file.exists():
            continue

        try:
            module = importlib.import_module(f"clients.{entry.name}.config")
            client_config = getattr(module, "CLIENT_CONFIG", None)
            if client_config and isinstance(client_config, dict):
                client_id = client_config.get("client_id", entry.name)

                prompt_file = entry / "prompt.md"
                if prompt_file.exists():
                    client_config["system_prompt"] = prompt_file.read_text(encoding="utf-8")

                _loaded_clients[client_id] = client_config
                logger.info(f"[clients] Cargado cliente: {client_id}")
        except Exception as e:
            logger.error(f"[clients] Error cargando cliente {entry.name}: {e}")

    logger.info(f"[clients] Total clientes cargados desde archivos: {len(_loaded_clients)}")
    return _loaded_clients


def get_client_from_files(client_id: str) -> dict | None:
    clients = load_all_clients()
    return clients.get(client_id)


def get_all_file_clients() -> dict[str, dict]:
    return load_all_clients()
