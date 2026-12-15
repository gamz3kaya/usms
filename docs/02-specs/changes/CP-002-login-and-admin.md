# CP-002 - Login, roles and administration

| Field | Value |
|---|---|
| Status | **Verified by tests** - waiting for client review before archiving |
| Proposed | 2026-12-15 |
| Backlog | PB04, PB05, PB06 |
| Stories | US01, US07, US08 |

## Why (propose)

Every other feature needs users, roles and courses, so this is the first code increment.

## Spec delta

- FR-01, FR-02, FR-08 and FR-09 are implemented as written in the living spec.
- **Clarified:** accounts are deactivated, never deleted, so history is kept.
- **Design difference:** the SQL design has separate `Students` and `Lecturers` tables. The
  prototype uses one `User` table with a `role` field, because both store the same data.
- **Design difference:** the prototype runs on SQLite, as allowed by ADR-001.
- **PB04:** the pages were designed directly in HTML/CSS instead of Figma wireframes.

## Verify

14 automated tests in `app/accounts/tests.py` cover US01, US07 and US08
(test cases TC01, TC02, TC07, TC08). All pass.

## Archive

Open until the increment is shown to the lecturer.
