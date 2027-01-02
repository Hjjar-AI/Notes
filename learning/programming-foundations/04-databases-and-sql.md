# Guide 4: Databases and Basic SQL

[Programming foundations](README.md) · [Learning and research](../README.md)

Your code can be rewritten. Your users' data usually can't. That is why databases deserve real understanding.

## Contents

1. Core ideas
2. Which database?
3. A practice database
4. Creating tables
5. Adding data
6. Reading data
7. Changing and deleting safely
8. Counting and grouping
9. Joins
10. Designing tables
11. Indexes
12. Transactions
13. SQL injection
14. Django ORM
15. Flask with SQLAlchemy
16. Android with Room
17. Migrations
18. Backups
19. Exercises
20. Cheat sheet

---

## 1. Core ideas

A database stores data in **tables**. A table has **columns** (the fields) and **rows** (the records).

```text
users                          tasks
id | name | email              id | user_id | title    | done
---+------+--------------      ---+---------+----------+-----
 1 | Ana  | ana@x.com           1 |    1    | Buy milk |  0
 2 | Omar | omar@x.com          2 |    1    | Call mum |  1
                                3 |    2    | Fix bug  |  0
```

- **Primary key**: a unique ID for each row (`id`).
- **Foreign key**: a column pointing to another table's ID (`tasks.user_id`).
- **Schema**: the design of all tables.
- **Query**: a question or command, written in **SQL**.

## 2. Which database?

| Database | Where it lives | Good for |
|---|---|---|
| SQLite | One file | Learning, Android, small sites |
| PostgreSQL | A server program | Most production web apps |
| MySQL / MariaDB | A server program | Also very common |
| Room | Android library on top of SQLite | Data inside your Android app |

Start with SQLite. Move to PostgreSQL when many users write at the same time or you run several servers. The basic SQL is almost the same.

## 3. A practice database

```bash
sudo apt install sqlite3
sqlite3 practice.db
```

Inside the SQLite shell:

```text
.headers on
.mode column
.tables
.schema tasks
.quit
```

Commands that start with a dot belong to the SQLite shell (`.quit` leaves it). SQL statements end with `;`.

SQLite only enforces foreign keys when `PRAGMA foreign_keys = ON` is set for the connection.

## 4. Creating tables

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE users (
    id         INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL UNIQUE,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE tasks (
    id         INTEGER PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title      TEXT NOT NULL CHECK (length(title) > 0),
    priority   INTEGER NOT NULL DEFAULT 2,
    done       INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1)),
    due_date   TEXT
);
```

| Rule | Meaning |
|---|---|
| `NOT NULL` | A value is required |
| `UNIQUE` | No duplicates |
| `DEFAULT` | Used when you give no value |
| `CHECK` | Custom condition |
| `REFERENCES` | Must point to an existing row |
| `ON DELETE CASCADE` | Deleting the user deletes their tasks |

These rules protect your data even when your code has a bug.

SQLite has few types (`INTEGER`, `REAL`, `TEXT`, `BLOB`) and uses integers for true/false. PostgreSQL has real `BOOLEAN`, `TIMESTAMPTZ` and `NUMERIC` types.

## 5. Adding data

```sql
INSERT INTO users (name, email) VALUES
    ('Ana', 'ana@example.com'),
    ('Omar', 'omar@example.com'),
    ('Lina', 'lina@example.com');

INSERT INTO tasks (user_id, title, priority, done, due_date) VALUES
    (1, 'Buy milk',   3, 0, '2027-01-10'),
    (1, 'Call mum',   1, 1, '2027-01-05'),
    (2, 'Fix bug',    1, 0, '2027-01-08'),
    (2, 'Write docs', 2, 0, NULL);
```

Text uses **single** quotes. A quote inside text is doubled: `'Ana''s list'`.

## 6. Reading data

```sql
SELECT * FROM tasks;
SELECT title, done FROM tasks;
SELECT * FROM tasks WHERE done = 0;
SELECT * FROM tasks WHERE done = 0 AND priority = 1;
SELECT * FROM tasks WHERE priority IN (1, 2);
SELECT * FROM tasks WHERE due_date BETWEEN '2027-01-01' AND '2027-01-09';
SELECT * FROM tasks WHERE title LIKE '%bug%';
SELECT * FROM tasks WHERE due_date IS NULL;
SELECT * FROM tasks ORDER BY due_date DESC, title ASC;
SELECT * FROM tasks ORDER BY id LIMIT 2 OFFSET 2;
SELECT DISTINCT user_id FROM tasks;
SELECT title AS task_name FROM tasks;
```

- `%` matches any text in `LIKE`.
- `NULL` means "no value". `due_date = NULL` never matches. Use `IS NULL`.
- Without `ORDER BY`, the order is not guaranteed.
- Mix `AND` and `OR` with brackets: `WHERE done = 0 AND (priority = 1 OR priority = 2)`.

## 7. Changing and deleting safely

```sql
UPDATE tasks SET done = 1 WHERE id = 1;
DELETE FROM tasks WHERE id = 2;
```

**Forgetting `WHERE` changes or deletes every row.**

Safe habit:

1. Write a `SELECT` with the same `WHERE` and look at the rows.
2. Start a transaction.
3. Run the change and check.
4. `COMMIT` if right, `ROLLBACK` if wrong.

```sql
SELECT * FROM tasks WHERE user_id = 2;

