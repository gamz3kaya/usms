# Product Backlog

Owner: Product Owner (Gamze Kaya). Ordered by value and risk: the top items go first.
Priority uses **MoSCoW** (Must / Should / Could / Won't). Estimates are **story points**
(Fibonacci). Because this is a solo project, "Planning Poker" was done as a
*two-round estimate*: first an independent estimate, then a comparison with the
reference item PB02 (= 3 SP) and a correction where the two differed.

**Product Goal:** *Students and lecturers can do the core academic tasks — log in, see and
enter grades, see the timetable — in one web application.*

| Order | ID | Item | Type | Story | MoSCoW | SP | Sprint |
|---|---|---|---|---|---|---|---|
| 1 | PB01 | Define requirements and user stories | Docs | — | Must | 3 | S0 ✔ |
| 2 | PB02 | Design database (ER diagram + SQL) | Design | — | Must | 3 | S0 ✔ |
| 3 | PB03 | Use case diagram and architecture | Design | — | Must | 3 | S0 ✔ |
| 4 | PB04 | Design login page and dashboards (wireframes) | Design | US01 | Must | 3 | S1 |
| 5 | PB05 | Implement user authentication and roles | Code | US01 | Must | 5 | S1 |
| 6 | PB06 | Admin: manage accounts and courses (Django admin) | Code | US07, US08 | Must | 3 | S1 |
| 7 | PB07 | Student dashboard: grades view | Code | US02 | Must | 3 | S2 |
| 8 | PB08 | Lecturer: enter grades | Code | US05 | Must | 5 | S2 |
| 9 | PB09 | Student timetable view | Code | US03 | Must | 5 | S2 |
| 10 | PB10 | Automated tests for MVP stories | Test | US01–US08 | Must | 3 | S2 |
| 11 | PB11 | Attendance recording | Code | US06 | Should | 5 | S3 |
| 12 | PB12 | Course enrolment | Code | US04 | Should | 5 | S3 |
| 13 | PB13 | Final documentation, demo and presentation | Docs | — | Must | 5 | S3 |
| 14 | PB14 | Announcements / notifications | Code | US09 | Could | 8 | Later |
| 15 | PB15 | CSV reports | Code | US10 | Could | 5 | Later |
| 16 | PB16 | Profile editing | Code | US11 | Could | 2 | Later |
| — | — | Mobile app, online exams, USOS integration | — | — | Won't (this semester) | — | Roadmap |

**Total planned for the semester (S0–S3):** 54 SP. **Later / roadmap:** 15 SP.

Code items (PB05–PB12) are the optional "working project" bonus. If time runs out, they are
the first to move to "Later" — the documentation items are never cut.
