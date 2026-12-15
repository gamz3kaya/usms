# System Architecture

USMS uses a **three-tier architecture**: presentation, application and data layers are
separated, so each can be changed and tested on its own.

```mermaid
flowchart TB
    subgraph P[Presentation layer]
        B[Web browser<br/>HTML · CSS · JavaScript<br/>Django templates]
    end
    subgraph A[Application layer — Python / Django]
        AUTH[Authentication<br/>& roles]
        STU[Student module]
        LEC[Lecturer module]
        CRS[Course & timetable module]
        GRD[Grade module]
        ATT[Attendance module]
        ANN[Announcement module]
        ADM[Administration<br/>Django admin]
    end
    subgraph D[Data layer]
        DB[(MySQL)]
    end
    B -- HTTPS --> AUTH
    AUTH --> STU & LEC & ADM
    STU & LEC & ADM --> CRS & GRD & ATT & ANN
    CRS & GRD & ATT & ANN --> DB
```

## Modules

| Module | Responsibility | Stories |
|---|---|---|
| Authentication | Login, logout, password hashing, role check | US01 |
| Student | Dashboard, grades, timetable | US02, US03 |
| Lecturer | Grade entry, attendance | US05, US06 |
| Course & timetable | Courses, enrolments, class sessions | US03, US04, US08 |
| Grade | Grade storage and scale validation | US02, US05 |
| Attendance | Attendance per class date | US06 |
| Announcement | Course announcements | US09 |
| Administration | Users, courses, reports | US07, US08, US10 |

## Request flow — "student views grades"

1. The student opens `/grades/` in the browser.
2. Django checks the session; if not logged in → redirect to `/login/`.
3. Django checks the role; if not a student → HTTP 403.
4. The grade module queries `Grades` joined with `Courses` for this student only (BR-02).
5. The template renders the table and returns HTML.

## Security considerations

- Password hashing (Django PBKDF2) — NFR-01.
- Role-based access with decorators on every view — NFR-02.
- CSRF protection on all forms (Django default).
- Input validation in forms (e.g. grade scale) — BR-01.
- Only fake data in the demo; regular database backups in a real deployment — NFR-09.

## Engineering practices (technical excellence)

- **Git workflow:** `main` is always working; the project is individual, so work is committed
  directly to `main` after the tests pass. A team would use `feature/PBxx-name` branches and
  pull requests.
- **CI:** a GitHub Actions workflow (`.github/workflows/tests.yml`) runs the tests on every push.
- **Code standard:** PEP 8.
