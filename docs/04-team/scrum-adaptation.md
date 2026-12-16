# How This Project Uses Agile (concepts 06-10 and 13)

Scrum is a **framework**, not a methodology: it gives a structure and leaves the details to
the team. This page shows what one person kept, changed and dropped.

## Three layers of the framework (concepts 07, 08)

| Layer | In USMS |
|---|---|
| Mindset | Say openly what is unclear, unfinished or made by AI |
| Principles | Small working increments, the simplest design that works, regular reflection |
| Practices: roles | One person holds all three, see [roles](roles.md) |
| Practices: processes | Sprint Planning, retrospective, spec-first loop |
| Practices: artifacts | Product Backlog, Sprint Backlog, Increment (`app/`) |

## Scrum events: kept, changed, dropped (concept 10)

| Event | Status | Reason |
|---|---|---|
| Sprint (2 weeks) | Kept | Gives a goal and a date |
| Sprint Planning | Kept | [Sprint planning](../03-plan/sprint-planning.md) |
| Daily Scrum | Dropped | It synchronises people; there is nobody to synchronise with |
| Sprint Review | Waiting | Needs the lecturer as the client |
| Retrospective | Changed | "Act" section of the [weekly report](../06-delivery/weekly/) |

## Three pillars (concept 09)

| Pillar | Evidence |
|---|---|
| Transparency | Public repository; the [AI usage log](../07-ai/ai-usage-log.md) shows what is not yet reviewed |
| Inspection | Automated tests, plus a check of the tests themselves ([test plan](../05-engineering/test-plan.md#do-the-tests-really-find-mistakes)) |
| Adaptation | Features pulled forward when the sprint finished early; a blind test was found and repaired |

## Sprint or flow? (concept 13)

The plan used sprints, but Sprint 2 items started as soon as the Sprint 1 items were built.
In practice this was **flow**: pull the next item when there is room. The sprint was still
useful as a goal and a deadline. This mix is close to "Scrumban".

## The four values of the Agile Manifesto (concept 06)

| Value | In USMS | Honest assessment |
|---|---|---|
| Individuals and interactions | Questions to the lecturer by e-mail and in class | Weak: few answers so far |
| Working software | A running prototype with tests | Strong |
| Customer collaboration | Proposal sent; increments are ready to show | Waiting for feedback |
| Responding to change | Topic changed from Student CompAnion to USMS on 7 Dec and the plan followed | Strong |

The course grades documentation, so this project has more documents than the Manifesto would
suggest. That is a deliberate choice for this client.
