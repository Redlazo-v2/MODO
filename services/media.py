"""
Servicio de procesamiento de medios (imágenes y audios).
Detecta URLs de medios en mensajes y prepara contenido multimodal
para OpenRouter (image_url + input_audio).
Usa FFmpeg para convertir cualquier audio a MP3.
"""
import base64
import re
import logging
import httpx
import subprocess
import tempfile
import os

logger = logging.getLogger(__name__)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"}
AUDIO_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".opus", ".oga", ".amr", ".aac", ".flac"}

# Todos los audios se convierten a MP3 para OpenRouter
AUDIO_FORMAT_MAP = {
    ".mp3": "mp3",
    ".wav": "mp3",
    ".ogg": "mp3",
    ".m4a": "mp3",
    ".opus": "mp3",
    ".oga": "mp3",
    ".amr": "mp3",
    ".aac": "mp3",
    ".flac": "mp3",
}

URL_PATTERN = re.compile(r'(https?://[^\s<>"\']+)', re.IGNORECASE)


def _get_extension(url: str) -> str:
    """Extrae la extensión del archivo de una URL (sin query params)."""
    path = url.split("?")[0].split("#")[0]
    dot_idx = path.rfind(".")
    if dot_idx == -1:
        return ""
    return path[dot_idx:].lower()


def classify_urls(message: str) -> tuple[str, list[str], list[str]]:
    """
    Analiza el mensaje y extrae URLs de imágenes y audios.
    Retorna (texto_limpio, image_urls, audio_urls).
    """
    urls = URL_PATTERN.findall(message)
    image_urls = []
    audio_urls = []
    text = message

    for url in urls:
        ext = _get_extension(url)
        if ext in IMAGE_EXTENSIONS:
            image_urls.append(url)
            text = text.replace(url, "").strip()
        elif ext in AUDIO_EXTENSIONS:
            audio_urls.append(url)
            text = text.replace(url, "").strip()

    return text, image_urls, audio_urls


async def _download_and_encode_audio(audio_url: str) -> tuple[str, str] | None:
    """Descarga un audio, lo convierte a MP3 con FFmpeg y devuelve base64."""
    try:
        ext = _get_extension(audio_url)
        if ext not in AUDIO_EXTENSIONS:
            logger.warning(f"[media] Formato de audio no soportado: {ext}")
            return None

        logger.info(f"[media] Descargando audio: {audio_url}")
        async with httpx.AsyncClient(timeout=30) as http:
            resp = await http.get(audio_url)
            resp.raise_for_status()

        # Guardar archivo original temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as temp_original:
            temp_original.write(resp.content)
            temp_original_path = temp_original.name

        # Archivo convertido MP3
        temp_mp3_path = temp_original_path + ".mp3"

        try:
            logger.info(f"[media] Convirtiendo a MP3 con FFmpeg...")
            subprocess.run(
                ["ffmpeg", "-y", "-i", temp_original_path, "-ar", "16000", "-ac", "1", "-c:a", "libmp3lame", temp_mp3_path],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

            # Leer el MP3 convertido
            with open(temp_mp3_path, 'rb') as mp3_file:
                mp3_data = mp3_file.read()

            b64 = base64.b64encode(mp3_data).decode("utf-8")
            logger.info(f"[media] Audio convertido: {len(mp3_data)} bytes MP3 -> base64")
            return b64, "mp3"

        finally:
            # Limpiar archivos temporales
            if os.path.exists(temp_original_path):
                os.unlink(temp_original_path)
            if os.path.exists(temp_mp3_path):
                os.unlink(temp_mp3_path)

    except subprocess.CalledProcessError as e:
        logger.error(f"[media] Error convirtiendo audio {audio_url}: {e}")
        return None
    except Exception as e:
        logger.error(f"[media] Error procesando audio {audio_url}: {e}")
        return None


async def process_message_media(message: str) -> tuple[str | list[dict], bool, bool]:
    """
    Procesa un mensaje detectando medios.
    
    Retorna:
        - content: str simple o list[dict] multimodal para OpenRouter
        - has_media: True si se detectaron imágenes o audios
        - has_audio: True si se detectaron audios específicamente
    """
    text, image_urls, audio_urls = classify_urls(message)

    # Si no hay medios, devolver texto original
    if not image_urls and not audio_urls:
        return message, False, False

    # Construir contenido multimodal
    content_parts = []

    if text:
        content_parts.append({"type": "text", "text": text})

    # Agregar imágenes como image_url
    for url in image_urls:
        logger.info(f"[media] Imagen detectada: {url}")
        content_parts.append({
            "type": "image_url",
            "image_url": {"url": url},
        })

    # Agregar audios como input_audio (base64)
    for url in audio_urls:
        result = await _download_and_encode_audio(url)
        if result:
            b64_data, fmt = result
            content_parts.append({
                "type": "input_audio",
                "input_audio": {
                    "data": b64_data,
                    "format": fmt,
                },
            })
        else:
            content_parts.append({
                "type": "text",
                "text": "[No se pudo procesar un audio enviado]",
            })

    return content_parts, True, bool(audio_urls)
