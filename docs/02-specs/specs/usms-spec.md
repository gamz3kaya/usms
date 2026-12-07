# USMS — Living Specification

Version: **v0.1** (after change proposal [CP-001](../changes/CP-001-mvp-scope.md))
Last updated: 2026-12-07

This is the current, agreed description of the system. Changes enter through a change
proposal in [`../changes/`](../changes/) and are merged here after acceptance (spec-first loop).

## 1. Actors

| Actor | Description |
|---|---|
| Student | Views own courses, timetable, grades, attendance and announcements |
| Lecturer | Manages grades and attendance for own courses, posts announcements |
| Administrator | Manages user accounts, courses, enrolments and reports |

## 2. Functional requirements

| ID | Requirement | Actor | Story | MVP |
|---|---|---|---|---|
| FR-01 | The system shall let users log in and log out with username and password. | All | US01 | Yes |
| FR-02 | The system shall show each user only the pages allowed for their role. | All | US01 | Yes |
| FR-03 | A student shall see their grades per course. | Student | US02 | Yes |
| FR-04 | A student shall see their weekly timetable. | Student | US03 | Yes |
| FR-05 | A student shall be able to enrol in an open course. | Student | US04 | No |
| FR-06 | A lecturer shall enter and update grades for students in their own courses. | Lecturer | US05 | Yes |
| FR-07 | A lecturer shall record attendance (present / absent / excused) per class date. | Lecturer | US06 | No |
| FR-08 | An administrator shall create, update and deactivate student and lecturer accounts. | Admin | US07 | Yes |
| FR-09 | An administrator shall create and edit courses and assign a lecturer. | Admin | US08 | Yes |
| FR-10 | Users shall receive announcements relevant to their courses. | All | US09 | No |
| FR-11 | An administrator shall export student and course reports (CSV). | Admin | US10 | No |
| FR-12 | Users shall update their own profile (e-mail, phone). | All | US11 | No |

## 3. Non-functional requirements

| ID | Category | Requirement (measurable) |
|---|---|---|
| NFR-01 | Security | Passwords are stored only as hashes (Django default PBKDF2). |
| NFR-02 | Security | Role-based access: a request to a page of another role returns HTTP 403. |
| NFR-03 | Performance | Main pages load in under 2 s with 200 concurrent users. |
| NFR-04 | Usability | A new student finds their grades in at most 3 clicks after login. |
| NFR-05 | Availability | 99 % availability during the semester. |
| NFR-06 | Compatibility | Works in the latest Chrome, Firefox, Edge and Safari, on desktop and mobile width. |
| NFR-07 | Language | The interface is in English (Polish can be added later). |
| NFR-08 | Maintainability | Code follows PEP 8; every feature has at least one automated test. |
| NFR-09 | Privacy | Personal data is handled according to GDPR; students see only their own data. |

## 4. Business rules

- BR-01: Grades use the Polish scale 2.0, 3.0, 3.5, 4.0, 4.5, 5.0 (2.0 = fail).
- BR-02: A student can see grades only for courses they are enrolled in.
- BR-03: A lecturer can edit grades only for courses assigned to them.
- BR-04: Attendance status is one of: present, absent, excused.
