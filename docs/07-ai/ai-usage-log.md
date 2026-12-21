# AI Usage Log

Every use of AI in the project is recorded here: tool, task, prompt / intent, outcome and the
human decision that followed. The first version of every document in `docs/` was drafted by
AI (Claude) from the course announcements; my decisions are listed below. Responsibility for every artifact stays with me (Gamze Kaya).

## Delegation policy: what I give to AI and what I keep

| Delegated to AI (drafting, speed) | Kept by me (judgement, ownership) |
|---|---|
| Summarising long or unclear instructions | Decisions about scope (solo work, demo, what to remove) |
| First drafts of standard formats (tables, user story templates, SQL) | My calendar and capacity |
| Checking consistency between documents | Reviewing the drafts (open items are marked ☐ below) |
| Language correction (English is not my first language) | Worksheet opinions and ratings |
| | Presentations and answers to the lecturer |

## Log

Status: ☐ waiting for my review · ✔ reviewed and accepted / changed by me

| # | Date | Tool | Task | Prompt / intent | Outcome | Human review and decision | Status |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-07 | Claude | Understand the requirements | Put all Moodle announcements in order and find the real deliverables | Timeline of announcements; deliverable list from 7 Dec + grading rules from 26 Oct | I decided to work individually and to follow the dossier structure of 26 Oct | ✔ |
| 2 | 2026-12-07 | Claude | E-mail to the lecturer | Help me explain the late test answers and ask about deadline and submission | English draft | I added my own reasons (waiting for the coordinator, other Erasmus students had no information) | ✔ |
| 3 | 2026-12-07 | Claude | Dossier skeleton | Create the `docs/` structure from the course handout | Folder structure and index | Review: | ☐ |
| 4 | 2026-12-07 | Claude | Specification and user stories | Draft FR/NFR and acceptance criteria from the lecturer's USMS description | Spec v0.1, 11 user stories | AI also suggested the Polish grading scale rule (BR-01). Review: | ☐ |
| 5 | 2026-12-07 | Claude | Database review | Compare the lecturer's SQL with the user stories | Found that no table can store a timetable; proposed `ClassSessions` and `Announcements` | Review: | ☐ |
| 6 | 2026-12-07 | Claude | Planning artifacts | Draft backlog, sprint plan, risks, board policy | First versions | I checked the sprint calendar (14 Dec – 24 Jan, 4–5 h/week) against my plans: kept. I decided to build the optional Django demo, so code items PB05–PB12 stay in the plan | ✔ |
| 7 | 2026-12-07 | Claude | Worksheet 01–04 | Draft possible conclusions | Draft text and ratings | My overall opinion: AI changed these concepts a little; draft ratings 2, 2, 3, 2 kept. Replaced on 16 Dec by item 12 | ✔ |
| 8 | 2026-12-07 | Claude | Vision: problem statement | AI added an "Erasmus students cannot find information" problem and persona | Extra problem row and Erasmus persona | Removed by my decision; the Erasmus persona was changed to a first-year student | ✔ |
| 9 | 2026-12-15 | Claude | Sprint 1 code (PB04-PB06) | Build login, roles and the admin part in Django | Application code, 14 tests and the CI workflow, all written by AI | I tried the running site and confirmed that it works. Code review: | ☐ |
| 10 | 2026-12-16 | Claude | Grades (PB07, PB08) | Build grade entry for lecturers and the grade view for students | Application code and 8 tests, all written by AI | I asked for this step. Code review: | ☐ |
| 11 | 2026-12-16 | Claude | Timetable (PB09, PB10) | Build the weekly timetable for students | Application code and 7 tests, all written by AI | I asked for this step. Code review: | ☐ |
| 12 | 2026-12-16 | Claude | Worksheet, 32 concepts | Explain the concepts, ask for my opinion, write the conclusions | Concept map, ratings and conclusions; new pages on Scrum adaptation, delegation and capacity | I chose the rating and the reason for seven groups of concepts and stated my experience level. Review of the texts: | ☐ |
| 13 | 2026-12-16 | Claude | Check of the tests | Break a copy of the code on purpose and see if the tests notice | 4 of 5 mistakes found; one blind test repaired | Review: | ☐ |
| 14 | 2026-12-21 | Claude | GitHub board | Create the board and one issue per backlog item in my account | Public board with 16 issues, WIP limits 2 | I signed in and approved the plan for the board before it was created. Review of the board: | ☐ |

When I review an item, I write in the last-but-one column **what I changed and why** (or why
I kept it), and change ☐ to ✔.
