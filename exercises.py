"""Optional challenges. Run the class for your current exercise in PLAN.md."""

from test_app import NEXT, RollCallCase


class Here(RollCallCase):
    def test_present_and_late_count_as_here(self):
        self.assertIn("Here: 0", self.page())
        self.mark(101, "Present")
        self.mark(102, "Late")
        self.mark(103, "Absent")
        self.mark(104, "Excused")
        self.assertIn("Here: 2", self.page())
        self.mark(101, "Clear")
        self.assertIn("Here: 1", self.page())


class Complete(RollCallCase):
    def test_completion_changes_after_clear(self):
        self.assertNotIn("Roll call complete", self.page())
        for member in range(101, 107):
            self.mark(member, "Absent")
        self.assertIn("Roll call complete", self.page())
        self.mark(106, "Clear")
        self.assertNotIn("Roll call complete", self.page())


class LateCount(RollCallCase):
    def test_late_count_is_for_one_date(self):
        self.mark(101, "Late")
        self.mark(102, "Late")
        self.mark(103, "Present")
        self.mark(104, "Late", NEXT)
        self.assertIn("Late: 2", self.page())
        self.assertIn("Late: 1", self.page(NEXT))
        self.mark(101, "Present")
        self.assertIn("Late: 1", self.page())
