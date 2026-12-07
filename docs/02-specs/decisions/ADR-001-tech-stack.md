# ADR-001 — Technology stack

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-07 |

## Context

USMS is a web application with three roles, forms, tables and a relational data model
(students ↔ courses ↔ grades). The lecturer's topic description (7 Dec 2026) proposed
HTML/CSS/JS, Python (Django) and MySQL. A working prototype is only a bonus, so the stack
should let one person build a small demo quickly.

## Decision

- **Frontend:** HTML5, CSS3, JavaScript (Django templates, no separate SPA).
- **Backend:** Python 3 + Django — built-in authentication, password hashing, admin panel,
  ORM and test runner.
- **Database:** MySQL in the design; SQLite is allowed for the local prototype because
  Django can switch databases with one setting.
- **Design:** Figma for wireframes (only if the prototype is built).

## Consequences

- ➕ Django's admin panel covers most of US07 and US08 with almost no code.
- ➕ Django's auth system covers US01 and NFR-01 (password hashing).
- ➖ Server-rendered pages are less interactive than a React app — acceptable for the MVP.
- ➖ MySQL needs a server; SQLite avoids this in the demo, but the final design stays MySQL.

## Alternatives considered

| Option | Reason not chosen |
|---|---|
| Java Spring Boot | More setup for a solo project |
| Node.js + React | Two codebases (frontend + backend) for one person |
| Low-code (e.g. Airtable) | Allowed by the course, but weaker as a software-engineering demo |
