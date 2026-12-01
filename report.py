
from typing import Any


def weighted_score(marks: list[dict[str, Any]]) -> float:
    score = 0.0

    for mark in marks:
        score = score + mark["got"] / mark["total"] * mark["weight"]

    return score


def build_report(rows: list[dict[str, Any]]) -> str:
    report = ""
    total_score = 0.0

    for student in rows:
        score = weighted_score(student["marks"])

        if score >= 85:
            grade = "A"
        elif score >= 70:
            grade = "B"
        elif score >= 50:
            grade = "C"
        else:
            grade = "F"

        report = report + student["id"] + " " + student["name"] + " " + str(round(score, 1)) + " " + grade + "\n"
        total_score = total_score + score

    if len(rows) > 0:
        average = total_score / len(rows)

        if average >= 85:
            average_grade = "A"
        elif average >= 70:
            average_grade = "B"
        elif average >= 50:
            average_grade = "C"
        else:
            average_grade = "F"

        report = report + "Class average " + str(round(average, 1)) + " " + average_grade + "\n"

    return report
