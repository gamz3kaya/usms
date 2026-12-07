# Database Design

SQL source: [database-schema.sql](database-schema.sql) (MySQL 8).

## Changes compared to the lecturer's proposal

| Change | Reason |
|---|---|
| Added `ClassSessions` | The original design had no table for the **timetable** (US03); attendance is now recorded per class session instead of only per date |
| Added `Announcements` | Needed for notifications (US09) |
| `CHECK` on `Grades.grade` | Business rule BR-01 — only the Polish grading scale |
| `UNIQUE (student_id, course_id)` on `Enrollments` | A student cannot enrol twice in the same course |
| `is_active` on `Users` | Admin can deactivate accounts (US07) without deleting history |

## ER diagram

```mermaid
erDiagram
    USERS ||--o| STUDENTS : "is"
    USERS ||--o| LECTURERS : "is"
    LECTURERS ||--o{ COURSES : "teaches"
    STUDENTS ||--o{ ENROLLMENTS : "has"
    COURSES ||--o{ ENROLLMENTS : "has"
    COURSES ||--o{ CLASS_SESSIONS : "is held as"
    STUDENTS ||--o{ GRADES : "receives"
    COURSES ||--o{ GRADES : "for"
    CLASS_SESSIONS ||--o{ ATTENDANCE : "records"
    STUDENTS ||--o{ ATTENDANCE : "has"
    COURSES ||--o{ ANNOUNCEMENTS : "has"
    USERS ||--o{ ANNOUNCEMENTS : "writes"

    USERS {
        int user_id PK
        string username
        string password_hash
        enum role
        bool is_active
    }
    STUDENTS {
        int student_id PK
        int user_id FK
        string full_name
        string email
        string album_number
    }
    LECTURERS {
        int lecturer_id PK
        int user_id FK
        string full_name
        string email
    }
    COURSES {
        int course_id PK
        string course_name
        int ects
        int capacity
        int lecturer_id FK
    }
    ENROLLMENTS {
        int enrollment_id PK
        int student_id FK
        int course_id FK
    }
    CLASS_SESSIONS {
        int session_id PK
        int course_id FK
        date session_date
        time start_time
        time end_time
        string room
    }
    GRADES {
        int grade_id PK
        int student_id FK
        int course_id FK
        decimal grade
        date graded_at
    }
    ATTENDANCE {
        int attendance_id PK
        int session_id FK
        int student_id FK
        enum status
    }
    ANNOUNCEMENTS {
        int announcement_id PK
        int course_id FK
        int author_user_id FK
        string title
        text body
    }
```
