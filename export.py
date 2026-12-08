
import json
from typing import Any


def export_report(rows: list[dict[str, Any]], fmt: str, path: str) -> None:
    if fmt == "csv":
        lines = ["id,name,percentage"]
        for row in rows:
            lines.append(f"{row['id']},{row['name']},{row['percentage']}")
        text = "\n".join(lines) + "\n"
    elif fmt == "json":
        text = json.dumps(rows, indent=2) + "\n"
    else:
        raise ValueError(f"unknown format: {fmt}")

    with open(path, "w", encoding="utf8") as f:
        f.write(text)
