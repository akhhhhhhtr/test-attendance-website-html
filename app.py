"""Practice roll call. Run with python -m flask --app app run --port 5050."""

import sqlite3
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

WIB = timezone(timedelta(hours=7), "WIB")
STATUSES = ("Present", "Late", "Absent", "Excused")


def valid_day(value):
    """Require a real calendar date written as YYYY-MM-DD."""
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def create_app(database=None):
    app = Flask(__name__)
    if database is None:
        database = Path(app.instance_path) / "roll_call.sqlite3"
    database = Path(database)
    database.parent.mkdir(parents=True, exist_ok=True)

    def connect():
        db = sqlite3.connect(database)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        return db

    with closing(connect()) as db:
        db.executescript(Path(__file__).with_name("schema.sql").read_text(encoding="utf-8"))

    @app.get("/")
    def index():
        today = datetime.now(WIB).date().isoformat()
        day = request.args.get("day", today)
        if not valid_day(day):
            abort(400, "Choose a valid date.")

        # Keep every member, including those without a mark on this date.
        with closing(connect()) as db:
            members = db.execute("""
                SELECT members.id, members.name, marks.status
                FROM members
                LEFT JOIN marks ON marks.member_id = members.id AND marks.day = ?
                ORDER BY members.id
            """, (day,)).fetchall()
            # TODO 3: Count the members who were marked Late on this date.

        marked = sum(1 for member in members if member["status"] is not None)
        # TODO 1: Count how many are here (Present or Late).
        return render_template(
            "index.html", members=members, day=day, today=today,
            statuses=STATUSES, marked=marked,
        )

    @app.post("/members/<int:member_id>/mark")
    def mark(member_id):
        day = request.form.get("day", "")
        status = request.form.get("status", "")
        if not valid_day(day) or status not in (*STATUSES, "Clear"):
            abort(400, "Choose a valid date and attendance status.")
        if member_id > 2**63 - 1:
            abort(404)

        with closing(connect()) as db:
            member = db.execute("SELECT id FROM members WHERE id = ?", (member_id,)).fetchone()
            if member is None:
                abort(404, "Unknown member.")

            if status == "Clear":
                db.execute("DELETE FROM marks WHERE member_id = ? AND day = ?", (member_id, day))
            else:
                # A correction replaces the existing status for this member and day.
                db.execute("""
                    INSERT INTO marks (member_id, day, status) VALUES (?, ?, ?)
                    ON CONFLICT(member_id, day) DO UPDATE SET status = excluded.status
                """, (member_id, day, status))
            db.commit()

        return redirect(url_for("index", day=day, _anchor=f"member-{member_id}"), code=303)

    return app
