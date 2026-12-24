import unittest
from investigate import investigate


def order(code, day, asset="A", task="Inspect"):
    return dict(evt_code=code, evt_date=f"2026-01-{day:02}", evt_object=asset, evt_standwork=task)


class TestAgent(unittest.TestCase):
    def test_window_and_scope(self):
        rows = [order("t", 10), order("a", 8), order("b", 7), order("c", 10),
                order("d", 11), order("e", 9, "B"), order("f", 9, task="Paint")]
        self.assertEqual(investigate(rows, "t", 2)["prior_matches"], [{"order":"a", "days_before":2}])

    def test_no_history(self):
        self.assertEqual(investigate([order("t", 1)], "t")["prior_matches"], [])

    def test_invalid_inputs(self):
        row = order("t", 1)
        for rows, days in [([], 1), ([row, row], 1), ([row], 0)]:
            with self.assertRaises(ValueError):
                investigate(rows, "t", days)
