# Test Plan

## Test levels

| Level | What is tested | How |
|---|---|---|
| Unit | Single functions: grade validation, role checks | Django `TestCase` |
| Integration | Views + database together | Django test client |
| System | Full flows in the browser | Manual run of the test cases below |
| Security | Login, access control | Test cases TC02, TC08, TC09 |
| Usability | "Grades in ≤ 3 clicks" (NFR-04) | Ask 2–3 classmates to try the demo |
| Acceptance (UAT) | User story acceptance criteria | Lecturer review at the consultation |

## Test cases

| ID | Story | Scenario | Expected result |
|---|---|---|---|
| TC01 | US01 | Student logs in with correct credentials | Student dashboard is shown |
| TC02 | US01 | Wrong password | "Invalid username or password", no session |
| TC03 | US02 | Student opens "My grades" | Only own grades are shown |
| TC04 | US03 | Student opens "Timetable" | Classes of the current week are shown |
| TC05 | US05 | Lecturer adds grade 4.5 | Grade saved and visible to the student |
| TC06 | US05 | Lecturer enters grade 4.2 | Validation error, nothing saved |
| TC07 | US07 | Admin creates a student account | The new user can log in |
| TC08 | US01 | Student opens an admin page | HTTP 403 "Access denied" |
| TC09 | US05 | Lecturer edits grades of another lecturer's course | HTTP 403 |
| TC10 | US06 | Lecturer saves attendance for a session | Attendance list stored |

## Traceability

Every test case points to a user story, and every user story points to functional
requirements in the [living spec](../02-specs/specs/usms-spec.md):
**FR → User Story → Acceptance criteria → Test case.**

## Process

Test planning → test case preparation → execution → bug reporting (GitHub Issue with the
label `bug`) → fixing → re-test → acceptance.
