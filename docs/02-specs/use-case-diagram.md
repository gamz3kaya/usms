# Use Case Diagram

The source of the diagram is [use-case-diagram.puml](use-case-diagram.puml) (PlantUML).
To render it, paste it into <https://www.plantuml.com/plantuml> or use the PlantUML
extension in VS Code. The picture below is a simplified Mermaid version that GitHub shows
directly.

```mermaid
flowchart LR
    S([Student])
    L([Lecturer])
    A([Administrator])

    subgraph USMS[University Student Management System]
        UC1((Log in / Log out))
        UC2((View Grades))
        UC3((View Timetable))
        UC4((View Courses))
        UC5((Enrol in Course))
        UC6((View Announcements))
        UC7((Manage Grades))
        UC8((Record Attendance))
        UC9((Post Announcement))
        UC10((Manage Users))
        UC11((Manage Courses))
        UC12((Generate Reports))
        UC13((Update Profile))
    end

    S --- UC1 & UC2 & UC3 & UC4 & UC5 & UC6 & UC13
    L --- UC1 & UC4 & UC7 & UC8 & UC9 & UC13
    A --- UC1 & UC10 & UC11 & UC12
```

## Actors and their use cases

| Actor | Use cases | User stories |
|---|---|---|
| Student | Log in, View Grades, View Timetable, View Courses, Enrol in Course, View Announcements, Update Profile | US01, 02, 03, 04, 09, 11 |
| Lecturer | Log in, View Courses, Manage Grades, Record Attendance, Post Announcement, Update Profile | US01, 05, 06, 09, 11 |
| Administrator | Log in, Manage Users, Manage Courses, Generate Reports | US01, 07, 08, 10 |

## Relationships

- **«include»**: *View Grades*, *Manage Grades* and *Manage Users* always require *Log in*.
- **«include»**: *Manage Grades* always runs *Validate Grade Scale* (business rule BR-01).

## Main use case description — Manage Grades (UC7)

| Field | Value |
|---|---|
| Actor | Lecturer |
| Precondition | Lecturer is logged in and teaches the course |
| Main flow | 1. Lecturer opens one of their courses. 2. System shows the enrolled students. 3. Lecturer selects a grade for a student. 4. System validates the grade (2.0–5.0). 5. System saves it and shows "Saved". |
| Alternative flow | 4a. Grade outside the scale → system shows an error, nothing is saved. |
| Postcondition | The student sees the new grade in "My grades". |
