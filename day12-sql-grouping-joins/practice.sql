-- Day 12: SQL Aggregate Functions, GROUP BY, HAVING & JOINs
-- Database: student
-- Tables: learners, learner_courses
-- Current data: 5 learners and 5 course rows.
-- Kiran has no course; learner_id 99 (Deep Learning) has no matching learner.

USE student;

-- 1. Aggregate functions
SELECT COUNT(*) AS total_learners FROM learners;
SELECT COUNT(email) AS learners_with_email FROM learners;
SELECT SUM(marks) AS total_marks FROM learners;
SELECT AVG(marks) AS average_marks FROM learners;
SELECT MIN(marks) AS lowest_marks FROM learners;
SELECT MAX(marks) AS highest_marks FROM learners;

-- 2. GROUP BY
SELECT city, COUNT(*) AS total_learners
FROM learners
GROUP BY city;

SELECT city, SUM(marks) AS total_marks
FROM learners
GROUP BY city;

SELECT city, AVG(marks) AS average_marks
FROM learners
GROUP BY city;

-- 3. HAVING
SELECT city, AVG(marks) AS average_marks
FROM learners
GROUP BY city
HAVING AVG(marks) > 90;

SELECT city, SUM(marks) AS total_marks
FROM learners
GROUP BY city
HAVING SUM(marks) > 90;

-- 4. INNER JOIN
SELECT learners.name, learners.city, learner_courses.course
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id;

-- 5. LEFT JOIN
SELECT learners.name, learner_courses.course
FROM learners
LEFT JOIN learner_courses
ON learners.id = learner_courses.learner_id;

-- 6. RIGHT JOIN
SELECT learners.name, learner_courses.course
FROM learners
RIGHT JOIN learner_courses
ON learners.id = learner_courses.learner_id;

-- 7. CROSS JOIN
SELECT learners.name, learner_courses.course
FROM learners
CROSS JOIN learner_courses;

-- 8. JOIN + WHERE
SELECT learners.name, learner_courses.course, learners.marks
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id
WHERE learners.marks > 85;

-- 9. JOIN + GROUP BY
SELECT learner_courses.course,
       COUNT(learners.id) AS total_learners
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id
GROUP BY learner_courses.course;

-- 10. JOIN + GROUP BY + HAVING
SELECT learner_courses.course,
       AVG(learners.marks) AS average_marks
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id
GROUP BY learner_courses.course
HAVING AVG(learners.marks) > 90;

-- 11. JOIN + ORDER BY
SELECT learners.name, learner_courses.course, learners.marks
FROM learners
LEFT JOIN learner_courses
ON learners.id = learner_courses.learner_id
ORDER BY learners.marks DESC;

-- 12. FULL OUTER JOIN simulation in MySQL
SELECT learners.name, learner_courses.course
FROM learners
LEFT JOIN learner_courses
ON learners.id = learner_courses.learner_id
UNION
SELECT learners.name, learner_courses.course
FROM learners
RIGHT JOIN learner_courses
ON learners.id = learner_courses.learner_id;
