# Product Vision and Project Description — USMS

## 1. Idea

The **University Student Management System (USMS)** is a web application for the students,
lecturers and administrators of Opole University of Technology. It puts courses, timetable,
grades, attendance and announcements into **one role-based platform**.

## 2. Vision statement

> **For** university students and lecturers
> **who** have to check several places to find grades, schedules and announcements,
> **USMS** is a web application
> **that** gives every user one place for their academic information.
> **Unlike** separate tools, e-mails and paper lists,
> **our product** shows each role only what it needs, and keeps the data in one database.

## 3. Problem statement

| Problem | Who suffers | Consequence |
|---|---|---|
| Information is spread over many tools (e-mail, Moodle, paper lists) | Students | Missed deadlines and announcements |
| Grades and attendance are recorded manually | Lecturers | Repeated data entry, mistakes |
| No central view of students and courses | Administrators | Slow answers to routine questions |

## 4. Objectives

1. Centralise student, lecturer and course records.
2. Let students view grades, timetable and courses online.
3. Help lecturers record grades and attendance.
4. Improve communication through announcements and notifications.

## 5. Users and personas

| Persona | Description | Main need |
|---|---|---|
| **Ana, first-year student (19)** | New at the university, does not yet know where information is published | One place for timetable, grades and announcements |
| **Piotr, local student (21)** | 3rd-year Computer Science student | Checks grades and attendance quickly from his phone |
| **Dr. Nowak, lecturer** | Teaches 4 courses with ~120 students | Enters grades and attendance without spreadsheets |
| **Maria, administrator** | Works in the dean's office | Manages accounts and courses, prints reports |

## 6. MVP (Minimum Viable Product)

The MVP tests one hypothesis: *"Students will use a single portal to check grades and their
timetable instead of asking lecturers by e-mail."*

**MVP features:** login (US01), view grades (US02), view timetable (US03),
lecturer enters grades (US05), admin manages students and courses (US07, US08).

**Later:** attendance, notifications, course registration, reports, mobile app.

## 7. Project vs product (worksheet concept 01)

- **Project:** this semester's work. It is time-bound (October 2026 – January 2027), has
  one lecturer as the client and ends with a final demo.
- **Product:** USMS itself. If it were real, it would continue after the project:
  new features, maintenance, more users.

Because of this difference, the backlog is ordered by **user value**, not only by the
semester deadline, and the [roadmap](../03-plan/sprint-planning.md#roadmap-after-the-project)
shows what the product would need after the project ends.

## 8. Business Model Canvas (short)

| Block | USMS |
|---|---|
| Customer segments | Students, lecturers, administrative staff |
| Value proposition | One place for academic information; less manual work |
| Channels | Web browser (desktop and mobile) |
| Key activities | Development, maintenance, user support |
| Key resources | Developers, servers, university data |
| Cost structure | Hosting, development time, maintenance |
| Revenue / benefit | Internal tool; the benefit is time saved for staff and students |
