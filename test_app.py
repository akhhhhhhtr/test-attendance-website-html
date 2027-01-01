"""Run with python -m unittest -v. The database is private to each test."""

import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from app import create_app

DAY = "2027-01-08"
NEXT = "2027-01-09"


class RollCallCase(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.database = Path(folder.name) / "test.sqlite3"
        self.app = create_app(self.database)
        self.app.testing = True
        self.client = self.app.test_client()

    def mark(self, member, status, day=DAY):
        return self.client.post(f"/members/{member}/mark", data={"day": day, "status": status})

    def page(self, day=DAY):
        return self.client.get("/", query_string={"day": day}).text

    def rows(self):
        with closing(sqlite3.connect(self.database)) as db:
            return db.execute("SELECT member_id, day, status FROM marks ORDER BY day, member_id").fetchall()


class RollCallTests(RollCallCase):
    def test_roster_starts_unmarked_without_a_name_field(self):
        page = self.page()
        self.assertEqual(page.count("Unmarked"), 6)
        self.assertIn("0 of 6 marked", page)
        self.assertNotIn('name="name"', page)
        for member in range(101, 107):
            self.assertIn(f'action="/members/{member}/mark"', page)
        self.assertEqual(self.rows(), [])

    def test_all_buttons_and_corrections(self):
        for status in ["Present", "Late", "Absent", "Excused"]:
            response = self.mark(101, status)
            self.assertEqual(response.status_code, 303)
            self.assertIn(DAY, response.location)
            page = self.client.get(response.location).text
            self.assertIn(f'<span class="status">{status}</span>', page)
            self.assertEqual(page.count('aria-pressed="true"'), 1)
            self.assertIn("1 of 6 marked", page)
            self.assertEqual(self.rows(), [(101, DAY, status)])

    def test_clear_only_changes_the_selected_date_and_member(self):
        self.mark(101, "Late")
        self.mark(102, "Absent")
        self.mark(101, "Present", NEXT)
        self.mark(101, "Clear")
        self.assertEqual(self.rows(), [(102, DAY, "Absent"), (101, NEXT, "Present")])
        self.assertEqual(self.page().count("Unmarked"), 5)
        self.assertNotIn('class="status">Present', self.page())
        self.assertIn('class="status">Present', self.page(NEXT))

    def test_bad_requests_cannot_change_attendance(self):
        self.mark(101, "Present")
        self.assertEqual(self.mark(999, "Late").status_code, 404)
        self.assertEqual(self.mark(101, "Unknown").status_code, 400)
        self.assertEqual(self.mark(101, "Clear", "2027-02-30").status_code, 400)
        self.assertEqual(self.client.get("/?day=tomorrow").status_code, 400)
        self.assertEqual(self.client.post("/members/101/mark").status_code, 400)
        self.assertEqual(self.client.get("/members/101/mark").status_code, 405)
        self.assertEqual(self.rows(), [(101, DAY, "Present")])

    def test_two_browsers_and_restart(self):
        other = self.app.test_client()
        self.page()
        other.get("/")
        self.mark(101, "Late")
        other.post("/members/102/mark", data={"status": "Excused", "day": DAY})
        restarted = create_app(self.database).test_client()
        page = restarted.get(f"/?day={DAY}").text
        self.assertIn("2 of 6 marked", page)
        self.assertEqual(self.rows(), [(101, DAY, "Late"), (102, DAY, "Excused")])

    def test_same_display_name_distinct_members(self):
        with closing(sqlite3.connect(self.database)) as db:
            db.execute("UPDATE members SET name = ? WHERE id IN (101, 102)", ("<b>Sam</b>",))
            db.commit()
        self.mark(101, "Present")
        self.mark(102, "Absent")
        self.assertEqual(self.page().count("<h3>&lt;b&gt;Sam&lt;/b&gt;</h3>"), 2)
        self.assertEqual(self.rows(), [(101, DAY, "Present"), (102, DAY, "Absent")])
