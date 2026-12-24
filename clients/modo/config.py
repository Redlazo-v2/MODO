"""
Configuración del cliente MODO.
El system_prompt se carga automáticamente desde prompt.md.
"""

CLIENT_CONFIG = {
    "client_id": "modo",
    "nombre": "MODO Integraciones",
    "modelo": "openai/gpt-6-luna",
    "tools_config": {
        "enabled_tools": ["buscar_documentacion", "derivar_humano"],
    },
}
