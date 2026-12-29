#!/usr/bin/env python3
"""Calculate a project schedule: dates, critical path, slack and overlaps.

Usage:  python3 schedule.py plan.json            (Markdown tables)
        python3 schedule.py plan.json --json     (full results as JSON)

plan.json:
{
  "start": "2027-02-01",
  "deadline": "2027-03-31",              optional
  "as_of": "2027-02-10",                 optional; unstarted work can't be planned before this
  "days_off": ["2027-02-15"],            optional
  "work_week": ["Mon","Tue","Wed","Thu","Fri"],   optional; this is the default
  "tasks": [
    {"id": "T-001", "name": "Design", "owner": "Sam", "estimate": 10,
     "depends_on": [], "milestone": "M-001"},
    {"id": "T-002", "name": "Build", "owner": "Sam", "estimate": [15, 20, 35],
     "depends_on": ["T-001"]}
  ],
  "milestones": [{"id": "M-001", "name": "Design approved", "baseline": "2027-02-12"}]
}

estimate    whole working days, or [best, likely, worst], which becomes
            (best + 4 x likely + worst) / 6, rounded up to a whole day.
depends_on  "T-001"          starts after T-001 finishes
            "T-001 +3d"      starts 3 working days after T-001 finishes
            "T-001 SS"       can start when T-001 starts
            "T-001 SS +5d"   can start 5 working days after T-001 starts
Optional per task: not_before, actual_start, actual_finish, and remaining
(working days left, counted from as_of).

Slack is how many working days a task can slip without moving the project's
last finish date. Tasks with no slack are on the critical path.
"""
import json
import math
import re
import sys
from datetime import date, timedelta

DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DEPENDENCY = re.compile(r"^(\S+)(?:\s+(FS|SS))?(?:\s*([+-]\s*\d+)\s*d?)?$")
ONE_DAY = timedelta(days=1)


class PlanError(Exception):
    """The plan can't be calculated. args[0] is a list of problems."""


def parse_date(value, label, problems):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        problems.append(f"{label}: '{value}' is not a date in YYYY-MM-DD form")
        return None


class Calendar:
    """Counts working days from a base date."""

    def __init__(self, base, work_week, days_off):
        self.base, self.work_week, self.days_off = base, work_week, days_off
        self.days, self._next = [], base

    def is_work_day(self, day):
        return day.weekday() in self.work_week and day not in self.days_off

    def _extend(self):
        if self.is_work_day(self._next):
            self.days.append(self._next)
        self._next += ONE_DAY

    def index(self, day):
        """Number of working days from the base up to, not including, day."""
        while self._next < day:
            self._extend()
        return sum(1 for d in self.days if d < day)

    def day(self, index):
        while len(self.days) <= index:
            self._extend()
        return self.days[index]


def read_estimate(task, problems):
    est = task.get("estimate")
    label = task["id"]
    if est is None:
        problems.append(f"{label} ({task.get('name', '')}): no estimate. Ask {task.get('owner') or 'the owner'}")
        return None
    values = est if isinstance(est, list) else [est]
    if len(values) not in (1, 3) or any(isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0 for v in values):
        problems.append(f"{label}: estimate must be a number of days above 0, or [best, likely, worst]")
        return None
    if len(values) == 3:
        best, likely, worst = values
        if not best <= likely <= worst:
            problems.append(f"{label}: estimate must run from best to worst, such as [5, 8, 15]")
            return None
        return math.ceil(round((best + 4 * likely + worst) / 6, 9))
    return math.ceil(round(values[0], 9))


def find_order(tasks):
    """Order tasks so each comes after the ones it depends on."""
    order, done = [], set()
    while len(order) < len(tasks):
        ready = [i for i in tasks if i not in done and all(p in done for p, _, _ in tasks[i]["deps"])]
        if not ready:
            loop = ", ".join(i for i in tasks if i not in done)
            raise PlanError([f"These tasks depend on each other in a loop, or on tasks in one: {loop}"])
        order += ready
        done.update(ready)
    return order


