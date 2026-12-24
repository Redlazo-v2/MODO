"""
Búsqueda simple sobre la base de conocimiento local de MODO.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).resolve().parents[1] / "knowledge"

STOPWORDS = {
    "a", "al", "como", "con", "de", "del", "el", "en", "es", "la", "las", "lo",
    "los", "me", "mi", "para", "por", "que", "se", "si", "su", "sus", "un", "una",
    "y", "o", "the", "of", "to", "en", "qué", "cómo", "cuál", "cual",
}


def _normalize(text: str) -> str:
    text = text.lower()
    repl = str.maketrans("áéíóúüñ", "aeiouun")
    return text.translate(repl)


def _tokens(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9_]{2,}", _normalize(text))
    kept = []
    for w in words:
        if w in STOPWORDS:
            continue
        if len(w) >= 3 or any(ch.isdigit() for ch in w) or w in {"qr", "v1", "v2"}:
            kept.append(w)
    return kept


@lru_cache
def load_documents() -> list[dict]:
    docs: list[dict] = []
    index_path = KNOWLEDGE_DIR / "docs_index.json"
    if index_path.exists():
        index = json.loads(index_path.read_text(encoding="utf-8"))
        for item in index:
            file_path = KNOWLEDGE_DIR / item["file"]
            if not file_path.exists():
                continue
            content = file_path.read_text(encoding="utf-8")
            docs.append(
                {
                    "id": item.get("id"),
                    "title": item.get("path") or item.get("label"),
                    "url": item.get("url"),
                    "source": "docs_oficiales",
                    "content": content,
                }
            )

    extras = [
        ("casuisticas_comercios.md", "Casuísticas de comercios", "casuisticas"),
        ("casuisticas_integraciones_online.md", "Casuísticas de integraciones online", "casuisticas"),
    ]
    for filename, title, source in extras:
        path = KNOWLEDGE_DIR / filename
        if not path.exists():
            continue
        content = path.read_text(encoding="utf-8")
        docs.append(
            {
                "id": filename,
                "title": title,
                "url": None,
                "source": source,
                "content": content,
            }
        )
        current_title = title
        current_lines: list[str] = []
        for line in content.splitlines():
            if line.startswith("### "):
                if current_lines:
                    docs.append(
                        {
                            "id": f"{filename}:{current_title}",
                            "title": f"{title} / {current_title}",
                            "url": None,
                            "source": source,
                            "content": "\n".join(current_lines).strip(),
                        }
                    )
                current_title = line[4:].strip()
                current_lines = [line]
            elif current_lines:
                current_lines.append(line)
        if current_lines:
            docs.append(
                {
                    "id": f"{filename}:{current_title}",
                    "title": f"{title} / {current_title}",
                    "url": None,
                    "source": source,
                    "content": "\n".join(current_lines).strip(),
                }
            )
    return docs


def _snippet(content: str, query_tokens: list[str], max_chars: int = 1400) -> str:
    if len(content) <= max_chars:
        return content
    norm = _normalize(content)
    best_pos = 0
    best_hits = -1
    window = 900
    step = 250
    for start in range(0, max(1, len(content) - window), step):
        chunk = norm[start : start + window]
        hits = sum(chunk.count(tok) for tok in query_tokens)
        if hits > best_hits:
            best_hits = hits
            best_pos = start
    snippet = content[best_pos : best_pos + max_chars].strip()
    if best_pos > 0:
        snippet = "..." + snippet
    if best_pos + max_chars < len(content):
        snippet = snippet + "..."
    return snippet


def search_knowledge(query: str, limit: int = 5, source: str | None = None) -> list[dict]:
    query_tokens = _tokens(query)
    if not query_tokens:
        query_tokens = _tokens(query + " modo")
    scored = []
    phrase = _normalize(query).strip()
    for doc in load_documents():
        if source and doc["source"] != source:
            continue
        haystack = _normalize(doc["title"] + "\n" + doc["content"])
        score = 0
        if phrase and phrase in haystack:
            score += 12
        title_norm = _normalize(doc["title"] or "")
        for tok in query_tokens:
            score += haystack.count(tok)
            if tok in title_norm:
                score += 4
        if score <= 0:
            continue
        scored.append((score, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    results = []
    for score, doc in scored[:limit]:
        results.append(
            {
                "score": score,
                "title": doc["title"],
                "url": doc["url"],
                "source": doc["source"],
                "excerpt": _snippet(doc["content"], query_tokens),
            }
        )
    return results