BEGIN;
DELETE FROM tasks WHERE user_id = 2;
SELECT COUNT(*) FROM tasks;
ROLLBACK;
```

Never run destructive SQL that AI wrote on real data without a backup.

## 8. Counting and grouping

```sql
SELECT COUNT(*) FROM tasks;
SELECT COUNT(due_date) FROM tasks;
SELECT MIN(due_date), MAX(due_date), AVG(priority) FROM tasks;

SELECT user_id, COUNT(*) AS total, SUM(done) AS finished
FROM tasks
GROUP BY user_id;

SELECT user_id, COUNT(*) AS open_tasks
FROM tasks
WHERE done = 0
GROUP BY user_id
HAVING COUNT(*) >= 2;
```

- `COUNT(*)` counts rows. `COUNT(column)` skips `NULL`.
- `WHERE` filters rows **before** grouping. `HAVING` filters groups **after**.

## 9. Joins

A join combines tables.

```sql
SELECT users.name, tasks.title
FROM tasks
JOIN users ON users.id = tasks.user_id
ORDER BY users.name;
```

`JOIN` (inner join) keeps only matching pairs. `LEFT JOIN` keeps every row from the left table, even without a match:

```sql
SELECT u.name, COUNT(t.id) AS total
FROM users AS u
LEFT JOIN tasks AS t ON t.user_id = u.id
GROUP BY u.id, u.name;
```

Lina has no tasks. With `LEFT JOIN` she appears with 0. With `JOIN` she disappears.

### Many to many

A task can have many tags and a tag can be on many tasks. Use a third table.

```sql
CREATE TABLE tags (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE task_tags (
    task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    tag_id  INTEGER NOT NULL REFERENCES tags(id)  ON DELETE CASCADE,
    PRIMARY KEY (task_id, tag_id)
);

INSERT INTO tags (name) VALUES ('home'), ('work');
INSERT INTO task_tags (task_id, tag_id) VALUES (1, 1), (3, 2);

SELECT t.title, g.name AS tag
FROM tasks AS t
JOIN task_tags AS tt ON tt.task_id = t.id
JOIN tags AS g ON g.id = tt.tag_id;
```

## 10. Designing tables

- One table per kind of thing.
- Store each fact **once**. Don't copy the user's name into every task. Store `user_id`.
- Never put a list in one column like `"home,work,urgent"`. Use another table.
- Give every table a primary key.
- Add `created_at` and `updated_at` to important tables.
- Use consistent names: plural tables, `snake_case`, `something_id` for foreign keys.
- Never store plain passwords. See [guide 5](05-login-and-permissions.md).

Before coding a feature, write the tables on paper. Ask AI to criticise your design.

## 11. Indexes

An index is like the index of a book. It finds rows without reading the whole table.

```sql
CREATE INDEX idx_tasks_user_done ON tasks (user_id, done);

EXPLAIN QUERY PLAN
SELECT * FROM tasks WHERE user_id = 1 AND done = 0;
```

The plan shows `SEARCH ... USING INDEX` instead of `SCAN`.

- Index columns you often use in `WHERE`, `JOIN` and `ORDER BY`.
- Indexes make writing slightly slower and use space. Don't index everything.
- Primary keys and `UNIQUE` columns are already indexed.

## 12. Transactions

A transaction is a group of changes that happens completely or not at all.

Example: moving money must subtract from one account **and** add to another. A crash between the two must not lose money.

```text
BEGIN;
UPDATE accounts SET balance = balance - 50 WHERE id = 1;
UPDATE accounts SET balance = balance + 50 WHERE id = 2;
COMMIT;
```

If anything fails, run `ROLLBACK`. In Django use `with transaction.atomic():`.

## 13. SQL injection

Never build SQL by gluing user input into a string.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (email TEXT)")
db.execute("INSERT INTO users VALUES ('ana@example.com')")

user_input = "x' OR '1'='1"

# DANGEROUS: the input becomes part of the command
bad = db.execute(f"SELECT * FROM users WHERE email = '{user_input}'").fetchall()

# SAFE: the input stays data
good = db.execute("SELECT * FROM users WHERE email = ?", (user_input,)).fetchall()

print(len(bad), len(good))   # 1 0
```

Use placeholders (`?` in SQLite, `%s` in many PostgreSQL drivers) or an ORM. Search AI-written code for `f"SELECT`.

## 14. Django ORM

The ORM lets you write Python instead of SQL.

```python
from django.conf import settings
from django.db import models


class Task(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              related_name="tasks")
    title = models.CharField(max_length=200)
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
```

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py shell
```

| SQL idea | Django |
|---|---|
| Insert | `Task.objects.create(owner=user, title="Buy milk")` |
| All | `Task.objects.all()` |
| Where | `Task.objects.filter(done=False)` |
| One row | `Task.objects.get(pk=1)` |
| Contains | `Task.objects.filter(title__icontains="bug")` |
| Order | `Task.objects.order_by("title")` |
| Count | `Task.objects.filter(done=True).count()` |
| Update | `Task.objects.filter(pk=1).update(done=True)` |
| Delete | `Task.objects.filter(pk=1).delete()` |

See the SQL that Django builds:

```text
print(Task.objects.filter(done=False).query)
```

**The N+1 problem:** a loop that runs one extra query per row is slow.

```text
for task in Task.objects.all():
    print(task.owner.username)            # one query per task

for task in Task.objects.select_related("owner"):
    print(task.owner.username)            # one query in total
```

Use `select_related` for a single related object and `prefetch_related` for many.

## 15. Flask with SQLAlchemy

```bash
pip install flask flask-sqlalchemy
```

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
db = SQLAlchemy(app)


class Task(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    done: Mapped[bool] = mapped_column(default=False)


with app.app_context():
    db.create_all()
    db.session.add(Task(title="Buy milk"))
    db.session.commit()
    query = db.select(Task).where(Task.done.is_(False))
    for task in db.session.scalars(query):
        print(task.id, task.title)
```

`create_all()` creates missing tables but does **not** change existing ones. For changes use Flask-Migrate.

## 16. Android with Room

```kotlin
@Entity(tableName = "tasks")
data class TaskEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val title: String,
    val done: Boolean = false,
)

@Dao
interface TaskDao {
    @Query("SELECT * FROM tasks ORDER BY id DESC")
    fun observeAll(): Flow<List<TaskEntity>>

    @Insert
    suspend fun insert(task: TaskEntity): Long

    @Update
    suspend fun update(task: TaskEntity)

    @Delete
    suspend fun delete(task: TaskEntity)
}

@Database(entities = [TaskEntity::class], version = 1)
abstract class AppDatabase : RoomDatabase() {
    abstract fun taskDao(): TaskDao
}
```

- **Check your Room version.** Room 3 (package `androidx.room3`) is stable, uses KSP and coroutines, and differs from Room 2 (`androidx.room`) in setup, including how the database is built. Follow the official docs for the one your project uses, and don't let AI mix them.
- A `Flow` query updates the screen automatically when data changes.
- When you change a table, raise `version` and write a migration. Destructive migration options delete users' data.

## 17. Migrations

A migration is a recorded change to the schema.

```sql
ALTER TABLE tasks ADD COLUMN notes TEXT NOT NULL DEFAULT '';
```

Rules:

- Commit migration files to Git.
- Never edit a migration that already ran on real data. Write a new one.
- Back up before migrating.
- Test on a **copy** of real data.
- Adding a column is easy. Renaming or removing one needs care, because old code or old apps may still use it.

## 18. Backups

```bash
sqlite3 app.db ".backup app-backup.db"
pg_dump -Fc mydb > mydb.dump
pg_restore -d mydb_test mydb.dump       # create mydb_test first: createdb mydb_test
```

A backup you never restored is only a hope. Restore into a test database once, and keep a copy on another machine.

## 19. Exercises

Use the practice database.

1. List all open tasks, most urgent first (1 is most urgent).
2. Count tasks per user name.
3. Find users without any task.
4. Mark all of Omar's tasks as done, inside a transaction.
5. Add a `notes` column.

**Answers**

```sql
SELECT * FROM tasks WHERE done = 0 ORDER BY priority, due_date;

SELECT u.name, COUNT(t.id) FROM users u
LEFT JOIN tasks t ON t.user_id = u.id
GROUP BY u.id, u.name;

SELECT u.name FROM users u
LEFT JOIN tasks t ON t.user_id = u.id
WHERE t.id IS NULL;

BEGIN;
UPDATE tasks SET done = 1
WHERE user_id = (SELECT id FROM users WHERE name = 'Omar');
COMMIT;
```

For exercise 5, use the `ALTER TABLE` line from section 17.

## 20. Cheat sheet

```text
SELECT cols FROM t WHERE cond GROUP BY c HAVING cond ORDER BY c LIMIT n
INSERT INTO t (a, b) VALUES (x, y)
UPDATE t SET a = x WHERE cond        <- never forget WHERE
DELETE FROM t WHERE cond             <- never forget WHERE
JOIN = matches only | LEFT JOIN = keep all left rows
BEGIN ... COMMIT / ROLLBACK
Input goes in placeholders, never into the SQL string
```

## Go deeper

- [Database guides](../../backend/databases/README.md)
- [Choosing a database for Django](../../backend/databases/database-choice-for-django.md)
- [PostgreSQL 18 on Ubuntu](../../backend/databases/postgresql-18-on-ubuntu-setup-and-operations.md)
- [SQLite to MariaDB and memcached](../../backend/databases/django-sqlite-to-mariadb-and-memcached.md)
- [Django ORM under load](../../backend/django/django-orm-traffic-spikes-and-request-queuing.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. SQL was checked against the SQLite dialect and PostgreSQL 18 documentation; the injection examples are illustrative and were not executed. No database was created here. Source-only review: nothing in it was executed end to end on the target stack.
