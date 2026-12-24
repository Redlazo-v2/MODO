"""
Servicio de tools: carga dinámicamente las tools de cada cliente.
Combina tools base (_base) + tools específicas del cliente.
"""
import importlib
import json
import logging
from pathlib import Path

from clients._base.tools import BASE_TOOL_DEFINITIONS, BASE_TOOL_EXECUTORS

logger = logging.getLogger(__name__)

_client_tools_cache: dict[str, dict] = {}


def _load_client_tools(client_id: str) -> dict:
    """Carga y cachea las tools de un cliente específico."""
    if client_id in _client_tools_cache:
        return _client_tools_cache[client_id]

    definitions = dict(BASE_TOOL_DEFINITIONS)
    executors = dict(BASE_TOOL_EXECUTORS)

    try:
        module = importlib.import_module(f"clients.{client_id}.tools")
        client_defs = getattr(module, "TOOL_DEFINITIONS", {})
        client_execs = getattr(module, "TOOL_EXECUTORS", {})

        definitions.update(client_defs)
        executors.update(client_execs)
        logger.info(f"[tools] Cargadas {len(client_defs)} tools de cliente '{client_id}'")
    except ModuleNotFoundError:
        logger.debug(f"[tools] Cliente '{client_id}' no tiene tools.py, usando solo base")
    except Exception as e:
        logger.error(f"[tools] Error cargando tools de '{client_id}': {e}")

    result = {"definitions": definitions, "executors": executors}
    _client_tools_cache[client_id] = result
    return result


def get_tools_for_client(client_id: str, tools_config: dict | None = None) -> list[dict]:
    """Retorna la lista de tool definitions para enviar a OpenRouter."""
    loaded = _load_client_tools(client_id)
    all_defs = loaded["definitions"]

    if tools_config:
        enabled = tools_config.get("enabled_tools", [])
        if enabled:
            return [all_defs[t] for t in enabled if t in all_defs]

    return list(all_defs.values())


async def execute_tool(client_id: str, name: str, arguments: str, conversation_id: str | None = None) -> str:
    """Ejecuta una tool por nombre, buscando primero en el cliente y luego en base."""
    loaded = _load_client_tools(client_id)
    executor = loaded["executors"].get(name)

    if not executor:
        logger.warning(f"[tools] Tool no encontrada: {name} (client={client_id})")
        return json.dumps({"error": f"Tool '{name}' no encontrada"})

    try:
        args = json.loads(arguments) if isinstance(arguments, str) else arguments
        
        # Si el executor espera conversation_id, pasarlo
        import inspect
        sig = inspect.signature(executor)
        if 'conversation_id' in sig.parameters:
            result = await executor(args, conversation_id)
        else:
            result = await executor(args)
            
        return json.dumps(result, ensure_ascii=False)
    except Exception as e:
        logger.error(f"[tools] Error ejecutando {name}: {e}")
        return json.dumps({"error": str(e)})
