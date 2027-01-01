# Club roll call

Take attendance from a ready-made roster. Pick a date, click **Open**, then click a status next to each member. Each click saves immediately. Nobody needs to type a name.

| Choice | Meaning |
| --- | --- |
| Present | Arrived on time |
| Late | Attended, but arrived late |
| Absent | Did not attend |
| Excused | Missed the meeting with permission |
| Clear | Undo this member's mark for the displayed day |

Everyone starts **Unmarked**. An unmarked person hasn't been checked yet. The progress counter measures how much of the roll call is finished, so an absent member also counts as marked.

This is a practice app with six fictional members. Keep it local and use made-up data. Anyone with access to the server can see and change the list.

## Run locally

Extract the ZIP and open a terminal in the folder with `app.py`. If you have the Git bundle instead, run `git clone -b learning/flask-attendance attendance-roster.bundle attendance-lesson` and enter the new folder with `cd attendance-lesson`.

Use Python 3.10 or newer. Create the environment once and activate it each time you return.

**macOS or Linux**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**On either system**

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m flask --app app run --port 5050
```

Expect six passing tests. Open [the roster](http://127.0.0.1:5050). If port 5050 is busy, use 5051 in both the command and address. Stop the server with Ctrl+C. After an edit, restart the server and refresh the page.

## Try a correction

1. Mark #101 Present and #102 Absent. The page should show **2 of 6 marked**.
2. Switch #102 to Late. The total stays at 2. Click Clear on #101. Now it is 1.
3. Open another date. Notice the roster stays the same while the marks change. Return to the original date and restart the app to check persistence.

One roll call is stored per WIB calendar day. The default date uses Western Indonesian Time (UTC+7). If two people edit the same member on the same day, the last saved choice wins.

## Where do the names come from?

[Details in schema.sql](schema.sql) include a short fictional roster. Before the first launch, you can replace the names in the six sample rows. Keep their IDs. On restart, existing IDs are left alone so the seed data won't overwrite your changes. To rename an existing member, see the [database walkthrough](TECH_STACK.md).

The app creates `instance/roll_call.sqlite3`. The [old HTML prototype](attweb.html) is preserved for comparison. Its browser data and the earlier `attendance.sqlite3` file stay separate. Name-only records cannot reliably identify someone on this roster.

## Learn by changing it

- [TECH_STACK.md](TECH_STACK.md) follows a click through Flask, SQL and Jinja.
- [PLAN.md](PLAN.md) has three small assignments with individual tests.
- [ROADMAP.md](ROADMAP.md) explains how to extend the club register.

The app uses [test_app.py](test_app.py) for working examples and [exercises.py](exercises.py) for challenges. Each test gets its own temporary database. Keep your local database, environment and real member information out of Git.
