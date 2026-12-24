"""
Tools base compartidas por todos los clientes.
Cada cliente puede usarlas o sobreescribirlas en su propio tools.py.
"""
import logging

logger = logging.getLogger(__name__)


TOOL_DERIVAR_HUMANO = {
    "type": "function",
    "name": "derivar_humano",
    "description": "Deriva la conversación a un agente humano cuando el bot no puede resolver la consulta.",
    "parameters": {
        "type": "object",
        "properties": {
            "motivo": {
                "type": "string",
                "description": "Motivo de la derivación",
            },
        },
        "required": ["motivo"],
    },
}


async def execute_derivar_humano(args: dict) -> dict:
    motivo = args.get("motivo", "")
    logger.info(f"[tool:base] derivar_humano: motivo={motivo}")
    return {
        "derivado": True,
        "motivo": motivo,
        "mensaje": (
            "Voy a derivar tu consulta al equipo de soporte. "
            "También podés escribir a comercios@modo.com.ar "
            "con el asunto Tipo de integración / Nombre de tu tienda."
        ),
    }


BASE_TOOL_DEFINITIONS = {
    "derivar_humano": TOOL_DERIVAR_HUMANO,
}

BASE_TOOL_EXECUTORS = {
    "derivar_humano": execute_derivar_humano,
}
