# CP-004 - Weekly timetable

| Field | Value |
|---|---|
| Status | **Verified by tests** - waiting for client review before archiving |
| Proposed | 2026-12-16 |
| Backlog | PB09, PB10 |
| Stories | US03 |

## Why (propose)

The timetable is the last feature of the MVP defined in CP-001.

## Spec delta

- FR-04 is implemented as written in the living spec.
- **Clarified:** a week runs from Monday to Sunday. The student can open the previous, next
  and current week.
- **Added:** the administrator enters class sessions on the course page. A class must end
  after it starts.

## Verify

Seven tests in `app/courses/tests.py` cover US03 (TC04). With them, every MVP story
(US01, 02, 03, 05, 07, 08) has automated tests, which completes PB10. All 29 tests pass.

## Archive

Open until the increment is shown to the lecturer.
