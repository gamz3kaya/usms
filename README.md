# University Student Management System (USMS)

**Course:** Team Project of IT System (lab) — Opole University of Technology
**Lecturer:** Dr. Imad Ireifidzh
**Author:** Gamze Kaya — individual project
**Methodology:** Agile Scrum (solo adaptation) + [Kanban board](https://github.com/users/gamz3kaya/projects/1)
**Semester:** Winter 2026/2027

## What is USMS?

USMS is a proposed web application that gives students, lecturers and administrators
one place for academic information: courses, timetable, grades, attendance and
announcements.

## Where to start

The whole project is documented as a **dossier** in [`docs/`](docs/README.md).
The index links every artifact to the agile concept it demonstrates.

| You want to see… | Go to |
|---|---|
| Project idea and description | [docs/01-discovery/vision.md](docs/01-discovery/vision.md) |
| Team roles (PO, SM, Developers) | [docs/04-team/roles.md](docs/04-team/roles.md) |
| Product Backlog | [docs/03-plan/product-backlog.md](docs/03-plan/product-backlog.md) |
| User Stories + acceptance criteria | [docs/02-specs/user-stories.md](docs/02-specs/user-stories.md) |
| Use Case Diagram | [docs/02-specs/use-case-diagram.md](docs/02-specs/use-case-diagram.md) |
| Sprint Planning | [docs/03-plan/sprint-planning.md](docs/03-plan/sprint-planning.md) |
| Concepts used | [docs/00-charter/concept-selection.md](docs/00-charter/concept-selection.md) |

## Tech stack (planned)

HTML / CSS / JavaScript · Python (Django) · MySQL — see
[ADR-001](docs/02-specs/decisions/ADR-001-tech-stack.md).

## How to run

The prototype has login, role-based start pages, administration of users and courses, and
grades (the lecturer enters them, the student sees them) and a weekly timetable. It needs Python 3.12 or newer. In PowerShell, from the repository folder:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r app\requirements.txt
.venv\Scripts\python app\manage.py migrate
.venv\Scripts\python app\manage.py seed_demo
.venv\Scripts\python app\manage.py runserver
```

Open <http://localhost:8000>. The demo users (`ana`, `nowak`, `admin`) and their password are
in `app/courses/management/commands/seed_demo.py`. They are invented and for local use only.
Running `seed_demo` again resets the demo data.

Run the tests: `.venv\Scripts\python app\manage.py test app`
