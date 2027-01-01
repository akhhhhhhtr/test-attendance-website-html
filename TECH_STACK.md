# Follow one Late click

Start with member #102. Click **Late**, then refresh. Why does the member still appear only once?

| Piece | Role | Read |
| --- | --- | --- |
| HTML | Each row submits its own small form. The clicked button supplies the status. | [index.html](templates/index.html) |
| CSS | A selected button has a different color. Text also describes the current state. | [style.css](static/style.css) |
| Python and Flask | Handle requests, validate the date and status, check the member exists. | [app.py](app.py) |
| SQL and SQLite | Keep identities and dated attendance in two related tables. | [schema.sql](schema.sql) |
| Jinja | Turn each database result into a roster row. | The template's two loops |
| unittest | Submit test requests and check the resulting records. | [test_app.py](test_app.py) |

Python includes SQLite support and unittest. Flask installs Jinja. No separate database service or browser JavaScript is required.

## Read the two tables

- **members** stores one permanent ID and a display name per person. Different IDs may share a name.
- **marks** stores a member ID, day and status. Its foreign key points to a member. Its primary key combines the ID and day, so a member can have at most one mark that day.

A missing mark means **Unmarked**. It would be misleading to fill every missing row with Absent.

## Trace the request

1. The original page used a JavaScript event listener. Now the browser sends a POST to `/members/102/mark` with the displayed day and the clicked button's value, `Late`. The name is never submitted.
2. Flask's `mark()` checks the inputs. SQL parameters go into the `?` slots. An invalid day or status returns 400. An unknown member returns 404.
3. SQLite inserts the record. If #102 already has a mark on this day, `ON CONFLICT` updates just its status. Clear deletes only that ID and day. The app commits the change.
4. A 303 redirect asks the browser to GET the roster again. Refresh repeats the read. The URL fragment brings the edited member back into view.
5. The query starts from every member. The `LEFT JOIN` matches marks for the requested date. Notice where the date condition appears. Moving it to a final `WHERE` clause could hide the very people you still need to check.
6. Jinja loops over members and statuses. Compare the outer loop with `records.forEach` in [attweb.html](attweb.html). Find the fallback text for a missing mark.

## Inspect the saved rows

Stop Flask after trying a few marks. From the project folder start `python` and enter these lines.

```python
import sqlite3
db = sqlite3.connect("file:instance/roll_call.sqlite3?mode=ro", uri=True)
print(db.execute("SELECT id, name FROM members ORDER BY id").fetchall())
print(db.execute("SELECT member_id, day, status FROM marks ORDER BY day, member_id").fetchall())
db.close()
exit()
```

Correct one status in the app and inspect again. Which field changed? Which two stayed fixed?

## Rename a fictional member

Before the first launch, edit the sample names in the schema. Once the file exists, editing those same seed rows won't rename anyone. For a spelling correction, stop the app and use the following in a Python prompt from the project folder.

```python
import sqlite3
db = sqlite3.connect("file:instance/roll_call.sqlite3?mode=rw", uri=True)
db.execute("UPDATE members SET name = ? WHERE id = ?", ("Alya P.", 101))
db.commit()
db.close()
exit()
```

Restart and look at #101 on a day with a mark. Its history stays attached to ID 101. Give a new member a new ID so they never inherit someone else's attendance.
