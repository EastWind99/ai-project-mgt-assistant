"""Tests for the schedule calculator. Run: python3 -m unittest discover tests"""
import copy
import os
import random
import sys
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "plugins", "project-assistant",
                                "skills", "build-schedule", "scripts"))
from schedule import PlanError, calculate, to_markdown  # noqa: E402


def task(i, est, *deps, **more):
    return {"id": i, "name": i, "owner": i, "estimate": est, "depends_on": list(deps), **more}


def by_id(result):
    return {t["id"]: t for t in result["tasks"]}


EMAILS = {"start": "2027-02-01", "deadline": "2027-03-31",
          "tasks": [task("T-001", 10), task("T-002", 25, "T-001"), task("T-003", 10, "T-002"), task("T-004", 5, "T-003")]}


class HandWorked(unittest.TestCase):
    """Dates below were worked out on a calendar, not by the script."""

    def dates(self, plan):
        return {k: (t["start"], t["finish"], t["slack"]) for k, t in by_id(calculate(plan)).items()}

    def test_one_after_another(self):
        self.assertEqual(self.dates(EMAILS), {
            "T-001": ("2027-02-01", "2027-02-12", 0), "T-002": ("2027-02-15", "2027-03-19", 0),
            "T-003": ("2027-03-22", "2027-04-02", 0), "T-004": ("2027-04-05", "2027-04-09", 0)})
        self.assertEqual(calculate(EMAILS)["deadline"]["working_days_late"], 7)

    def test_day_off_pushes_the_finish(self):
        r = calculate({**EMAILS, "days_off": ["2027-02-15"]})
        self.assertEqual((r["finish"], r["deadline"]["working_days_late"]), ("2027-04-12", 8))

    def test_review_during_testing(self):
        plan = copy.deepcopy(EMAILS)
        plan["tasks"][3]["depends_on"] = ["T-003 SS"]
        r = calculate(plan)
        self.assertEqual((r["finish"], r["deadline"]["working_days_late"]), ("2027-04-02", 2))
        self.assertEqual((by_id(r)["T-004"]["finish"], by_id(r)["T-004"]["slack"]), ("2027-03-26", 5))

    def test_two_paths(self):
        # A 5 days, then B 10 and C 3 side by side, then D 2. C can slip 7.
        d = self.dates({"start": "2027-02-01", "tasks": [task("A", 5), task("B", 10, "A"), task("C", 3, "A"), task("D", 2, "B", "C")]})
        self.assertEqual(d["C"], ("2027-02-08", "2027-02-10", 7))
        self.assertEqual(d["D"], ("2027-02-22", "2027-02-23", 0))

    def test_waiting_time(self):
        d = self.dates({"start": "2027-02-01", "tasks": [task("A", 5), task("B", 1, "A +3d")]})
        self.assertEqual(d["B"], ("2027-02-11", "2027-02-11", 0))

    def test_not_before(self):
        d = self.dates({"start": "2027-02-01", "tasks": [task("A", 2), task("B", 3, "A", not_before="2027-02-13")]})
        self.assertEqual(d["B"], ("2027-02-15", "2027-02-17", 0))
        self.assertEqual(d["A"][2], 8)

    def test_weekend_start(self):
        self.assertEqual(self.dates({"start": "2027-01-30", "tasks": [task("A", 1)]})["A"][:2], ("2027-02-01", "2027-02-01"))

    def test_three_estimates_round_up(self):
        r = by_id(calculate({"start": "2027-02-01", "tasks": [task("A", [5, 8, 15]), task("B", [4, 6, 8])]}))
        self.assertEqual((r["A"]["days"], r["B"]["days"]), (9, 6))  # 52/6 = 8.67, 36/6 = 6

    def test_progress(self):
        plan = {"start": "2027-02-01", "as_of": "2027-02-10", "tasks": [
            task("A", 5, actual_start="2027-02-01", actual_finish="2027-02-09"),
            task("B", 5, actual_start="2027-02-08", remaining=4), task("C", 2, "A"), task("D", 1, "B", "C")]}
        d = self.dates(plan)
        self.assertEqual(d["A"], ("2027-02-01", "2027-02-09", None))
        self.assertEqual(d["B"], ("2027-02-08", "2027-02-15", 0))
        self.assertEqual(d["C"], ("2027-02-10", "2027-02-11", 2))
        self.assertEqual(d["D"][0], "2027-02-16")

    def test_overdue_work_moves_forward(self):
        d = self.dates({"start": "2027-02-01", "as_of": "2027-02-10", "tasks": [
            task("A", 3, actual_start="2027-02-01"), task("B", 2)]})
        self.assertEqual(d["A"][1], "2027-02-10")
        self.assertEqual(d["B"][0], "2027-02-10")

    def test_milestones(self):
        plan = copy.deepcopy(EMAILS)
        plan["tasks"][2]["milestone"] = "M-001"
        plan["milestones"] = [{"id": "M-001", "name": "Tested", "baseline": "2027-03-26"}, {"id": "M-002", "name": "Empty"}]
        r = calculate(plan)
        self.assertEqual((r["milestones"][0]["forecast"], r["milestones"][0]["calendar_days_late"]), ("2027-04-02", 7))
        self.assertIsNone(r["milestones"][1]["forecast"])

    def test_deadline_met(self):
        d = calculate({**EMAILS, "deadline": "2027-04-14"})["deadline"]
        self.assertEqual((d["met"], d["working_days_spare"]), (True, 3))


