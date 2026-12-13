# Task 2 - Breaking the Gradebook Service

## (a) GET /students/NOPE

Command:
curl.exe -i localhost:8000/students/NOPE

Result:
HTTP/1.0 200 OK
{"error": "not found"}

The service returned HTTP 200 instead of an appropriate error status.

## (b) POST /students with body 5

Command:
curl.exe -i -X POST localhost:8000/students -H "Content-Type: application/json" -d "5"

Result:
curl: (52) Empty reply from server

Server error:
TypeError: argument of type 'int' is not iterable
gradebook.py line 89

## (c) Create S1 and A1, then POST a mark with score "abc"

Student S1 was created successfully.

Assessment A1 was created successfully.

Command:
curl.exe -i -X POST http://localhost:8000/marks -H "Content-Type: application/json" -d '{"student":"S1","assessment":"A1","score":"abc"}'

Result:
{"ok":"true"}

The invalid score "abc" was accepted.

Command:
curl.exe -i http://localhost:8000/students/S1

Result:
curl: (52) Empty reply from server

Server error:
ValueError: could not convert string to float: 'abc'
gradebook.py line 39

## (d) Delete gradebook.json, restart, create S1, create assessment with total 0, add mark, then GET /report

gradebook.json was deleted before restarting so the test started with an empty gradebook and did not use data left from previous tests.

S1 was created successfully.

An assessment A1 with total 0 was created successfully.

A mark with score 5 was accepted.

Command:
curl.exe -i http://localhost:8000/report

Result:
HTTP/1.0 200 OK
[{"id": "S1", "name": "Ayesha", "pct": "0"}]

The service returned a report even though the assessment total was 0.

## (e) Delete gradebook.json, restart, then POST a mark for a non-existing assessment

gradebook.json was deleted again before restarting.

Command:
curl.exe -i -X POST http://localhost:8000/marks -H "Content-Type: application/json" -d '{"student":"S1","assessment":"NOPE","score":50}'

Result:
HTTP/1.0 200 OK
{"error": "no such student"}

There was no error in the server terminal.

The service checked the student before checking whether the assessment existed.

## Why gradebook.json had to be deleted

gradebook.json stores the current gradebook data. It was deleted so each test started with a clean and empty state. This prevented students, assessments, and marks from earlier tests from affecting the results.

## Ruff check

Command:
ruff check .

Result:
Found 10 errors.

## Bare except statements

gradebook.py line 19 - load()
gradebook.py line 28 - save()
gradebook.py line 84 - do_POST()

# Task 8 - Repeated Task 2 Tests

## (a) GET /students/NOPE

Command:
curl.exe -i localhost:8000/students/NOPE

Result:
HTTP/1.0 404 Not Found
{"error": "student not found"}

The service now returns an appropriate 404 error for a student that does not exist.

## (b) POST /students with body 5

Command:
curl.exe -i -X POST localhost:8000/students -H "Content-Type: application/json" -d "5"

Result:
HTTP/1.0 400 Bad Request
{"error": "invalid student"}

The service now rejects the invalid student payload with HTTP 400.

## (c) Invalid mark score "abc"

Student S1 and assessment A1 were created successfully.

Command:
curl.exe -i -X POST http://localhost:8000/marks -H "Content-Type: application/json" -d '{"student":"S1","assessment":"A1","score":"abc"}'

Result:
HTTP/1.0 400 Bad Request
{"error": "invalid number"}

The service now rejects the invalid score.

Command:
curl.exe -i http://localhost:8000/students/S1

Result:
HTTP/1.0 200 OK

The student request completed successfully.

## (d) Assessment total 0

gradebook.json was deleted before restarting so the test started with a clean gradebook.

An assessment with total 0 was rejected by validation.

The service no longer accepts an assessment with a zero total.

## (e) Mark for non-existing assessment

gradebook.json was deleted before restarting.

A mark for a non-existing assessment was rejected with an appropriate error instead of returning HTTP 200.

