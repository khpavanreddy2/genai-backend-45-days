# Day 11 – SQL Fundamentals

**45 Days of GenAI Engineer Journey | Day 11 | Status: Completed**

## 1. Database basics
- A **database** is an organized collection of data.
- A **table** stores related data.
- A **row** is one record.
- A **column** is one field or attribute.
- **SQL** (Structured Query Language) is used to work with relational databases.

## 2. SQL command categories

| Category | Purpose | Examples |
|---|---|---|
| DDL | Define/change structures | CREATE, ALTER, DROP, TRUNCATE |
| DML | Change records | INSERT, UPDATE, DELETE |
| DQL | Retrieve data | SELECT |
| DCL | Manage permissions | GRANT, REVOKE |
| TCL | Manage transactions | COMMIT, ROLLBACK, SAVEPOINT |

## 3. SELECT, aliases, DISTINCT
```sql
SELECT * FROM learners;
SELECT name, age FROM learners;

SELECT name AS learner_name, marks AS learner_marks
FROM learners;

SELECT DISTINCT city FROM learners;
SELECT DISTINCT name, age, city FROM learners;
```
`SELECT *` returns all columns. Select named columns to return only those fields. `AS` gives a result column a temporary alias. `DISTINCT` removes duplicate result rows; with multiple columns it returns unique combinations.

## 4. WHERE and comparison operators
`WHERE` filters rows by a condition.

| Operator | Meaning |
|---|---|
| `=` | Equal |
| `>` / `<` | Greater / less than |
| `>=` / `<=` | Greater/less than or equal |
| `!=` / `<>` | Not equal |

SQL equality uses `=`, not `==`.

```sql
SELECT * FROM learners WHERE marks = 95;
SELECT * FROM learners WHERE marks > 85;
SELECT * FROM learners WHERE city <> 'Bengaluru';
```

## 5. Logical operators
- `AND`: all conditions must be true.
- `OR`: at least one condition must be true.
- `NOT`: reverses a condition.

```sql
SELECT * FROM learners WHERE marks > 80 AND age > 21;
SELECT * FROM learners WHERE marks > 90 OR city = 'Bengaluru';
SELECT * FROM learners WHERE NOT city = 'Mysuru';

SELECT * FROM learners
WHERE marks > 80
  AND (city = 'Bengaluru' OR age = 21);
```
Use parentheses to group combined conditions clearly.

## 6. BETWEEN and NOT BETWEEN
`BETWEEN` includes both endpoints.

```sql
SELECT * FROM learners WHERE age BETWEEN 21 AND 23;
SELECT * FROM learners WHERE marks NOT BETWEEN 80 AND 90;
```

## 7. IN and NOT IN
`IN` matches any value in a list; `NOT IN` excludes the listed values.

```sql
SELECT * FROM learners WHERE marks IN (75, 85, 95);
SELECT * FROM learners
WHERE city NOT IN ('Bengaluru', 'Chennai');
```

## 8. LIKE and NOT LIKE
`LIKE` matches text patterns.

| Wildcard | Meaning |
|---|---|
| `%` | Zero or more characters |
| `_` | Exactly one character |

```sql
SELECT * FROM learners WHERE name LIKE 's%';    -- starts with s
SELECT * FROM learners WHERE name LIKE '%a';    -- ends with a
SELECT * FROM learners WHERE name LIKE '_____'; -- exactly five characters
SELECT * FROM learners WHERE name LIKE '_a%';   -- second character is a
SELECT * FROM learners WHERE name NOT LIKE 's%';
```
Case sensitivity depends on collation. In our MySQL table, `LIKE 's%'` matched `Sneha`.

## 9. ORDER BY
- `ASC` sorts ascending and is the default.
- `DESC` sorts descending.
- With multiple sort columns, later columns break ties in earlier columns.

```sql
SELECT * FROM learners ORDER BY marks DESC;
SELECT * FROM learners ORDER BY age ASC;
SELECT * FROM learners ORDER BY age ASC, marks DESC;
```

## 10. LIMIT and OFFSET
`LIMIT` restricts the number of returned rows. `OFFSET` skips rows first. Use `ORDER BY` for predictable pagination.

