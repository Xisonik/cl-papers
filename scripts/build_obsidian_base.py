#!/usr/bin/env python3
"""Собрать заметку Obsidian из Robotics-RL-2026.xlsx.

Запуск из корня коллекции:
    python3 scripts/build_obsidian_base.py
"""

from __future__ import annotations

import re
from collections import OrderedDict
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "Robotics-RL-2026.xlsx"
OUT = ROOT / "База.md"

ARXIV = re.compile(r"arxiv\.org/(?:pdf|abs|html)/(\d{4}\.\d{4,5})(?:v\d+)?", re.I)


def squash(value) -> str:
    if value is None:
        return ""
    text = str(value).replace("\r", " ")
    text = text.replace("|", "\\|")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def link_text(value) -> str:
    text = squash(value)
    return text.replace("[", "〔").replace("]", "〕")


def year_of(value) -> str:
    if value is None or value == "":
        return ""
    if isinstance(value, float) and value == int(value):
        return str(int(value))
    if isinstance(value, int):
        return str(value)
    text = str(value).strip()
    if text.endswith(".0"):
        text = text[:-2]
    if text in {"Н/Д", "None"}:
        return ""
    return text


def clean_heading(text: str) -> str:
    text = squash(text)
    text = re.sub(r"\s+[—-]\s+\d+\s+запис\w+$", "", text)
    text = text.replace(" / ", " · ")
    return text.strip()


def target(cell) -> str:
    if cell.hyperlink and cell.hyperlink.target:
        return cell.hyperlink.target.strip()
    return ""


def url_keys(url: str) -> set[str]:
    if not url or not url.startswith(("http://", "https://")):
        return set()
    bare = url.split("#")[0].split("?")[0].rstrip("/").lower()
    keys = {bare}
    match = ARXIV.search(bare)
    if match:
        keys.add("arxiv:" + match.group(1))
    return keys


def md_link(label: str, dest: str) -> str:
    label = link_text(label) or "ссылка"
    if dest.startswith(("http://", "https://")):
        if any(ch in dest for ch in "() "):
            return f"[{label}](<{dest}>)"
        return f"[{label}]({dest})"
    return f"[{label}]({dest})"


def paper_id(path: str) -> str:
    match = re.search(r"(\d{3})-", Path(path).name)
    if not match:
        return ""
    return str(int(match.group(1)))