## Final checks

Command:
python -m pytest

Result:
9 passed in 0.13s

Command:
mypy gradebook.py

Result:
Success: no issues found in 1 source file

Command:
mypy --strict errors.py models.py

Result:
Success: no issues found in 2 source files

Command:
ruff check .

Result:
All checks passed!


# Lab 04 - Proving the tests can fail

I changed the / to * in pct() and ran the tests:

    3 failed, 20 passed

After undoing the change:

    23 passed

## Which double is which

- Stub: fixed_now in tests/test_add_mark.py. It always returns the same time, so the expected "at" value is known.
- Fake: the state fixture in tests/conftest.py. It is a plain dict that works like the real gradebook. The files in tests/test_storage.py are real files in tmp_path.
- Mock: Mock() passed as save in tests/test_add_mark.py. It records the call, so the tests can check "called once" and "not called".

## Why I did not mock pct() or the file in Task 5

- pct() is plain logic inside my own program. I can call it directly, and mocking it would hide the very calculation under test.
- tmp_path gives a real, empty file for each test. Testing load() and save() against it checks what really happens (JSON written and read back, a missing file, a corrupt file). A mock would only check that I called open.


## Lab 05 — Task 1

# Lab 05 Notes

## Task 1: Baseline Coverage
- Total Coverage: 44%
- File with Lowest Coverage: gradebook.py (38%)

## Task 2: TDD Cycles

### Cycle 1
- **Failure Message:** `ModuleNotFoundError: No module named 'rules'`
### Cycle 2
- **Failure Message:** `Failed: DID NOT RAISE <class 'errors.ValidationError'>`
### Cycle 3
- **Failure Message:** Did not fail first (passed immediately because `100 > 100` is `False`).
### Cycle 4
- **Failure Message:** `errors.ValidationError: Total weight exceeds 100` (due to floating point precision yielding 100.00000000000001)


## Task 5: Coverage Reflection
- **New Total Coverage:** 50%

## Task 5: Coverage Reflection
- **New Total Coverage:** 50%

### Reflection
Coverage told me which lines and branches of code ran while tests were executing. It could not tell me whether the tests actually asserted and verified the correctness of the code.

- **Untested Function in `gradebook.py`:** parse_assessment

## Task 6: Boundary Testing
- **Failing Boundary Test Name:** test_add_mark_score_accepted[20.0]

## Task 7: Hypothesis Property Test
- **Counterexample Found:** `scores=[0, 0]` (or any list with multiple scores)
- **Defect Explanation:** `add_mark` appends every new mark for a student to `state["marks"]` without replacing old marks for the same assessment. Consequently, `pct()` sums up duplicate marks, causing the total student percentage to exceed the assessment weight.

## Task 8: Final Coverage
- **Final Total Coverage:** 52%


# Lab 06 - Debugging and Regression Tests

## Task 1: Initial Setup

- Project: gradebook-service
- Branch: bug-hunt
- Initial branch: main
- Initial working tree: clean
- Initial pytest result: 40 passed
- No existing changes were lost.

## Bug Investigation

| Bug | Cause | Fix | Test |
|---|---|---|---|
| A | To be investigated | To be completed | To be completed |
| B | To be investigated | To be completed | To be completed |
| C | To be investigated | To be completed | To be completed |

### Task 3 – Bug A: Trailing Slash

- Bug: GET /students/S1/ returned 404 instead of 200.
- First bad commit: 1566e610
- Commit message: Task 2.3: Update student ID extraction
- Cause: The change to student ID extraction did not handle trailing slashes.
- Detection: Git Bisect identified the first bad commit.

### Task 5 – Bug C: Invalid UTF-8 Request

- Bug: Invalid UTF-8 request body returned 500 Internal Server Error.
- Cause: UnicodeDecodeError was not caught in the JSON parsing code.
- Reproduction: POST request with invalid UTF-8 bytes returned 500.


# Lab 07 - Code Smells and Refactoring

## Code Smells Identified

