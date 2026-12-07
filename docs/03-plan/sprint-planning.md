# Sprint Planning

Sprint length: **2 weeks** (as in the course handout). Review and Retrospective happen at the
end of each sprint. The final demo date is to be confirmed by the lecturer; it is assumed to
be at the end of January 2027.

## Timeline

| Sprint | Dates | Sprint Goal | Backlog items | SP |
|---|---|---|---|---|
| S0 — Discovery | 07 Dec – 13 Dec 2026 | The product is defined: vision, requirements, user stories, diagrams and plan exist | PB01, PB02, PB03 | 9 |
| S1 — Foundation | 14 Dec – 27 Dec 2026 | A user can log in and the admin can create users and courses | PB04, PB05, PB06 | 11 |
| S2 — MVP | 28 Dec 2026 – 10 Jan 2027 | A student sees grades and timetable; a lecturer enters grades | PB07, PB08, PB09, PB10 | 16 |
| S3 — Release | 11 Jan – 24 Jan 2027 | The project is presented: extra features, final docs, demo | PB11, PB12, PB13 | 15 |
| Final demo | ~ last week of January 2027 | — | — | — |

Planned velocity is ~11–16 SP per sprint for one person part-time. It will be corrected after
S1 using the real result (see weekly reports).

```mermaid
gantt
    title USMS — semester plan
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b
    section Sprint 0
    Requirements & user stories   :done,    pb01, 2026-12-07, 3d
    Database & diagrams           :done,    pb02, 2026-12-07, 4d
    section Sprint 1
    Wireframes                    :         pb04, 2026-12-14, 4d
    Authentication & roles        :         pb05, after pb04, 6d
    Admin accounts & courses      :         pb06, after pb05, 4d
    section Sprint 2
    Grades view                   :         pb07, 2026-12-28, 4d
    Enter grades                  :         pb08, after pb07, 5d
    Timetable                     :         pb09, 2026-12-28, 7d
    Tests                         :         pb10, after pb08, 4d
    section Sprint 3
    Attendance & enrolment        :         pb11, 2027-01-11, 7d
    Final docs & presentation     :crit,    pb13, 2027-01-15, 10d
```

## Critical path

PB02 (database) → PB05 (authentication) → PB07 (grades view) → PB08 (enter grades) →
PB10 (tests) → PB13 (final presentation).

Every item on this path depends on the previous one, so a delay on any of them moves the
final demo. Wireframes (PB04) and the timetable (PB09) have slack.

## Work Breakdown Structure (WBS)

```
USMS
├─ 1 Discovery ........... vision, personas, MVP, BMC
├─ 2 Specification ....... requirements, user stories, use cases, ADRs
├─ 3 Design .............. architecture, database, wireframes
├─ 4 Implementation ...... auth, admin, grades, timetable, attendance, enrolment
├─ 5 Testing ............. unit, integration, acceptance tests
└─ 6 Delivery ............ weekly reports, final documentation, demo, retrospective
```

## Sprint 1 — detailed plan (Sprint Planning: Why / What / How)

- **Why (Sprint Goal):** a user can log in and the admin can create users and courses.
- **What:** PB04, PB05, PB06 (11 SP).
- **How:**
  1. Create the Django project and the `accounts` and `courses` apps.
  2. Use Django's built-in `User` model + a `role` field (student / lecturer / admin).
  3. Register Student, Lecturer and Course models in the Django admin.
  4. Write tests for the US01 acceptance criteria (correct / wrong password, 403 for wrong role).
- **Events (solo version):** "Daily Scrum" = a 5-minute written note in the board issue;
  Sprint Review = demo to the lecturer at the consultation; Retrospective = section in the
  weekly report.

## Definition of Done

An item is **Done** when:

1. It meets all its acceptance criteria in [user-stories.md](../02-specs/user-stories.md).
2. Code items have at least one automated test and all tests pass.
3. No known critical bug remains.
4. The change is committed to the repository and the board issue is closed with a link to it.
5. The living specification and docs are updated (spec-first loop: proposal archived).

## Roadmap after the project

| Horizon | Product increment |
|---|---|
| Now (this semester) | MVP: login, grades, timetable, admin |
| Next | Attendance, enrolment, announcements, reports |
| Later | Mobile app, online exams, integration with university systems, Polish language |