```sql
SELECT * FROM learners ORDER BY marks DESC LIMIT 2;
SELECT * FROM learners ORDER BY marks DESC LIMIT 2 OFFSET 2;

-- MySQL shorthand: LIMIT offset, row_count
SELECT * FROM learners ORDER BY marks DESC LIMIT 2, 2;
```

## 11. NULL values
`NULL` means missing or unknown. It is not zero, an empty string, or the text `'NULL'`. Use `IS NULL` / `IS NOT NULL`, not `= NULL`.

```sql
SELECT * FROM learners WHERE email IS NULL;
SELECT * FROM learners WHERE email IS NOT NULL;
```

## 12. UPDATE
`UPDATE` modifies existing records. Always check the `WHERE` condition; without it, every row may be updated.

```sql
UPDATE learners
SET marks = 95
WHERE id = 2;
```

## 13. DELETE
`DELETE` removes rows. Without `WHERE`, all rows are removed, but the table remains.

```sql
DELETE FROM learners
WHERE name = 'Arjun';
```

## 14. ALTER TABLE
Add a column:
```sql
ALTER TABLE learners ADD COLUMN course VARCHAR(50);
```
Modify a column's type/size:
```sql
ALTER TABLE learners MODIFY COLUMN course VARCHAR(100);
ALTER TABLE learners MODIFY COLUMN email VARCHAR(150);
```
Remove a column:
```sql
ALTER TABLE learners DROP COLUMN course;
```
Inspect the structure:
```sql
DESCRIBE learners;
-- or
DESC learners;
```

## 15. Rename a table
```sql
RENAME TABLE students TO learners;
```
This changes the table name while preserving its records and columns.

## 16. DELETE vs TRUNCATE vs DROP

| Command | Effect |
|---|---|
| `DELETE FROM table WHERE ...` | Removes selected rows; without WHERE, removes all rows |
| `TRUNCATE TABLE table` | Removes all rows but keeps the table structure |
| `DROP TABLE table` | Removes the whole table, including its structure and data |

These are potentially destructive. Verify the table and intended effect before running them. We discussed `TRUNCATE` and `DROP` but did not execute them on our practice table.

## 17. Our practice table – final observed state

During the session:
1. Added `email`; populated it for IDs 1, 3, and 5.
2. Updated Rahul's marks (ID 2) from 90 to 95.
3. Deleted Arjun (ID 4).
4. Added `course`, modified its size, then dropped it.
5. Modified `email` to `VARCHAR(150)`.
6. Renamed `students` to `learners`.

Final observed records:

| id | name | age | marks | city | email |
|---:|---|---:|---:|---|---|
| 1 | Pavan | 23 | 85 | Bengaluru | pavan@gmail.com |
| 2 | Rahul | 22 | 95 | Mysuru | NULL |
| 3 | Priya | 21 | 95 | Chennai | priya@gmail.com |
| 5 | Sneha | 22 | 88 | Hyderabad | sneha@gmail.com |

Final columns: `id`, `name`, `age`, `marks`, `city`, `email`.

## 18. Interview revision questions
1. What is the difference between a database, table, row, and column?
2. Explain DDL, DML, and DQL.
3. What does `DISTINCT` do?
4. Why does SQL use `=` instead of `==`?
5. What is the difference between `AND` and `OR`?
6. Is `BETWEEN` inclusive?
7. What do `%` and `_` mean in `LIKE`?
8. What is the default direction of `ORDER BY`?
9. Why use `ORDER BY` with `LIMIT` for pagination?
10. Why use `IS NULL` instead of `= NULL`?
11. Compare `UPDATE` and `DELETE`.
12. Compare `ADD COLUMN`, `MODIFY COLUMN`, and `DROP COLUMN`.
13. Explain `DELETE` vs `TRUNCATE` vs `DROP`.

## 19. Self-test
Try these without looking at your earlier queries:
1. Display only `name` and `city`.
2. Find learners with marks greater than 85.
3. Find learners from Bengaluru or Mysuru.
4. Find learners aged between 21 and 23.
5. Find learners whose city is not Chennai.
6. Find names starting with `P`.
7. Sort learners by marks from highest to lowest.
8. Display the two highest-scoring learners.
9. Find learners whose email is missing.
10. Update a learner's city using their ID, then verify the result.

---
**Day 11 completed.** Aggregate functions, `GROUP BY`, `HAVING`, and `JOIN` belong to Day 12.