| Smell | Where | Refactoring |
|---|---|---|
| Unclear names | Variables r, t, g, m, avg, ag, text and sum_all in build_report() | Rename Variable |
| Long function | The complete build_report() function performs multiple tasks | Extract Function |
| Duplicate code | The two if/elif chains used for student grades and class average grades | Extract Function |
| Magic numbers | Numbers 85, 70 and 50 used for grade boundaries | Named Constant |

## Explanation

1. Unclear Names:
   The variable names are too short and do not clearly explain their purpose.

2. Long Function:
   The build_report() function calculates student scores, assigns grades, creates student reports and calculates the class average.

3. Duplicate Code:
   The same grading conditions are written twice, once for students and once for the class average.

4. Magic Numbers:
   The numbers 85, 70 and 50 are directly used in grading conditions without meaningful names.


# Lab 08 - Legacy Code: Characterisation Tests and Seams

## Task 3: pct() Hidden Dependencies

### Callers and Dependencies

| Caller | Hidden dependency | Change needed |
|---|---|---|
| Student detail route in gradebook.py | pct() reads global STATE | Pass STATE explicitly |
| Report route in gradebook.py | pct() reads global STATE | Pass STATE explicitly |
| test_percentage_for_scores in tests/test_pct.py | Uses loaded fixture to modify global STATE | Pass local state directly |
| test_mark_for_unknown_assessment_is_ignored in tests/test_pct.py | Uses loaded fixture to modify global STATE | Pass local state directly |
| test_percentage_never_exceeds_weight in tests/test_properties.py | Uses global STATE through pct() | Pass local state directly |

### Existing Percentage Tests

- test_percentage_for_scores checks no marks, one mark, full marks, zero score, and multiple assessments.
- test_mark_for_unknown_assessment_is_ignored checks that marks for unknown assessments are ignored.
- test_percentage_never_exceeds_weight checks that the calculated percentage does not exceed the assessment weight.

### Scope

The pct() function currently depends on global STATE. The student detail and report routes call this function.

The report.py module is outside the scope of this task.

## Task 5: Independent States Test

Added `test_pct_uses_independent_states` in `tests/test_pct.py`.

The test creates two separate states with the same student ID but different marks.

- State 1 has a score of 15 and returns 7.5.
- State 2 has a score of 10 and returns 5.0.
- State 1 still returns 7.5 after checking State 2.

This confirms that `pct()` uses the supplied state and does not depend on global STATE.

### Final Verification

- pytest -q: All tests passed.
- ruff check .: All checks passed.
- mypy gradebook.py: No issues found.

### Behaviour to Address Separately

The current percentage calculation ignores marks linked to unknown assessments. This behaviour could be reviewed separately with dedicated validation and tests.

## Lab 9 – Task 2: Single Responsibility Principle

The export_report function originally performed four jobs:

1. Selecting the export format.
2. Converting rows into CSV text.
3. Converting rows into JSON text.
4. Writing the generated text into a file.

To follow the Single Responsibility Principle, CSV formatting was moved into to_csv(rows), and JSON formatting was moved into to_json(rows). The export_report function now handles format selection and file writing.

## Lab 9 – Task 6: SOLID Principles Review

### SOLID Principles Used

1. Task 2 – Single Responsibility Principle (SRP): Separate CSV and JSON formatting into their own functions.
2. Task 3 – Open/Closed Principle (OCP): Add new formats through the FORMATTERS dictionary without changing existing formatting functions.
3. Task 4 – Open/Closed Principle (OCP): Add text export by creating a new formatter and registering it.
4. Task 5 – Dependency Inversion Principle (DIP): Pass the file-writing function as a dependency instead of directly depending on file writing inside export_report.

### Why We Did Not Create an Abstract Formatter Class

An abstract Formatter class was unnecessary because each format can be handled by a simple function. Python supports duck typing, so all formatter functions can follow the same interface without inheritance. This keeps the solution simple and avoids unnecessary classes.