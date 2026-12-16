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

## Do the tests really find mistakes?

The code and the tests were both written by AI, so green tests alone prove little. On
16 December five mistakes were put into a copy of the code on purpose:

| Mistake | Found by the tests? |
|---|---|
| Any lecturer may edit any course | Yes |
| A student sees the grades of everyone | Yes |
| The role check is removed | Yes |
| The timetable week is one day too long | Yes |
| A student missing from the submitted page loses the grade | **No**, then repaired |

The last test compared a value remembered in memory instead of reading the database, so it
could never fail. After the repair it finds the mistake. The check was done by AI and can be
repeated by changing one line and running the tests.

## Engineering practices from Extreme Programming (concept 27)

| Practice | Used? |
|---|---|
| Continuous integration | Yes, GitHub Actions |
| Automated testing | Yes, 29 tests |
| Small releases | Yes, one feature per change proposal |
| Simple design | Yes, one user table and SQLite for the demo |
| Test-driven development | No, tests were written together with the code |
| Pair or mob programming | No, individual project |
| On-site customer | No, the lecturer is reached by e-mail and in class |

DevOps (concept 28): building and testing are automated. Deployment is not, because the demo
runs only on a local computer.

## Traceability

Every test case points to a user story, and every user story points to functional
requirements in the [living spec](../02-specs/specs/usms-spec.md):
**FR → User Story → Acceptance criteria → Test case.**

## Process

Test planning → test case preparation → execution → bug reporting (GitHub Issue with the
label `bug`) → fixing → re-test → acceptance.
