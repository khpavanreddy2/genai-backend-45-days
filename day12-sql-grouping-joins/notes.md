# Day 12 – SQL Aggregate Functions, GROUP BY, HAVING & JOINs

**Roadmap:** 45 Days of GenAI Engineer Journey  
**Day:** 12  
**Status:** Completed  
**Database:** MySQL (`student`)

## Learning objectives
- Use `COUNT()`, `SUM()`, `AVG()`, `MIN()`, and `MAX()`.
- Group rows with `GROUP BY` and filter groups with `HAVING`.
- Combine tables with `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, and `CROSS JOIN`.
- Combine JOINs with `WHERE`, `GROUP BY`, `HAVING`, and `ORDER BY`.

## Practice tables

### `learners`

| id | name | age | marks | city | email |
|---:|---|---:|---:|---|---|
| 1 | Pavan | 23 | 85 | Bengaluru | pavan@gmail.com |
| 2 | Rahul | 22 | 95 | Mysuru | NULL |
| 3 | Priya | 21 | 95 | Chennai | priya@gmail.com |
| 5 | Sneha | 22 | 88 | Hyderabad | sneha@gmail.com |
| 6 | Kiran | 22 | 80 | Bengaluru | NULL |

### `learner_courses`

| learner_id | course |
|---:|---|
| 1 | Python |
| 2 | SQL |
| 3 | Machine Learning |
| 5 | GenAI |
| 99 | Deep Learning |

Kiran (ID 6) has no matching course. Deep Learning (ID 99) has no matching learner. These unmatched records were added for JOIN practice.

## 1. Aggregate functions

| Function | Purpose |
|---|---|
| `COUNT(*)` | Counts all rows, including rows with NULL in some columns. |
| `COUNT(column)` | Counts only non-NULL values in that column. |
| `SUM(column)` | Adds numeric values. |
| `AVG(column)` | Calculates the average. |
| `MIN(column)` | Finds the smallest value. |
| `MAX(column)` | Finds the largest value. |

For the current `learners` table, `COUNT(*)` = 5 and `COUNT(email)` = 3. Aggregate functions such as `SUM`, `AVG`, `MIN`, and `MAX` ignore NULL values in the selected column.

## 2. GROUP BY

`GROUP BY` puts rows with the same value into groups so aggregate functions can calculate a result for each group.

```sql
SELECT city, COUNT(*) AS total_learners
FROM learners
GROUP BY city;
```

```sql
SELECT city, AVG(marks) AS average_marks
FROM learners
GROUP BY city;
```

A selected column that is not aggregated generally needs to be included in the `GROUP BY` clause.

## 3. HAVING

`HAVING` filters groups after grouping and aggregation.

```sql
SELECT city, AVG(marks) AS average_marks
FROM learners
GROUP BY city
HAVING AVG(marks) > 90;
```

### WHERE vs HAVING

| WHERE | HAVING |
|---|---|
| Filters individual rows before grouping. | Filters groups after grouping. |
| Example: `WHERE marks > 80` | Example: `HAVING AVG(marks) > 90` |

Both can be used together:

```sql
SELECT city, AVG(marks) AS average_marks
FROM learners
WHERE marks > 80
GROUP BY city
HAVING AVG(marks) > 90;
```

## 4. JOINs

A JOIN combines related rows from two tables using a matching condition.

### INNER JOIN
Returns only rows with matching values in both tables.

```sql
SELECT learners.name, learners.city, learner_courses.course
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id;
```

Kiran and the unmatched Deep Learning course are excluded.

### LEFT JOIN
Returns every row from the left table and matching rows from the right table. If there is no match, right-table columns contain `NULL`.

```sql
SELECT learners.name, learner_courses.course
FROM learners
LEFT JOIN learner_courses
ON learners.id = learner_courses.learner_id;
```

Kiran appears with `NULL` as the course.

### RIGHT JOIN
Returns every row from the right table and matching rows from the left table. If there is no match, left-table columns contain `NULL`.

```sql
SELECT learners.name, learner_courses.course
FROM learners
RIGHT JOIN learner_courses
ON learners.id = learner_courses.learner_id;
```

Deep Learning appears with `NULL` as the learner name.

### CROSS JOIN
Returns every possible combination of rows from both tables. It does not need an `ON` condition.

```sql
SELECT learners.name, learner_courses.course
FROM learners
CROSS JOIN learner_courses;
```

For 5 learners and 5 course records: `5 × 5 = 25` rows.

### FULL OUTER JOIN and MySQL
MySQL does not support `FULL OUTER JOIN` directly. A common simulation uses `LEFT JOIN` combined with `RIGHT JOIN` using `UNION`:

```sql
SELECT learners.name, learner_courses.course
FROM learners
LEFT JOIN learner_courses
ON learners.id = learner_courses.learner_id
UNION
SELECT learners.name, learner_courses.course
FROM learners
RIGHT JOIN learner_courses
ON learners.id = learner_courses.learner_id;
```

`UNION` removes duplicate rows. `UNION ALL` retains duplicates, so use it only when that is intended and the query avoids duplicating matched rows.

## 5. Combining concepts

### JOIN + WHERE

```sql
SELECT learners.name, learner_courses.course, learners.marks
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id
WHERE learners.marks > 85;
```

### JOIN + GROUP BY

```sql
SELECT learner_courses.course,
       COUNT(learners.id) AS total_learners
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id
GROUP BY learner_courses.course;
```

### JOIN + GROUP BY + HAVING

```sql
SELECT learner_courses.course,
       AVG(learners.marks) AS average_marks
FROM learners
INNER JOIN learner_courses
ON learners.id = learner_courses.learner_id
GROUP BY learner_courses.course
HAVING AVG(learners.marks) > 90;
```

### JOIN + ORDER BY

```sql
SELECT learners.name, learner_courses.course, learners.marks
FROM learners
LEFT JOIN learner_courses
ON learners.id = learner_courses.learner_id
ORDER BY learners.marks DESC;
```

## 6. Important revision points
1. `COUNT(*)` counts rows; `COUNT(column)` counts non-NULL values.
2. `SUM`, `AVG`, `MIN`, and `MAX` perform calculations on values.
3. `GROUP BY` creates groups for aggregate calculations.
4. `WHERE` filters rows; `HAVING` filters groups.
5. `INNER JOIN` returns matching records only.
6. `LEFT JOIN` preserves every row from the left table.
7. `RIGHT JOIN` preserves every row from the right table.
8. `CROSS JOIN` creates all combinations: rows in A × rows in B.
9. MySQL does not directly support `FULL OUTER JOIN`.
10. Use qualified column names such as `learners.marks` when clarity is useful or names are ambiguous.

## 7. Assessment results

- JOIN challenge: **10/10**
- Practical SQL assessment: **8/8**
- Final revision test: **10/10**

**Final revision score: 100%. Day 12 completed.**

## 8. Interview questions
1. What is an aggregate function?
2. What is the difference between `COUNT(*)` and `COUNT(column)`?
3. What does `GROUP BY` do?
4. What is the difference between `WHERE` and `HAVING`?
5. What does `INNER JOIN` return?
6. What is the difference between `LEFT JOIN` and `RIGHT JOIN`?
7. What is a `CROSS JOIN`?
8. How do you calculate the number of rows returned by a CROSS JOIN?
9. Does MySQL support FULL OUTER JOIN directly?
10. How can JOIN, GROUP BY, and HAVING be used together?
