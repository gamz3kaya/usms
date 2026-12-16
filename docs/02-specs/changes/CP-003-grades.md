# CP-003 - Enter and view grades

| Field | Value |
|---|---|
| Status | **Verified by tests** - waiting for client review before archiving |
| Proposed | 2026-12-16 |
| Backlog | PB07, PB08 |
| Stories | US02, US05 |

## Why (propose)

Grades are the core of the MVP: the lecturer enters a grade and the student sees it at once.
Sprint 1 items were ready for review early, so these Sprint 2 items were pulled forward.

## Spec delta

- FR-03 and FR-06 are implemented as written in the living spec.
- **Clarified:** there is one final grade per student and course. The lecturer can correct or
  clear it.
- **Clarified:** if one grade on the page is invalid, nothing is saved.
- **Design difference:** a grade belongs to an enrolment, not directly to a student and a
  course. This way a student who is not enrolled cannot get a grade (BR-02).

## Verify

Seven tests in `app/courses/tests.py` cover US02 and US05 (TC03, TC05, TC06, TC09). All pass.

## Archive

Open until the increment is shown to the lecturer.
