"""Completa páginas índice y convierte las casuísticas TSV a markdown."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"
INDEX_PATH = KNOWLEDGE / "docs_index.json"
DOCS_DIR = KNOWLEDGE / "docs"
FUENTES = KNOWLEDGE / "fuentes"


def fill_index_pages():
    pages = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    by_path = {p["path"]: p for p in pages}
    filled = 0
    for page in pages:
        if page.get("chars", 0) > 0:
            continue
        children = [
            other
            for other in pages
            if other["path"].startswith(page["path"] + " / ")
            and other["path"].count(" / ") == page["path"].count(" / ") + 1
        ]
        file_path = KNOWLEDGE / page["file"]
        lines = [
            f"# {page['path']}",
            "",
            f"- URL: {page['url']}",
            f"- Título: {page['label']}",
            "",
            "Esta página es un índice de la documentación oficial. Los apartados incluidos son:",
            "",
        ]
        if children:
            for child in children:
                lines.append(f"- [{child['label']}]({child['url']})")
        else:
            lines.append("- Consultar los subapartados de esta sección en la documentación oficial.")
        lines.append("")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        page["chars"] = len("\n".join(lines))
        page["source"] = "indice"
        filled += 1
    INDEX_PATH.write_text(json.dumps(pages, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Páginas índice completadas: {filled}")


def tsv_to_markdown(tsv_path: Path, title: str, out_path: Path):
    with tsv_path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        rows = list(reader)
    parts = [f"# {title}", "", f"Fuente interna: `{tsv_path.name}`", ""]
    current_cat = None
    for row in rows:
        cat = (row.get("Categoría Principal") or "").strip()
        sub = (row.get("Subcategoría / Casuística") or "").strip()
        desc = (row.get("Descripción del Problema / Consulta") or "").strip()
        sol = (row.get("Impacto / Solución Frecuente") or "").strip()
        if cat != current_cat:
            parts.append(f"## {cat}")
            parts.append("")
            current_cat = cat
        parts.append(f"### {sub}")
        parts.append("")
        parts.append(f"**Consulta:** {desc}")
        parts.append("")
        parts.append(f"**Solución frecuente:** {sol}")
        parts.append("")
    out_path.write_text("\n".join(parts), encoding="utf-8")
    print(f"Escrito {out_path} ({len(rows)} casos)")


def rebuild_corpus():
    pages = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    parts = [
        "# Documentación oficial MODO — Integraciones ecommerce\n",
        "Fuente: https://merchants.modo.com.ar/docs\n",
    ]
    for page in pages:
        content = (KNOWLEDGE / page["file"]).read_text(encoding="utf-8")
        parts.append("\n\n" + content)
    (KNOWLEDGE / "docs_corpus.md").write_text("".join(parts), encoding="utf-8")
    print("Corpus regenerado")


if __name__ == "__main__":
    fill_index_pages()
    tsv_to_markdown(
        FUENTES / "comercios.tsv",
        "Casuísticas de comercios MODO",
        KNOWLEDGE / "casuisticas_comercios.md",
    )
    tsv_to_markdown(
        FUENTES / "integraciones_online.tsv",
        "Casuísticas de integraciones online MODO",
        KNOWLEDGE / "casuisticas_integraciones_online.md",
    )
    rebuild_corpus()
