
from typing import Any

from report import build_report


ROWS: list[dict[str, Any]] = [
    {
        "id": "S1",
        "name": "Ayesha",
        "marks": [
            {"weight": 40, "total": 20, "got": 15},
            {"weight": 60, "total": 100, "got": 90},
        ],
    },
    {
        "id": "S2",
        "name": "Bilal",
        "marks": [
            {"weight": 100, "total": 50, "got": 20}
        ],
    },
]


def test_report_for_two_students() -> None:
    assert build_report(ROWS) == (
        "S1 Ayesha 84.0 B\n"
        "S2 Bilal 40.0 F\n"
        "Class average 62.0 C\n"
    )


def test_no_students_gives_an_empty_report() -> None:
    assert build_report([]) == ""


def test_student_without_marks_scores_zero() -> None:
    rows: list[dict[str, Any]] = [
        {"id": "S3", "name": "Chen", "marks": []}
    ]
    assert build_report(rows) == "S3 Chen 0.0 F\nClass average 0.0 F\n"


def one_student(score: float) -> str:
    rows: list[dict[str, Any]] = [
        {
            "id": "S9",
            "name": "Test",
            "marks": [
                {"weight": 100, "total": 100, "got": score}
            ],
        }
    ]
    return build_report(rows).split("\n")[0]


def test_grade_boundaries() -> None:
    assert one_student(85).endswith(" A")
    assert one_student(84).endswith(" B")
    assert one_student(70).endswith(" B")
    assert one_student(69).endswith(" C")
    assert one_student(50).endswith(" C")
    assert one_student(49).endswith(" F")
