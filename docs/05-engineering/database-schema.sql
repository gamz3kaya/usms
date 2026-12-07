-- USMS database schema (MySQL 8)
-- Based on the lecturer's proposal (7 Dec 2026), extended with:
--   * ClassSessions  - needed for the timetable (US03) and attendance per class
--   * Announcements  - needed for US09
--   * UNIQUE / CHECK constraints for business rules BR-01 and BR-02

CREATE DATABASE IF NOT EXISTS usms;
USE usms;

CREATE TABLE Users (
    user_id        INT AUTO_INCREMENT PRIMARY KEY,
    username       VARCHAR(100) NOT NULL UNIQUE,
    password_hash  VARCHAR(255) NOT NULL,
    role           ENUM('student', 'lecturer', 'admin') NOT NULL,
    is_active      BOOLEAN NOT NULL DEFAULT TRUE,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Students (
    student_id     INT AUTO_INCREMENT PRIMARY KEY,
    user_id        INT NOT NULL UNIQUE,
    full_name      VARCHAR(150) NOT NULL,
    email          VARCHAR(150) UNIQUE,
    album_number   VARCHAR(20) UNIQUE,          -- student ID number
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

CREATE TABLE Lecturers (
    lecturer_id    INT AUTO_INCREMENT PRIMARY KEY,
    user_id        INT NOT NULL UNIQUE,
    full_name      VARCHAR(150) NOT NULL,
    email          VARCHAR(150) UNIQUE,
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

CREATE TABLE Courses (
    course_id      INT AUTO_INCREMENT PRIMARY KEY,
    course_name    VARCHAR(150) NOT NULL,
    ects           TINYINT,
    capacity       INT DEFAULT 30,
    lecturer_id    INT,
    FOREIGN KEY (lecturer_id) REFERENCES Lecturers(lecturer_id)
);

CREATE TABLE Enrollments (
    enrollment_id  INT AUTO_INCREMENT PRIMARY KEY,
    student_id     INT NOT NULL,
    course_id      INT NOT NULL,
    enrolled_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id)  REFERENCES Courses(course_id)
);

-- One row per class meeting: used for the timetable and for attendance
CREATE TABLE ClassSessions (
    session_id     INT AUTO_INCREMENT PRIMARY KEY,
    course_id      INT NOT NULL,
    session_date   DATE NOT NULL,
    start_time     TIME NOT NULL,
    end_time       TIME NOT NULL,
    room           VARCHAR(30),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);

CREATE TABLE Grades (
    grade_id       INT AUTO_INCREMENT PRIMARY KEY,
    student_id     INT NOT NULL,
    course_id      INT NOT NULL,
    grade          DECIMAL(2,1) NOT NULL,
    graded_at      DATE NOT NULL,
    CHECK (grade IN (2.0, 3.0, 3.5, 4.0, 4.5, 5.0)),   -- BR-01 Polish scale
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id)  REFERENCES Courses(course_id)
);

CREATE TABLE Attendance (
    attendance_id  INT AUTO_INCREMENT PRIMARY KEY,
    session_id     INT NOT NULL,
    student_id     INT NOT NULL,
    status         ENUM('present', 'absent', 'excused') NOT NULL,   -- BR-04
    UNIQUE (session_id, student_id),
    FOREIGN KEY (session_id) REFERENCES ClassSessions(session_id),
    FOREIGN KEY (student_id) REFERENCES Students(student_id)
);

CREATE TABLE Announcements (
    announcement_id INT AUTO_INCREMENT PRIMARY KEY,
    course_id       INT NOT NULL,
    author_user_id  INT NOT NULL,
    title           VARCHAR(200) NOT NULL,
    body            TEXT NOT NULL,
    published_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id)      REFERENCES Courses(course_id),
    FOREIGN KEY (author_user_id) REFERENCES Users(user_id)
);