def h1(path: Path) -> str:
    if not path.is_file():
        return ""
    with path.open(encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if line.startswith("# "):
                return line[2:].strip()
    return ""


def brief(about, question) -> str:
    question_text = squash(question)
    if question_text and question_text != "Читать в браузере":
        return question_text
    for line in str(about or "").splitlines():
        line = line.strip()
        for prefix in ("Краткая идея:", "Основная идея:", "Проблематика:"):
            if line.startswith(prefix):
                return squash(line[len(prefix) :])
    for line in str(about or "").splitlines():
        line = line.strip()
        if line and not line.startswith("Область:"):
            return squash(line)
    return ""


def local_label(path: str) -> str:
    suffix = Path(path).suffix.lower()
    if suffix == ".pdf":
        return "pdf"
    if suffix in {".jpg", ".jpeg", ".png", ".webp"}:
        return "стр."
    return "файл"


def site_label(url: str) -> str:
    if "arxiv.org" in url.lower():
        return "arxiv"
    return "сайт"


def index_papers(ws) -> dict[str, str]:
    """Ключи URL и заголовка → относительный путь карточки."""
    index: dict[str, str] = {}
    for row in range(7, ws.max_row + 1):
        review = target(ws.cell(row, 8))
        if not review:
            continue
        for col in (2, 10):
            for key in url_keys(target(ws.cell(row, col))):
                index.setdefault(key, review)
        title = str(ws.cell(row, 1).value or "").split("\n")[0]
        index.setdefault("title:" + norm_title(title), review)
        full = h1(ROOT / review)
        if full:
            index.setdefault("title:" + norm_title(full), review)
    return index


def norm_title(text: str) -> str:
    return re.sub(r"[^a-z0-9а-яё]+", "", text.lower())


def lookup(index: dict[str, str], url: str, title: str) -> str:
    for key in url_keys(url):
        if key in index:
            return index[key]
    key = "title:" + norm_title(title)
    return index.get(key, "")


def work_cell(title: str, review: str, local: str, site: str) -> str:
    parts = []
    if review:
        parts.append(md_link(title or Path(review).stem, review))
    else:
        parts.append(link_text(title) or "—")
    if local and (ROOT / local).is_file():
        parts.append(md_link(local_label(local), local))
    if site:
        parts.append(md_link(site_label(site), site))
    return " · ".join(parts)


def table(headers: list[str], rows: list[list[str]]) -> str:
    align = ["---"] * len(headers)
    if headers and headers[0] == "№":
        align[0] = "---:"
        align[2] = "---:"
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(align) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def catalog(ws) -> tuple[str, int]:
    sections: OrderedDict[str, list[list[str]]] = OrderedDict()
    group = "7–53, до тематического каталога"
    for row in range(7, ws.max_row + 1):
        title_raw = ws.cell(row, 1).value
        if not title_raw:
            continue
        review = target(ws.cell(row, 8))
        first = str(title_raw).split("\n")[0].strip()
        if not review:
            if first == "Статья":
                group = ""
            elif "ТЕМАТИЧЕСКИЙ КАТАЛОГ" in first:
                continue
            else:
                group = clean_heading(first)
            continue
        about = str(ws.cell(row, 4).value or "")
        area = about.split("\n")[0].strip()
        if area.startswith(("Continual RL /", "Meta-RL /", "Exploration /")):
            group = area.split("/")[0].strip()
        elif "блоги" in group.lower() and "блоги" not in area.lower():
            group = "Дополнительные работы 196–207"
        elif not group:
            group = "Дополнительные работы 196–207"
        title = h1(ROOT / review) or first
        sections.setdefault(group, []).append(
            [
                paper_id(review),
                work_cell(
                    title,
                    review,
                    target(ws.cell(row, 9)),
                    target(ws.cell(row, 2)) or target(ws.cell(row, 10)),
                ),
                year_of(ws.cell(row, 6).value),
                squash(ws.cell(row, 7).value),
                brief(about, ws.cell(row, 13).value),
            ]
        )
    chunks = ["## Каталог работ", ""]
    toc = []
    total = 0
    for name, rows in sections.items():
        heading = f"{name} ({len(rows)})"
        toc.append(f"- [[#{heading}|{name}]]")
        chunks.append(f"### {heading}")
        chunks.append("")
        chunks.append(table(["№", "Работа", "Год", "Доступ", "Вопрос"], rows))
        chunks.append("")
        total += len(rows)
    return "\n".join(toc), "\n".join(chunks), total


def approaches(ws, index: dict[str, str]) -> str:
    rows = []
    for row in range(4, ws.max_row + 1):
        name = ws.cell(row, 1).value
        if not name:
            continue
        pub = target(ws.cell(row, 2))
        title = str(ws.cell(row, 2).value or name)
        review = lookup(index, pub, str(name))
        method = work_cell(str(name).split("\n")[0], review, "", pub if not review else "")
        if not review and pub:
            method = md_link(str(name).split("\n")[0], pub)
        code = target(ws.cell(row, 6))
        if code:
            method += " · " + md_link("код", code)
        rows.append(
            [
                method,
                year_of(ws.cell(row, 4).value),
                squash(ws.cell(row, 3).value),
                squash(ws.cell(row, 9).value),
                squash(ws.cell(row, 8).value),
            ]
        )
    body = table(["Метод", "Год", "Организация", "Данные", "Особенности"], rows)
    return f"## Подходы ({len(rows)})\n\n{body}\n", len(rows)


def datasets(ws, index: dict[str, str]) -> str:
    rows = []
    for row in range(4, ws.max_row + 1):
        name = ws.cell(row, 1).value
        if not name:
            continue
        pub = target(ws.cell(row, 2))
        data = target(ws.cell(row, 6))
        review = lookup(index, pub, str(name))
        label = str(name).split("\n")[0]
        if review:
            title = work_cell(label, review, "", "")
        elif pub:
            title = md_link(label, pub)
        else:
            title = link_text(label)
        resource = md_link("ресурс", data) if data else ""
        paper = md_link("статья", pub) if pub else ""
        rows.append(
            [
                title,
                year_of(ws.cell(row, 4).value),
                paper,
                resource,
                squash(ws.cell(row, 7).value),
            ]
        )
    body = table(["Набор", "Год", "Статья", "Данные", "Особенности"], rows)
    return f"## Датасеты ({len(rows)})\n\n{body}\n", len(rows)


def main() -> None:
    wb = openpyxl.load_workbook(XLSX)
    overview = wb["Обзор"]
    index = index_papers(overview)
    toc, catalog_md, n_papers = catalog(overview)
    approaches_md, n_methods = approaches(wb["Анализ подходов"], index)
    datasets_md, n_sets = datasets(wb["Анализ датасетов"], index)
    wb.close()

    note = f"""---
cssclasses:
  - base-table
---

# База

Три листа `Robotics-RL-2026.xlsx`: каталог, подходы и датасеты. Название в каталоге открывает карточку, `pdf` или `стр.` — локальный файл, `arxiv` или `сайт` — публикацию. Из карточки обратно ведёт панель обратных ссылок.

Широкая таблица видна в режиме чтения. Длина строки для этого хранилища не ограничена.

[[RL-2026|Карта направлений]] · [[Оглавление]]

## Разделы

{toc}
- [[#Подходы ({n_methods})|Подходы]]
- [[#Датасеты ({n_sets})|Датасеты]]

{catalog_md}
{approaches_md}
{datasets_md}
"""
    OUT.write_text(note, encoding="utf-8")
    linked = set(re.findall(r"\]\((reviews/[^)]+\.md)\)", note))
    on_disk = {f"reviews/{path.name}" for path in (ROOT / "reviews").glob("*.md")}
    missing = sorted(on_disk - linked)
    print(f"wrote {OUT.name}: papers {n_papers}, methods {n_methods}, datasets {n_sets}")
    print(f"review links {len(linked)}, reviews on disk {len(on_disk)}, not linked {len(missing)}")
    for item in missing:
        print(" ", item)


if __name__ == "__main__":
    main()
