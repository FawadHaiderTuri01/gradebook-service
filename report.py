
from typing import Any


def build_report(rows: list[dict[str, Any]]) -> str:
    text = ""
    sum_all = 0.0

    for r in rows:
        t = 0.0

        for m in r["marks"]:
            t = t + m["got"] / m["total"] * m["weight"]

        if t >= 85:
            g = "A"
        elif t >= 70:
            g = "B"
        elif t >= 50:
            g = "C"
        else:
            g = "F"

        text = text + r["id"] + " " + r["name"] + " " + str(round(t, 1)) + " " + g + "\n"
        sum_all = sum_all + t

    if len(rows) > 0:
        avg = sum_all / len(rows)

        if avg >= 85:
            ag = "A"
        elif avg >= 70:
            ag = "B"
        elif avg >= 50:
            ag = "C"
        else:
            ag = "F"

        text = text + "Class average " + str(round(avg, 1)) + " " + ag + "\n"

    return text