class Warnings(unittest.TestCase):
    def test_double_booking_long_task_and_owner(self):
        a, b, c = task("A", 5), task("B", 12), task("C", 2)
        a["owner"], b["owner"], c["owner"] = "Sam, Nina", "Sam", None
        text = to_markdown(calculate({"start": "2027-02-01", "tasks": [a, b, c]}))
        self.assertIn("Sam is on A and B at the same time for 5 working days, 2027-02-01 to 2027-02-05", text)
        self.assertIn("B (B) is 12 days long", text)
        self.assertIn("C (C) has no owner", text)
        self.assertIn("No days off were given", text)


class Problems(unittest.TestCase):
    def check(self, words, tasks, **more):
        with self.assertRaises(PlanError) as e:
            calculate({"start": "2027-02-01", "tasks": tasks, **more})
        self.assertIn(words, " ".join(e.exception.args[0]))

    def test_refuses_to_guess(self):
        self.check("no estimate. Ask Sam", [{"id": "A", "owner": "Sam"}])
        self.check("in a loop", [task("A", 1, "B"), task("B", 1, "A")])
        self.check("isn't in the plan", [task("A", 1, "Z")])
        self.check("more than one task", [task("A", 1), task("A", 2)])
        self.check("above 0", [task("A", 0)])
        self.check("best to worst", [task("A", [9, 5, 7])])
        self.check("can't read the dependency", [task("A", 1), task("B", 1, "A after lunch")])
        self.check("not a date", [task("A", 1)], deadline="March 31")
        self.check("which isn't in the plan", [task("A", 1, milestone="M-009")])
        self.check("no tasks", [])


class CheckedASecondWay(unittest.TestCase):
    """Rebuild random schedules one calendar day at a time, then prove slack by actually delaying tasks."""

    def simulate(self, plan, delay=None):
        off = {date.fromisoformat(d) for d in plan["days_off"]}
        tasks = {t["id"]: t for t in plan["tasks"]}
        started, finished, left, day_number = {}, {}, {}, 0
        spans, day = {}, date.fromisoformat(plan["start"])
        hold = {}
        while len(finished) < len(tasks):
            if day.weekday() < 5 and day not in off:
                changed = True
                while changed:
                    changed = False
                    for i, t in tasks.items():
                        if i in started:
                            continue
                        ok = True
                        for dep in t["depends_on"]:
                            p = dep.split()
                            lag = int(p[-1].strip("+d")) if p[-1].startswith("+") else 0
                            ref = started.get(p[0]) if "SS" in p else (finished[p[0]] + 1 if p[0] in finished else None)
                            ok = ok and ref is not None and day_number >= ref + lag
                        if not ok:
                            continue
                        hold.setdefault(i, day_number)
                        if day_number < hold[i] + (delay or {}).get(i, 0):
                            continue
                        started[i], left[i], spans[i], changed = day_number, t["estimate"], [day, None], True
                for i in list(left):
                    left[i] -= 1
                    if left[i] == 0:
                        finished[i], spans[i][1] = day_number, day
                        del left[i]
                day_number += 1
            day += timedelta(days=1)
        return {i: (a.isoformat(), b.isoformat()) for i, (a, b) in spans.items()}, max(b for _, b in spans.values()).isoformat()

    def test_random_schedules(self):
        rng = random.Random(7)
        for _ in range(300):
            tasks = []
            for n in range(rng.randint(1, 9)):
                deps = [f"T{p}" + rng.choice(["", "", " SS", f" +{rng.randint(1, 4)}d", f" SS +{rng.randint(1, 4)}d"])
                        for p in rng.sample(range(n), rng.randint(0, min(n, 3)))]
                tasks.append(task(f"T{n}", rng.randint(1, 12), *deps))
            rng.shuffle(tasks)
            start = date(2027, 1, 1) + timedelta(days=rng.randint(0, 60))
            plan = {"start": start.isoformat(), "tasks": tasks,
                    "days_off": sorted({(start + timedelta(days=rng.randint(0, 60))).isoformat() for _ in range(3)})}
            result = calculate(plan)
            spans, finish = self.simulate(plan)
            self.assertEqual({k: (t["start"], t["finish"]) for k, t in by_id(result).items()}, spans)
            self.assertEqual(result["finish"], finish)
            for t in result["tasks"]:
                self.assertEqual(self.simulate(plan, {t["id"]: t["slack"]})[1], finish, "slack is too big")
                self.assertGreater(self.simulate(plan, {t["id"]: t["slack"] + 1})[1], finish, "slack is too small")


if __name__ == "__main__":
    unittest.main()
