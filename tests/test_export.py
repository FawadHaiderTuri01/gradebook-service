
from pathlib import Path
from typing import Any

import pytest

from export import export_report

ROWS: list[dict[str, Any]] = [
    {"id": "S1", "name": "Ayesha", "percentage": 84.0},
    {"id": "S2", "name": "Bilal", "percentage": 40.0},
]

def test_csv_export(tmp_path: Path) -> None:
    path = tmp_path / "report.csv"
    export_report(ROWS, "csv", str(path))
    assert path.read_text(encoding="utf8") == (
        "id,name,percentage\n"
        "S1,Ayesha,84.0\n"
        "S2,Bilal,40.0\n"
    )
def test_json_export(tmp_path: Path) -> None:
    path = tmp_path / "report.json"
    export_report(ROWS, "json", str(path))
    assert path.read_text(encoding="utf8").startswith('[\n  {\n    "id": "S1"')

def test_unknown_format_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "report.xml"
    with pytest.raises(ValueError, match="unknown format"):
        export_report(ROWS, "xml", str(path))
    assert not path.exists()

def test_text_export(tmp_path: Path) -> None:
    path = tmp_path / "report.txt"
    export_report(ROWS, "text", str(path))

    assert path.read_text(encoding="utf8") == (
        "S1 Ayesha 84.0\n"
        "S2 Bilal 40.0\n"
    )

def test_csv_export_uses_writer() -> None:
    calls = []

    def fake_writer(path: str, text: str) -> None:
        calls.append((path, text))

    export_report(ROWS, "csv", "report.csv", fake_writer)

    assert calls == [
        ("report.csv", "id,name,percentage\nS1,Ayesha,84.0\nS2,Bilal,40.0\n")
    ]


def test_unknown_format_does_not_write() -> None:
    calls = []

    def fake_writer(path: str, text: str) -> None:
        calls.append((path, text))

    try:
        export_report(ROWS, "xml", "report.xml", fake_writer)
    except ValueError:
        pass

    assert calls == []