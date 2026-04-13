
CREATE DATABASE student_registration;
USE student_registration;
CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    department VARCHAR(50),
    course VARCHAR(100)
);
CREATE TABLE courses (
    course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(100),
    faculty VARCHAR(100),
    credits INT
);
CREATE TABLE enrollments (
    enroll_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    course_id INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);
INSERT INTO courses(course_name, faculty, credits)
VALUES
('Database Systems','Dr Kumar',4),
('Operating Systems','Dr Rao',3),
('Computer Networks','Dr Sharma',3);

SELECT * FROM courses;

SELECT * FROM students;
ALTER TABLE students ADD COLUMN course VARCHAR(100);
DESCRIBE students;
DROP TABLE students;




