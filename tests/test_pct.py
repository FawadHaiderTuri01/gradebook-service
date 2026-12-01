
import pytest

import gradebook


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        pytest.param({}, "0", id="no-marks"),
        pytest.param({"A1": 15}, "7.5", id="quiz-15-of-20"),
        pytest.param({"A1": 20}, "10.0", id="quiz-full-marks"),
        pytest.param({"A1": 0}, "0.0", id="quiz-zero-score"),
        pytest.param({"A1": 15, "A2": 40}, "31.5", id="two-assessments"),
    ],
)
def test_percentage_for_scores(state, scores, expected):
    for assessment, score in scores.items():
        state["marks"].append(
            {"student": "S1", "assessment": assessment, "score": score}
        )

    result = gradebook.pct(state, "S1")

    assert result == expected


def test_mark_for_unknown_assessment_is_ignored(state):
    state["marks"].append(
        {"student": "S1", "assessment": "GHOST", "score": 15}
    )

    result = gradebook.pct(state, "S1")

    assert result == "0"

def test_pct_uses_independent_states():
    state_one = {
        "students": {"S1": {"id": "S1", "name": "Ayesha"}},
        "assessments": {
            "A1": {"id": "A1", "title": "Quiz 1", "weight": 10, "total": 20}
        },
        "marks": [
            {"student": "S1", "assessment": "A1", "score": 15}
        ],
    }

    state_two = {
        "students": {"S1": {"id": "S1", "name": "Ayesha"}},
        "assessments": {
            "A1": {"id": "A1", "title": "Quiz 1", "weight": 10, "total": 20}
        },
        "marks": [
            {"student": "S1", "assessment": "A1", "score": 10}
        ],
    }

    assert gradebook.pct(state_one, "S1") == "7.5"
    assert gradebook.pct(state_two, "S1") == "5.0"
    assert gradebook.pct(state_one, "S1") == "7.5"