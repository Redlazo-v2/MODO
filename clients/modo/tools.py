"""
Tools del bot de consultas MODO.
"""
from services.knowledge import search_knowledge

TOOL_DEFINITIONS = {
    "buscar_documentacion": {
        "type": "function",
        "name": "buscar_documentacion",
        "description": (
            "Busca en la documentación oficial de MODO merchants y en las casuísticas "
            "internas de comercios e integraciones online. Usala siempre antes de responder "
            "consultas técnicas, de integración, testing, plugins, credenciales, webhooks o pagos."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "consulta": {
                    "type": "string",
                    "description": "Pregunta o palabras clave a buscar",
                }
            },
            "required": ["consulta"],
        },
    }
}


async def execute_buscar_documentacion(args: dict) -> dict:
    consulta = (args.get("consulta") or "").strip()
    results = search_knowledge(consulta, limit=5)
    if not results:
        return {
            "encontrado": False,
            "consulta": consulta,
            "resultados": [],
            "mensaje": "No se encontraron fragmentos relevantes en la base de conocimiento.",
        }
    return {
        "encontrado": True,
        "consulta": consulta,
        "resultados": results,
    }


TOOL_EXECUTORS = {
    "buscar_documentacion": execute_buscar_documentacion,
}