def calculate(plan):
    problems = []
    start = parse_date(plan.get("start"), "start", problems)
    deadline = parse_date(plan["deadline"], "deadline", problems) if plan.get("deadline") else None
    as_of = parse_date(plan["as_of"], "as_of", problems) if plan.get("as_of") else None
    days_off = {parse_date(d, "days_off", problems) for d in plan.get("days_off", [])}
    names = plan.get("work_week", DAY_NAMES[:5])
    bad_days = [n for n in names if n not in DAY_NAMES]
    if bad_days or not names:
        problems.append("work_week must list days such as Mon, Tue")
    work_week = {DAY_NAMES.index(n) for n in names if n in DAY_NAMES}

    tasks = {}
    for raw in plan.get("tasks", []):
        if not raw.get("id"):
            problems.append(f"A task has no ID: {raw.get('name', raw)}")
            continue
        if raw["id"] in tasks:
            problems.append(f"{raw['id']} is used for more than one task")
            continue
        t = {"id": raw["id"], "name": raw.get("name", ""), "owner": raw.get("owner") or None,
             "milestone": raw.get("milestone") or None, "remaining": raw.get("remaining"), "deps": []}
        for key in ("not_before", "actual_start", "actual_finish"):
            t[key] = parse_date(raw[key], f"{t['id']} {key}", problems) if raw.get(key) else None
        t["days"] = None if t["actual_finish"] and raw.get("estimate") is None else read_estimate(raw, problems)
        for text in raw.get("depends_on", []):
            m = DEPENDENCY.match(text.strip())
            if not m:
                problems.append(f"{t['id']}: can't read the dependency '{text}'")
                continue
            t["deps"].append((m[1], m[2] or "FS", int((m[3] or "0").replace(" ", ""))))
        if t["remaining"] is not None:
            if isinstance(t["remaining"], bool) or not isinstance(t["remaining"], (int, float)) or t["remaining"] <= 0:
                problems.append(f"{t['id']}: remaining must be above 0. If the task is finished, give actual_finish")
            elif not t["actual_start"] or not as_of:
                problems.append(f"{t['id']}: remaining also needs actual_start, and as_of for the plan")
        if t["actual_start"] and t["actual_finish"] and t["actual_finish"] < t["actual_start"]:
            problems.append(f"{t['id']}: actual_finish is before actual_start")
        tasks[t["id"]] = t
    if not tasks:
        problems.append("The plan has no tasks")
    for t in tasks.values():
        for p, _, _ in t["deps"]:
            if p not in tasks:
                problems.append(f"{t['id']} depends on {p}, which isn't in the plan")
    milestones = {}
    for raw in plan.get("milestones", []):
        base = parse_date(raw["baseline"], f"{raw.get('id')} baseline", problems) if raw.get("baseline") else None
        milestones[raw.get("id")] = {"id": raw.get("id"), "name": raw.get("name", ""), "baseline": base}
    for t in tasks.values():
        if t["milestone"] and t["milestone"] not in milestones:
            problems.append(f"{t['id']} belongs to milestone {t['milestone']}, which isn't in the plan")
    if problems:
        raise PlanError(problems)

    order = find_order(tasks)
    known = [d for t in tasks.values() for d in (t["actual_start"], t["actual_finish"]) if d]
    cal = Calendar(min([start] + known), work_week, days_off)
    first = cal.index(start)
    now = cal.index(as_of) if as_of else first

    # Forward pass. "es" is the first working day used; "ef" is the first one free afterward.
    for i in order:
        t = tasks[i]
        t["state"] = "Done" if t["actual_finish"] else "In progress" if t["actual_start"] else "Not started"
        if t["state"] == "Done":
            t["ef"] = cal.index(t["actual_finish"] + ONE_DAY)
            t["es"] = cal.index(t["actual_start"]) if t["actual_start"] else max(0, t["ef"] - (t["days"] or 1))
            continue
        if t["state"] == "In progress":
            t["es"] = cal.index(t["actual_start"])
            if t["remaining"] is not None:
                t["ef"] = max(now, t["es"]) + math.ceil(round(t["remaining"], 9))
            else:
                t["ef"] = max(t["es"] + t["days"], now + 1 if as_of else 0)
            continue
        options = [first, now]
        if t["not_before"]:
            options.append(cal.index(t["not_before"]))
        for p, kind, lag in t["deps"]:
            options.append((tasks[p]["ef"] if kind == "FS" else tasks[p]["es"]) + lag)
        t["es"] = max(options)
        t["ef"] = t["es"] + t["days"]

    # Backward pass, for slack. Started work no longer waits on anything.
    end = max(t["ef"] for t in tasks.values())
    followers = {i: [] for i in tasks}
    for i, t in tasks.items():
        if t["state"] == "Not started":
            for p, kind, lag in t["deps"]:
                followers[p].append((i, kind, lag))
    for i in reversed(order):
        t = tasks[i]
        length = t["ef"] - t["es"]
        latest = end
        for f, kind, lag in followers[i]:
            limit = tasks[f]["ls"] - lag
            if kind == "FS":
                latest = min(latest, limit)
            elif t["state"] == "Not started":
                latest = min(latest, limit + length)
        t["ls"] = latest - length
        t["slack"] = None if t["state"] == "Done" else t["ls"] - t["es"]

    def show(t):
        return {"start": cal.day(t["es"]).isoformat() if not t["actual_start"] else t["actual_start"].isoformat(),
                "finish": cal.day(t["ef"] - 1).isoformat() if not t["actual_finish"] else t["actual_finish"].isoformat()}

    rows = [{"id": t["id"], "name": t["name"], "owner": t["owner"], "milestone": t["milestone"],
             "depends_on": [p + (" SS" if k == "SS" else "") + (f" {lag:+d}d" if lag else "") for p, k, lag in t["deps"]],
             "days": t["days"], "state": t["state"], **show(t), "slack": t["slack"],
             "critical": t["slack"] == 0} for t in tasks.values()]
    finish = max(r["finish"] for r in rows)
    result = {"finish": finish, "critical_path": [r["id"] for i in order for r in rows if r["id"] == i and r["critical"]],
              "tasks": rows, "milestones": [], "deadline": None, "warnings": []}

    if deadline:
        last = date.fromisoformat(finish)
        gap = cal.index(last + ONE_DAY) - cal.index(deadline + ONE_DAY)
        result["deadline"] = {"date": deadline.isoformat(), "met": last <= deadline,
                              "working_days_late": max(gap, 0), "working_days_spare": max(-gap, 0)}

    for m in milestones.values():
        mine = [r for r in rows if r["milestone"] == m["id"]]
        when = max((r["finish"] for r in mine), default=None)
        late = (date.fromisoformat(when) - m["baseline"]).days if when and m["baseline"] else None
        result["milestones"].append({"id": m["id"], "name": m["name"], "forecast": when,
                                     "baseline": m["baseline"].isoformat() if m["baseline"] else None,
                                     "calendar_days_late": late})
        if not mine:
            result["warnings"].append(f"{m['id']} ({m['name']}) has no tasks, so it has no date")

    warn = result["warnings"]
    open_tasks = [t for t in tasks.values() if t["state"] != "Done"]
    for t in open_tasks:
        if not t["owner"]:
            warn.append(f"{t['id']} ({t['name']}) has no owner")
        if t["days"] and t["days"] > 10:
            warn.append(f"{t['id']} ({t['name']}) is {t['days']} days long. Consider splitting it into tasks of 2 to 10 days")
    for n, a in enumerate(open_tasks):
        for b in open_tasks[n + 1:]:
            people = {p.strip() for p in (a["owner"] or "").split(",")} & {p.strip() for p in (b["owner"] or "").split(",")} - {""}
            lo, hi = max(a["es"], b["es"]), min(a["ef"], b["ef"])
            if people and lo < hi:
                count = hi - lo
                warn.append(f"{', '.join(sorted(people))} is on {a['id']} and {b['id']} at the same time for {count} working "
                            f"day{'s' if count > 1 else ''}, {cal.day(lo).isoformat()} to {cal.day(hi - 1).isoformat()}")
    if not days_off:
        warn.append("No days off were given, so holidays and vacations are not accounted for")
    return result


