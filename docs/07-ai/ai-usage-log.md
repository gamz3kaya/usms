# AI Usage Log

Every use of AI in the project is recorded here: tool, task, prompt / intent, outcome and the
human decision that followed. Responsibility for every artifact stays with me (Gamze Kaya).

## Delegation policy: what I give to AI and what I keep

| Delegated to AI (drafting, speed) | Kept by me (judgement, ownership) |
|---|---|
| Summarising long or unclear instructions | Deciding the scope, the MVP and what to cut |
| First drafts of standard formats (tables, user story templates, SQL) | Priorities, estimates and capacity (I know my time) |
| Checking consistency between documents | Reviewing every artifact before it is committed |
| Language correction (English is not my first language) | Worksheet opinions and ratings |
| | Presentations and answers to the lecturer |

## Log

Status: ☐ waiting for my review · ✔ reviewed and accepted / changed by me

| # | Date | Tool | Task | Prompt / intent | Outcome | Human review and decision | Status |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-07 | Claude | Understand the requirements | Put all Moodle announcements in order and find the real deliverables | Timeline of announcements; deliverable list from 7 Dec + grading rules from 26 Oct | I decided to work individually and to follow the dossier structure of 26 Oct | ✔ |
| 2 | 2026-12-07 | Claude | E-mail to the lecturer | Help me explain the late test answers and ask about deadline and submission | English draft | I added my own reasons (waiting for the coordinator, other Erasmus students had no information) | ✔ |
| 3 | 2026-12-07 | Claude | Dossier skeleton | Create the `docs/` structure from the course handout | Folder structure and index | Accepted — it follows the handout exactly | ✔ |
| 4 | 2026-12-07 | Claude | Specification and user stories | Draft FR/NFR and acceptance criteria from the lecturer's USMS description | Spec v0.1, 11 user stories | AI also suggested the Polish grading scale rule (BR-01). Review: | ☐ |
| 5 | 2026-12-07 | Claude | Database review | Compare the lecturer's SQL with the user stories | Found that no table can store a timetable; proposed `ClassSessions` and `Announcements` | Review: | ☐ |
| 6 | 2026-12-07 | Claude | Planning artifacts | Draft backlog, sprint plan, risks, board policy | First versions | I checked the sprint calendar (14 Dec – 24 Jan, 4–5 h/week) against my plans: kept. I decided to build the optional Django demo, so code items PB05–PB12 stay in the plan | ✔ |
| 7 | 2026-12-07 | Claude | Worksheet 01–04 | Draft possible conclusions | Draft text and ratings | My view: AI changed these concepts only a little, except the mindset/practices balance — ratings 2, 2, 3, 2 kept | ✔ |
| 8 | 2026-12-07 | Claude | Vision: problem statement | AI added an "Erasmus students cannot find information" problem and persona | Extra problem row and Erasmus persona | Removed by my decision; the Erasmus persona was changed to a first-year student | ✔ |

When I review an item, I write in the last-but-one column **what I changed and why** (or why
I kept it), and change ☐ to ✔.
