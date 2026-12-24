# MODO — Bot de consultas

Bot de consultas para comercios e integraciones online de MODO.

Es un proyecto independiente, con la misma arquitectura de webhook + OpenRouter + ManyChat.

## Fuentes de conocimiento

- Documentación oficial scrapeada de [https://merchants.modo.com.ar/docs](https://merchants.modo.com.ar/docs)
- Casuísticas de `comercios.tsv`
- Casuísticas de `integraciones online.tsv`

La base queda en `knowledge/`:

- `knowledge/docs/` — un markdown por apartado oficial
- `knowledge/docs_corpus.md` — corpus completo
- `knowledge/casuisticas_comercios.md`
- `knowledge/casuisticas_integraciones_online.md`

## Cómo levantarlo

```bash
cp .env.example .env
# Completar OPENROUTER_API_KEY y DATABASE_URL
pip install -r requirements.txt
uvicorn main:app --reload --port 8002
```

Después abrí [http://localhost:8002/](http://localhost:8002/) para usar el chat de prueba.

Con Docker, en cualquier servidor o máquina con Docker:

```bash
cp .env.example .env
# Completar OPENROUTER_API_KEY y DATABASE_URL
docker compose up -d --build
```

Docker levanta Redis, el bot y el frontend juntos. El chat queda en `http://SERVIDOR:8002/`.

En el servidor con Traefik de Redlazo:

```bash
docker compose -f docker-compose.yml -f docker-compose.traefik.yml up -d --build
```

Ahí el bot queda publicado en `https://n8n.redlazo.com/modo/`. El archivo `.env` no se sube al repositorio: hay que crearlo en el servidor.

## Actualizar la documentación

```bash
python scripts/scrape_docs.py
python scripts/build_knowledge.py
```

## Probar una consulta

```bash
curl -X POST http://localhost:8002/webhook \
  -H "Content-Type: application/json" \
  -d "{
    \"client_id\": \"modo\",
    \"user_id\": \"+5491155551234\",
    \"conversacion_id\": \"conv_modo_001\",
    \"message\": \"Como obtengo las credenciales de testing?\"
  }"
```

Luego:

```bash
curl http://localhost:8002/response/conv_modo_001
```

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/webhook` | Recibe el mensaje |
| POST | `/webhook_v2` | Mismo flujo, compatible con el bot anterior |
| GET | `/response/{conversacion_id}` | ManyChat consulta la última respuesta |
| POST | `/chat` | Chat de prueba del frontend |
| GET | `/` | Frontend para enviar consultas |
| GET | `/health` | Health check |
| GET | `/clients` | Lista el cliente `modo` |

## Cliente cargado

- `client_id`: `modo`
- Tools: `buscar_documentacion`, `derivar_humano`
