-- Day 11 – SQL Fundamentals (MySQL)
-- These are the queries practised during the lesson.
-- The table was renamed from students to learners.
-- Run statements in order only if you are recreating the exercise.
-- UPDATE, DELETE, ALTER, and RENAME statements change data/schema.

-- Inspect tables and structure
SHOW TABLES;
DESCRIBE students;
DESC students;

-- SELECT basics
SELECT * FROM students;
SELECT name, age FROM students;
SELECT name, marks FROM students;

-- Aliases and DISTINCT
SELECT name AS student_name, marks AS student_marks FROM students;
SELECT DISTINCT city FROM students;
SELECT DISTINCT name, age, city FROM students;

-- WHERE and comparison operators
SELECT * FROM students WHERE marks = 90;
SELECT * FROM students WHERE marks > 85;
SELECT * FROM students WHERE city <> 'Bengaluru';
SELECT * FROM students WHERE marks >= 85;

-- AND, OR, NOT and parentheses
SELECT * FROM students WHERE marks > 80 AND age > 21;
SELECT * FROM students WHERE marks > 90 OR city = 'Bengaluru';
SELECT * FROM students WHERE NOT city = 'Mysuru';
SELECT * FROM students
WHERE marks > 80 AND (city = 'Bengaluru' OR age = 21);

-- BETWEEN / NOT BETWEEN
SELECT * FROM students WHERE age BETWEEN 21 AND 23;
SELECT * FROM students WHERE marks NOT BETWEEN 80 AND 90;

-- IN / NOT IN
SELECT * FROM students WHERE marks IN (75, 85, 95);
SELECT * FROM students WHERE city NOT IN ('Bengaluru', 'Chennai');

-- LIKE / NOT LIKE
SELECT * FROM students WHERE name LIKE 's%';
SELECT * FROM students WHERE name LIKE '%a';
SELECT * FROM students WHERE name LIKE '_____';
SELECT * FROM students WHERE name LIKE '_a%';
SELECT * FROM students WHERE name NOT LIKE 's%';

-- ORDER BY
SELECT * FROM students ORDER BY marks DESC;
SELECT * FROM students ORDER BY age;
SELECT * FROM students ORDER BY age ASC, marks DESC;

-- LIMIT and OFFSET
SELECT * FROM students ORDER BY marks DESC LIMIT 2;
SELECT * FROM students ORDER BY marks DESC LIMIT 2 OFFSET 2;
-- MySQL shorthand: offset, row_count
SELECT * FROM students ORDER BY marks DESC LIMIT 2, 2;

-- NULL handling (email column was added and populated in the session)
SELECT * FROM students WHERE email IS NULL;
SELECT * FROM students WHERE email IS NOT NULL;

-- UPDATE: Rahul's marks (id 2) changed from 90 to 95.
UPDATE students SET marks = 95 WHERE id = 2;
SELECT * FROM students;

-- DELETE: Arjun (id 4) was removed.
DELETE FROM students WHERE name = 'arjun';
SELECT * FROM students;

-- ALTER TABLE: add, modify, and drop a column.
ALTER TABLE students ADD COLUMN course VARCHAR(50);
ALTER TABLE students MODIFY COLUMN course VARCHAR(100);
ALTER TABLE students MODIFY COLUMN email VARCHAR(150);
DESC students;
ALTER TABLE students DROP COLUMN course;
DESC students;

-- Rename table; after this, use learners as the table name.
RENAME TABLE students TO learners;

-- Verify final table
SHOW TABLES;
SELECT * FROM learners;
DESC learners;

-- Discussed but NOT executed (destructive):
-- TRUNCATE TABLE learners; -- removes all rows, keeps table structure
-- DROP TABLE learners;     -- removes the entire table

-- Self-test: try these yourself
-- SELECT name, city FROM learners;
-- SELECT * FROM learners WHERE marks > 85;
-- SELECT * FROM learners WHERE city IN ('Bengaluru', 'Mysuru');
-- SELECT * FROM learners WHERE age BETWEEN 21 AND 23;
-- SELECT * FROM learners WHERE city <> 'Chennai';
-- SELECT * FROM learners WHERE name LIKE 'P%';
-- SELECT * FROM learners ORDER BY marks DESC;
-- SELECT * FROM learners ORDER BY marks DESC LIMIT 2;
-- SELECT * FROM learners WHERE email IS NULL;
