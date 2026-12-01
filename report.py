
from typing import Any


GRADE_A = 85
GRADE_B = 70
GRADE_C = 50


def weighted_score(marks: list[dict[str, Any]]) -> float:
    score = 0.0

    for mark in marks:
        score = score + mark["got"] / mark["total"] * mark["weight"]

    return score


def letter_grade(score: float) -> str:
    if score >= GRADE_A:
        return "A"
    elif score >= GRADE_B:
        return "B"
    elif score >= GRADE_C:
        return "C"
    else:
        return "F"


def build_report(rows: list[dict[str, Any]]) -> str:
    report = ""
    total_score = 0.0

    for student in rows:
        score = weighted_score(student["marks"])
        grade = letter_grade(score)

        report = report + student["id"] + " " + student["name"] + " " + str(round(score, 1)) + " " + grade + "\n"
        total_score = total_score + score

    if len(rows) > 0:
        average = total_score / len(rows)
        average_grade = letter_grade(average)

        report = report + "Class average " + str(round(average, 1)) + " " + average_grade + "\n"

    return report
