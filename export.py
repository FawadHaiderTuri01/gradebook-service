
import json
from typing import Any


def to_csv(rows: list[dict[str, Any]]) -> str:
    lines = ["id,name,percentage"]
    for row in rows:
        lines.append(f"{row['id']},{row['name']},{row['percentage']}")
    return "\n".join(lines) + "\n"


def to_json(rows: list[dict[str, Any]]) -> str:
    return json.dumps(rows, indent=2) + "\n"

def to_text(rows: list[dict[str, Any]]) -> str:
    lines = []

    for row in rows:
        lines.append(f"{row['id']} {row['name']} {row['percentage']}")

    return "\n".join(lines) + "\n"

FORMATTERS = {
    "csv": to_csv,
    "json": to_json,
    "text": to_text,
}



def render(rows: list[dict[str, Any]], fmt: str) -> str:
    formatter = FORMATTERS.get(fmt)

    if formatter is None:
        raise ValueError(f"unknown format: {fmt}")

    return formatter(rows)

def write_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf8") as f:
        f.write(text)

def export_report(
    rows: list[dict[str, Any]],
    fmt: str,
    path: str,
    write=write_file,
) -> None:
    write(path, render(rows, fmt))