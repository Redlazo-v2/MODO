"""
Servicio de OpenRouter usando Chat Completions API con tool loop.
Stateless: reconstruye el historial completo en cada request.
"""
import logging
from openai import AsyncOpenAI

from config import get_settings
from services.tools import execute_tool

logger = logging.getLogger(__name__)
settings = get_settings()

client = AsyncOpenAI(
    api_key=settings.openrouter_api_key,
    base_url=settings.openrouter_base_url,
    default_headers={
        "HTTP-Referer": "https://merchants.modo.com.ar",
        "X-Title": "MODO Consultas Bot",
    },
)

MAX_TOOL_ITERATIONS = 10


def build_messages(system_prompt: str, history: list[dict], new_content: str | list[dict]) -> list[dict]:
    messages = []

    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})

    for msg in history:
        role = msg.get("role")
        if role in ("user", "assistant"):
            messages.append({"role": role, "content": msg.get("content", "")})
        elif role == "function_call":
            messages.append({
                "role": "assistant",
                "content": None,
                "tool_calls": [{
                    "id": msg.get("tool_call_id", ""),
                    "type": "function",
                    "function": {
                        "name": msg.get("tool_name", ""),
                        "arguments": msg.get("arguments", "{}"),
                    },
                }],
            })
        elif role == "function_call_output":
            messages.append({
                "role": "tool",
                "tool_call_id": msg.get("tool_call_id", ""),
                "content": msg.get("content", "{}"),
            })

    messages.append({"role": "user", "content": new_content})
    return messages


def _format_tools(tools: list[dict]) -> list[dict]:
    formatted = []
    for t in tools:
        if t.get("type") == "function" and "function" not in t:
            formatted.append({
                "type": "function",
                "function": {
                    "name": t["name"],
                    "description": t.get("description", ""),
                    "parameters": t.get("parameters", {}),
                },
            })
        else:
            formatted.append(t)
    return formatted


async def call_openrouter(
    model: str,
    system_prompt: str,
    history: list[dict],
    new_message: str,
    tools: list[dict],
    client_id: str = "",
    new_content: str | list[dict] | None = None,
    has_audio: bool = False,
    conversation_id: str = "",
) -> tuple[str, list[dict]]:
    if has_audio:
        model = "openai/gpt-4o-audio-preview"
        logger.info(f"[openrouter] Audio detectado, usando modelo {model}")

    content_for_api = new_content if new_content is not None else new_message
    messages = build_messages(system_prompt, history, content_for_api)
    new_messages = [{"role": "user", "content": new_message}]
    formatted_tools = _format_tools(tools) if tools else None
    iteration = 0

    while iteration < MAX_TOOL_ITERATIONS:
        iteration += 1
        logger.info(f"[openrouter] iter={iteration}, model={model}, client={client_id}")

        request_params = {
            "model": model,
            "messages": messages,
            "max_tokens": 4096,
        }
        if formatted_tools:
            request_params["tools"] = formatted_tools
            request_params["tool_choice"] = "auto"

        resp = await client.chat.completions.create(**request_params)
        choice = resp.choices[0]
        msg = choice.message

        logger.info(f"[openrouter] finish_reason={choice.finish_reason}")

        if not msg.tool_calls:
            final_text = msg.content or "Sin respuesta del modelo."
            new_messages.append({"role": "assistant", "content": final_text})

            if resp.usage:
                logger.info(f"[openrouter] tokens: in={resp.usage.prompt_tokens}, out={resp.usage.completion_tokens}")

            return final_text, new_messages

        assistant_msg = {"role": "assistant", "content": msg.content, "tool_calls": []}
        for tc in msg.tool_calls:
            assistant_msg["tool_calls"].append({
                "id": tc.id,
                "type": "function",
                "function": {"name": tc.function.name, "arguments": tc.function.arguments},
            })
        messages.append(assistant_msg)

        for tc in msg.tool_calls:
            tool_name = tc.function.name
            arguments = tc.function.arguments

            logger.info(f"[openrouter] tool_call: {tool_name}({arguments})")

            new_messages.append({
                "role": "function_call",
                "tool_call_id": tc.id,
                "tool_name": tool_name,
                "arguments": arguments,
                "content": arguments,
            })

            result = await execute_tool(client_id, tool_name, arguments, conversation_id)

            new_messages.append({
                "role": "function_call_output",
                "tool_call_id": tc.id,
                "content": result,
            })

            messages.append({
                "role": "tool",
                "tool_call_id": tc.id,
                "content": result,
            })

    logger.warning(f"[openrouter] Max iterations ({MAX_TOOL_ITERATIONS}) reached")
    fallback = "Lo siento, no pude completar la consulta. Por favor, intentá de nuevo."
    new_messages.append({"role": "assistant", "content": fallback})
    return fallback, new_messages
