# Team Roles

## Role matrix

This is an individual project, so one person holds all Scrum roles. To keep the roles
separate, I change "hats" depending on the activity:

| Role | Responsibility in USMS | When I wear this hat |
|---|---|---|
| **Product Owner** | Owns the vision and the Product Backlog, orders it by value, accepts stories | Choosing scope and priorities |
| **Scrum Master** | Watches the process, WIP limit, risks and blockers; writes the retrospective | Weekly report and retrospective |
| **Developers** (analyst, designer, developer, tester) | Write specs, design, code, test and document the increment | While building; AI does most of the drafting and coding |
| **Client / stakeholder** | Dr. Imad Ireifidzh — gives feedback and accepts increments at consultations | Consultations, e-mail |

**RACI for the main deliverables**

| Deliverable | PO | SM | Dev | Lecturer |
|---|---|---|---|---|
| Vision and backlog | R/A | C | C | I |
| User stories and acceptance criteria | A | I | R | C |
| Design and code | I | I | R/A | — |
| Weekly report | C | R/A | C | I |
| Increment acceptance | R | I | C | A |

(R = responsible, A = accountable, C = consulted, I = informed)

## Team vs task group (worksheet concept 02)

A **task group** is people doing separate tasks; a **team** shares one goal and mutual
accountability. Alone, I cannot be a team in the human sense. What I keep from the "team"
idea: one shared goal (the Product Goal), visible accountability (weekly reports to the
client) and an explicit working agreement. The AI assistant helps like a team member for
some tasks, but responsibility for every artifact stays with me
(see [AI reflection](../07-ai/reflection.md)).

## Competencies (concepts 17, 18, 20)

| Area | My level before the project | How the gap is covered |
|---|---|---|
| Programming | Some, from university courses | - |
| Django | New | AI writes the code and explains it |
| Scrum and Kanban | New | Course lectures |

This is not yet a **T-shape**: there is some breadth and no deep specialisation shown here.
In the **Shu Ha Ri** model I am at **Shu**: I follow the rules of Scrum to learn them.
AI can hide this, because the result looks more advanced than my own level. A real
**cross-functional team** would have these skills among its people.

## Scaling note

The lecturer's topic description imagined **20 members** in four groups (management,
UI/UX & frontend, backend & database, testing & documentation). If USMS were built by
20 people, one Scrum team would be too big (Scrum recommends ≤ 10). I would split it into
**3 feature teams of ~6** (e.g. *Student features*, *Lecturer features*, *Admin & platform*),
each cross-functional, with one Product Owner and a shared backlog, and a short
"Scrum of Scrums" twice a week to manage dependencies. This is the idea of scaling agility
from lecture W07 (similar to LeSS / SAFe ARTs at a much smaller size).
