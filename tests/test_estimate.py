"""Tests for the estimate calculator. Expected values were worked out by hand."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "plugins", "project-assistant",
                                "skills", "estimate-work", "scripts"))
from estimate import WorkError, calculate, to_markdown  # noqa: E402

PAST = [
    {"id": "H-001", "type": "Email feature", "size": "M", "quantity": 2, "estimated": 12, "actual": 15},
    {"id": "H-002", "type": "Email feature", "size": "M", "quantity": 3, "estimated": 15, "actual": 21},
    {"id": "H-003", "type": "Text messages", "size": "L", "quantity": 2, "estimated": 20, "actual": 28},
    {"id": "H-004", "type": "Page design", "size": "S", "estimated": 5, "actual": 6},
    {"id": "H-005", "type": "Email feature", "size": "m ", "quantity": 4, "estimated": 18, "actual": 18},
]


def run(*methods, past=PAST, **task):
    return calculate({"past_work": past, "tasks": [{"id": "T-001", "name": "Build", "methods": list(methods), **task}]})


def one(method, **more):
    return run({"method": method, **more})["tasks"][0]["methods"][0]


class Techniques(unittest.TestCase):
    def check(self, r, days, low, high, sd=None):
        self.assertAlmostEqual(r["days"], days, places=4)
        self.assertAlmostEqual(r["low"], low, places=4)
        self.assertAlmostEqual(r["high"], high, places=4)
        if sd is not None:
            self.assertAlmostEqual(r["sd"], sd, places=4)

    def test_pert(self):
        self.check(one("three_point", days=[15, 25, 40]), 155 / 6, 15, 40, 25 / 6)

    def test_triangular(self):
        self.check(one("three_point", days=[15, 25, 40], formula="triangular"), 80 / 3, 15, 40)

    def test_tshirt_uses_the_middle(self):
        self.check(one("tshirt", size="M"), 18, 15, 21)

    def test_analogous(self):
        self.check(one("analogous", like=["H-001", "H-005"]), 16.5, 15, 18)
        self.check(one("analogous", like=["H-001"], factor=1.2, reason="Bigger"), 18, 18, 18)

    def test_parametric(self):
        # 54 days for 9 templates is 6 each. Lowest rate 4.5, highest 7.5.
        self.check(one("parametric", type="email feature", quantity=2), 12, 9, 15)

    def test_bottom_up(self):
        # 3 + (2+16+9)/6 + (1+8+9)/6 = 3 + 4.5 + 3. Spread: sqrt((7/6)^2 + (8/6)^2)
        r = one("bottom_up", parts=[{"name": "a", "days": 3}, {"name": "b", "days": [2, 4, 9]}, {"name": "c", "days": [1, 2, 9]}])
        self.check(r, 10.5, 6, 21, (113 ** 0.5) / 6)
        self.assertIsNone(one("bottom_up", parts=[{"name": "a", "days": 3}])["sd"])

    def test_expert(self):
        self.check(one("expert", opinions=[{"by": "Sam", "days": 10}, {"by": "Nina", "days": [8, 11, 14]}]), 10.5, 8, 14)


class Choosing(unittest.TestCase):
    pert = {"method": "three_point", "days": [15, 25, 40]}
    size = {"method": "tshirt", "size": "M"}

    def test_does_not_pick_when_they_disagree(self):
        t = run(self.pert, self.size)["tasks"][0]
        self.assertTrue(t["differ"])
        self.assertIsNone(t["duration"])
        self.assertIn("Not decided", to_markdown({"tasks": [t], "history": None}))

    def test_uses_the_choice(self):
        t = run(self.pert, self.size, use="three_point")["tasks"][0]
        self.assertEqual((t["used"], t["duration"]), ("three_point", 26))

    def test_close_answers_use_the_first(self):
        t = run(self.size, {"method": "analogous", "like": ["H-001", "H-005"]})["tasks"][0]
        self.assertEqual((t["differ"], t["used"], t["duration"]), (False, "tshirt", 18))

    def test_part_time_takes_longer(self):
        self.assertEqual(run(self.size, availability=0.5)["tasks"][0]["duration"], 36)
        self.assertEqual(run({"method": "three_point", "days": [1, 1, 1]}, availability=0.4)["tasks"][0]["duration"], 3)
        self.assertEqual(run({"method": "expert", "opinions": [{"by": "S", "days": 3}]}, availability=0.1)["tasks"][0]["duration"], 30)


class Notes(unittest.TestCase):
    def test_history_is_reported_not_applied(self):
        r = run({"method": "tshirt", "size": "M"})
        self.assertAlmostEqual(r["history"]["ratio"], 88 / 70)
        self.assertEqual(r["tasks"][0]["effort"], 18)
        self.assertIn("1.26 times its estimate, across 5 items", to_markdown(r))

    def test_thin_evidence_and_disagreement(self):
        self.assertIn("based on only 1 past item", one("tshirt", size="L")["notes"][0])
        self.assertEqual(one("tshirt", size="M")["notes"], [])
        self.assertIn("people disagree, from 5 to 12", one("expert", opinions=[{"by": "A", "days": 5}, {"by": "B", "days": 12}])["notes"][0])


class Problems(unittest.TestCase):
    def check(self, words, *methods, **more):
        with self.assertRaises(WorkError) as e:
            run(*methods, **more)
        self.assertIn(words, " ".join(e.exception.args[0]))

    def test_refuses_to_guess(self):
        self.check("no estimate given yet")
        self.check("can't be turned into days", {"method": "tshirt", "size": "M"}, past=[])
        self.check("no past work has size 'XL'", {"method": "tshirt", "size": "XL"})
        self.check("no past work found for H-099", {"method": "analogous", "like": ["H-099"]})
        self.check("say why the factor", {"method": "analogous", "like": ["H-001"], "factor": 2})
        self.check("has a quantity", {"method": "parametric", "type": "Page design", "quantity": 2})
        self.check("best to worst", {"method": "three_point", "days": [9, 5, 7]})
        self.check("needs [best, likely, worst]", {"method": "three_point", "days": 5})
        self.check("who gave it", {"method": "expert", "opinions": [{"days": 5}]})
        self.check("unknown method", {"method": "guess"})
        self.check("availability", {"method": "tshirt", "size": "M"}, availability=0)
        self.check("isn't one of its methods", {"method": "tshirt", "size": "M"}, use="expert")
        self.check("actual days", {"method": "tshirt", "size": "M"}, past=[{"id": "H-001", "size": "M"}])


if __name__ == "__main__":
    unittest.main()