def to_markdown(r):
    out = [f"Finish: {r['finish']}"]
    d = r["deadline"]
    if d:
        if d["met"]:
            out.append(f"Deadline {d['date']}: met, with {d['working_days_spare']} working days to spare")
        else:
            out.append(f"Deadline {d['date']}: missed by {d['working_days_late']} working days")
    out.append(f"Critical path: {' → '.join(r['critical_path']) or 'none, all work is done'}")
    out += ["", "| ID | Task | Owner | Depends on | Estimate (days) | Start | Finish | Slack |", "|---|---|---|---|---|---|---|---|"]
    for t in r["tasks"]:
        slack = "Done" if t["state"] == "Done" else t["slack"]
        out.append(f"| {t['id']} | {t['name']} | {t['owner'] or 'Unassigned'} | {', '.join(t['depends_on']) or 'None'} "
                   f"| {t['days'] or ''} | {t['start']} | {t['finish']} | {slack} |")
    if r["milestones"]:
        out += ["", "| ID | Milestone | Baseline | Forecast | Difference (calendar days) |", "|---|---|---|---|---|"]
        for m in r["milestones"]:
            late = m["calendar_days_late"]
            out.append(f"| {m['id']} | {m['name']} | {m['baseline'] or ''} | {m['forecast'] or ''} | {'' if late is None else f'{late:+d}' if late else 0} |")
    if r["warnings"]:
        out += ["", "Check:"] + [f"- {w}" for w in r["warnings"]]
    return "\n".join(out)


def main(argv):
    if len(argv) not in (2, 3) or (len(argv) == 3 and argv[2] != "--json"):
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            result = calculate(json.load(f))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Couldn't read the plan: {e}")
        return 1
    except PlanError as e:
        print("No dates were calculated. Fix these first:")
        print("\n".join(f"- {p}" for p in e.args[0]))
        return 1
    print(json.dumps(result, indent=2) if len(argv) == 3 else to_markdown(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
