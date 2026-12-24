"""
Scrapea la documentación pública de MODO merchants y la guarda en knowledge/.
Fuente: https://merchants.modo.com.ar/docs
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"
DOCS_DIR = KNOWLEDGE / "docs"
INDEX_PATH = KNOWLEDGE / "docs_index.json"
CORPUS_PATH = KNOWLEDGE / "docs_corpus.md"

DOCS_DATA_URL = "https://merchants.modo.com.ar/docs.data"
PAGE_DATA_URL = "https://merchants.modo.com.ar/docs/{id}.data"
CONFLUENCE_URL = (
    "https://play-sistemico.atlassian.net/wiki/rest/api/content/{id}"
    "?expand=body.view,version"
)
UA = "Mozilla/5.0 (compatible; MODO-knowledge-bot/1.0)"

SENTINELS = {
    -1: None,
    -2: float("nan"),
    -3: float("-inf"),
    -4: -0.0,
    -5: None,
    -6: float("inf"),
    -7: None,
}


def fetch(url: str, retries: int = 3) -> bytes:
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.read()
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            time.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"No se pudo descargar {url}: {last_err}")


def decode_turbo(text: str):
    values = json.loads(text.split("\n", 1)[0])
    memo = {}

    def resolve(i):
        if isinstance(i, int) and i < 0:
            return SENTINELS.get(i)
        if i in memo:
            return memo[i]
        raw = values[i]
        if isinstance(raw, dict):
            out = {}
            memo[i] = out
            for k, v in raw.items():
                key = resolve(int(k[1:])) if isinstance(k, str) and k.startswith("_") else k
                out[key] = resolve(v) if isinstance(v, int) else v
            return out
        if isinstance(raw, list):
            if (
                len(raw) >= 2
                and isinstance(raw[0], str)
                and raw[0] in {"D", "S", "P", "E", "N", "B", "R", "M", "U", "Y", "Z"}
            ):
                tag = raw[0]
                if tag == "D":
                    ref = raw[1]
                    out = values[ref] if isinstance(ref, int) and ref >= 0 else ref
                    memo[i] = out
                    return out
            out = []
            memo[i] = out
            for x in raw:
                out.append(resolve(x) if isinstance(x, int) else x)
            return out
        memo[i] = raw
        return raw

    return resolve(0)


def walk(node, path, pages):
    if not isinstance(node, dict):
        return
    label = (node.get("label") or "").strip()
    uid = node.get("id")
    current = path + ([label] if label else [])
    if uid:
        pages.append(
            {
                "id": uid,
                "label": label,
                "confluenceId": node.get("confluenceId"),
                "link": node.get("link"),
                "type": node.get("type"),
                "path": " / ".join(current),
                "updated_at": node.get("updated_at"),
                "url": f"https://merchants.modo.com.ar/docs/{uid}",
            }
        )
    for child_key in ("subcategories", "children", "childs"):
        children = node.get(child_key) or []
        if isinstance(children, list):
            for child in children:
                walk(child, current, pages)


class HTMLToMarkdown(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.href_stack: list[str] = []
        self.list_stack: list[str] = []
        self.in_pre = False
        self.in_code = False
        self.skip = 0
        self.table_rows: list[list[str]] = []
        self.current_row: list[str] | None = None
        self.current_cell: list[str] | None = None
        self.in_table = False

    def handle_starttag(self, tag, attrs):
        attrs_d = dict(attrs)
        if tag in {"script", "style"}:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.parts.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "p":
            self.parts.append("\n\n")
        elif tag == "br":
            self.parts.append("\n")
        elif tag == "hr":
            self.parts.append("\n\n---\n\n")
        elif tag in {"strong", "b"}:
            self.parts.append("**")
        elif tag in {"em", "i"}:
            self.parts.append("*")
        elif tag == "a":
            self.href_stack.append(attrs_d.get("href") or "")
            self.parts.append("[")
        elif tag == "ul":
            self.list_stack.append("ul")
            self.parts.append("\n")
        elif tag == "ol":
            self.list_stack.append("ol")
            self.parts.append("\n")
        elif tag == "li":
            indent = "  " * max(0, len(self.list_stack) - 1)
            bullet = "- " if not self.list_stack or self.list_stack[-1] == "ul" else "1. "
            self.parts.append(f"\n{indent}{bullet}")
        elif tag == "pre":
            self.in_pre = True
            self.parts.append("\n\n```\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = True
            self.parts.append("`")
        elif tag == "table":
            self.in_table = True
            self.table_rows = []
        elif tag == "tr" and self.in_table:
            self.current_row = []
        elif tag in {"td", "th"} and self.in_table:
            self.current_cell = []
        elif tag == "img":
            alt = attrs_d.get("alt") or "imagen"
            src = attrs_d.get("src") or ""
            if src:
                self.parts.append(f"\n![{alt}]({src})\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"} and self.skip:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag in {"strong", "b"}:
            self.parts.append("**")
        elif tag in {"em", "i"}:
            self.parts.append("*")
        elif tag == "a":
            href = self.href_stack.pop() if self.href_stack else ""
            self.parts.append(f"]({href})" if href else "]")
        elif tag in {"ul", "ol"} and self.list_stack:
            self.list_stack.pop()
            self.parts.append("\n")
        elif tag == "pre":
            self.in_pre = False
            self.parts.append("\n```\n\n")
        elif tag == "code" and self.in_code:
            self.in_code = False
            self.parts.append("`")
        elif tag in {"td", "th"} and self.in_table and self.current_cell is not None:
            cell = re.sub(r"\s+", " ", "".join(self.current_cell)).strip()
            if self.current_row is not None:
                self.current_row.append(cell)
            self.current_cell = None
        elif tag == "tr" and self.in_table and self.current_row is not None:
            self.table_rows.append(self.current_row)
            self.current_row = None
        elif tag == "table" and self.in_table:
            self.in_table = False
            if self.table_rows:
                header = self.table_rows[0]
                self.parts.append("\n\n| " + " | ".join(header) + " |\n")
                self.parts.append("| " + " | ".join("---" for _ in header) + " |\n")
                for row in self.table_rows[1:]:
                    padded = row + [""] * (len(header) - len(row))
                    self.parts.append("| " + " | ".join(padded[: len(header)]) + " |\n")
                self.parts.append("\n")
            self.table_rows = []

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_table and self.current_cell is not None:
            self.current_cell.append(data)
            return
        self.parts.append(data)

    def markdown(self) -> str:
        text = "".join(self.parts)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()


def html_to_markdown(html: str) -> str:
    if not html:
        return ""
    parser = HTMLToMarkdown()
    parser.feed(html)
    parser.close()
    return parser.markdown()


def slugify(text: str) -> str:
    text = text.lower().strip()
    repl = {
        "á": "a",
        "é": "e",
        "í": "i",
        "ó": "o",
        "ú": "u",
        "ñ": "n",
        "ü": "u",
        "¿": "",
        "?": "",
        "/": "-",
    }
    for a, b in repl.items():
        text = text.replace(a, b)
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:80] or "pagina"


def extract_page_payload(decoded: dict) -> dict:
    # single-fetch shape: { root: { data }, routes/docs.$docId/route: { data } }
    if not isinstance(decoded, dict):
        return {}
    for key, value in decoded.items():
        if isinstance(value, dict) and "data" in value and isinstance(value["data"], dict):
            data = value["data"]
            if "htmlContent" in data or "title" in data:
                return data
        if isinstance(value, dict) and ("htmlContent" in value or "title" in value):
            return value
    return {}


def fetch_confluence_html(confluence_id: str) -> tuple[str, str]:
    raw = fetch(CONFLUENCE_URL.format(id=confluence_id))
    payload = json.loads(raw.decode("utf-8"))
    title = payload.get("title") or ""
    html = (((payload.get("body") or {}).get("view") or {}).get("value")) or ""
    return title, html


def fetch_docs_html(page_id: str) -> tuple[str, str]:
    raw = fetch(PAGE_DATA_URL.format(id=page_id)).decode("utf-8", errors="ignore")
    decoded = decode_turbo(raw)
    data = extract_page_payload(decoded)
    return data.get("title") or "", data.get("htmlContent") or ""


def main():
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    print("Descargando índice de docs...")
    tree = decode_turbo(fetch(DOCS_DATA_URL).decode("utf-8", errors="ignore"))
    categories = (((tree.get("root") or {}).get("data") or {}).get("categories")) or []
    pages = []
    for cat in categories:
        walk(cat, [], pages)
    print(f"Páginas encontradas: {len(pages)}")

    corpus_parts = [
        "# Documentación oficial MODO — Integraciones ecommerce\n",
        "Fuente: https://merchants.modo.com.ar/docs\n",
    ]
    saved = []

    for i, page in enumerate(pages, 1):
        title = page["label"]
        html = ""
        source = ""
        try:
            if page.get("confluenceId") and str(page["confluenceId"]).isdigit():
                c_title, html = fetch_confluence_html(str(page["confluenceId"]))
                title = title or c_title
                source = "confluence"
            if not html:
                d_title, html = fetch_docs_html(page["id"])
                title = title or d_title
                source = "merchants"
        except Exception as exc:  # noqa: BLE001
            print(f"[{i}/{len(pages)}] ERROR {page['path']}: {exc}")
            html = ""
            source = "error"

        md = html_to_markdown(html)
        filename = f"{i:03d}-{slugify(page['path'])}.md"
        body = [
            f"# {page['path']}",
            "",
            f"- URL: {page['url']}",
            f"- Título: {title}",
            f"- Actualizado: {page.get('updated_at') or 'n/d'}",
            "",
            md or "_Sin contenido textual en esta página (índice o contenedor)._",
            "",
        ]
        (DOCS_DIR / filename).write_text("\n".join(body), encoding="utf-8")
        page_record = {**page, "file": f"docs/{filename}", "chars": len(md), "source": source}
        saved.append(page_record)
        corpus_parts.append(f"\n\n## {page['path']}\n")
        corpus_parts.append(f"URL: {page['url']}\n\n")
        corpus_parts.append(md or "_Sin contenido textual._")
        print(f"[{i}/{len(pages)}] {page['path']} ({len(md)} chars, {source})")
        time.sleep(0.15)

    INDEX_PATH.write_text(json.dumps(saved, ensure_ascii=False, indent=2), encoding="utf-8")
    CORPUS_PATH.write_text("".join(corpus_parts), encoding="utf-8")
    print(f"Listo. Índice: {INDEX_PATH}")
    print(f"Corpus: {CORPUS_PATH}")


if __name__ == "__main__":
    main()
