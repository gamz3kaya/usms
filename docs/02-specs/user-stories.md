# User Stories and Acceptance Criteria

Format: **As a** [user], **I want** [feature], **so that** [benefit].
Acceptance criteria use the *Given / When / Then* form. Story points: Fibonacci scale
(1, 2, 3, 5, 8, 13), estimated relative to US01 = 3.

| ID | User story | Priority | SP | FR |
|---|---|---|---|---|
| US01 | As a **user**, I want to log in securely, so that only I can see my data. | Must | 3 | FR-01, FR-02 |
| US02 | As a **student**, I want to view my grades, so that I know my results without asking the lecturer. | Must | 3 | FR-03 |
| US03 | As a **student**, I want to view my timetable, so that I know where and when my classes are. | Must | 5 | FR-04 |
| US04 | As a **student**, I want to enrol in courses, so that I can build my semester plan. | Should | 5 | FR-05 |
| US05 | As a **lecturer**, I want to enter grades, so that students see their results immediately. | Must | 5 | FR-06 |
| US06 | As a **lecturer**, I want to record attendance, so that I don't need paper lists. | Should | 5 | FR-07 |
| US07 | As an **administrator**, I want to manage student and lecturer accounts, so that only real university members use the system. | Must | 5 | FR-08 |
| US08 | As an **administrator**, I want to manage courses, so that the course list is always correct. | Must | 3 | FR-09 |
| US09 | As a **student**, I want to receive announcements, so that I don't miss important information. | Could | 8 | FR-10 |
| US10 | As an **administrator**, I want to export reports, so that I can share data with the dean's office. | Could | 5 | FR-11 |
| US11 | As a **user**, I want to update my profile, so that my contact data is current. | Could | 2 | FR-12 |

**Total:** 49 story points (MVP = US01, 02, 03, 05, 07, 08 = 24 SP).

---

## US01 — Secure login

- **Given** a registered user, **when** they enter the correct username and password,
  **then** they are redirected to the dashboard of their role.
- **Given** a wrong password, **when** they submit the form, **then** the message
  "Invalid username or password" is shown and no session is created.
- **Given** a logged-in student, **when** they open an admin URL, **then** they get
  "Access denied" (HTTP 403).
- **Given** a logged-in user, **when** they click "Log out", **then** the session ends.

## US02 — View grades

- **Given** a logged-in student enrolled in courses, **when** they open "My grades",
  **then** they see a table: course, grade, date, lecturer.
- **Given** a course without a grade, **then** it is shown as "—" (not graded yet).
- **Given** two different students, **then** each one sees only their own grades.

## US03 — View timetable

- **Given** a logged-in student, **when** they open "Timetable", **then** they see their
  classes for the current week (day, time, room, course, lecturer).
- **Given** the student clicks "Next week", **then** the next week's classes are shown.

## US04 — Enrol in a course

- **Given** an open course with free places, **when** the student clicks "Enrol",
  **then** the course appears in "My courses".
- **Given** a full course, **then** the "Enrol" button is disabled.

## US05 — Enter grades

- **Given** a lecturer viewing one of their own courses, **when** they choose a student and
  a grade from the scale (2.0–5.0) and save, **then** the grade is stored and visible to
  the student.
- **Given** a grade outside the allowed scale, **then** the form shows a validation error.
- **Given** a course of another lecturer, **then** editing is not possible.

## US06 — Record attendance

- **Given** a lecturer, a course and a date, **when** they mark each student as
  present / absent / excused and save, **then** the list is stored for that date.
- **Given** the list was already saved, **when** they open it again, **then** they can
  correct it.

## US07 — Manage accounts

- **Given** an administrator, **when** they create an account with name, e-mail and role,
  **then** the user can log in.
- **Given** a deactivated account, **then** login is refused.
- **Given** an e-mail that already exists, **then** the form shows an error.

## US08 — Manage courses

- **Given** an administrator, **when** they create a course with a name and a lecturer,
  **then** it appears in the course list.
- **Given** a course, **when** the administrator edits its name or lecturer, **then** the
  change is visible to students and lecturers.

## US09 — Announcements

- **Given** a lecturer posts an announcement for a course, **then** every enrolled student
  sees it on their dashboard with the date.
- **Given** an unread announcement, **then** it is marked as "new".

## US10 — Reports

- **Given** an administrator, **when** they choose a course and click "Export",
  **then** a CSV file with students, grades and attendance is downloaded.

## US11 — Profile

- **Given** a logged-in user, **when** they change their phone number and save,
  **then** the new value is shown in their profile.
