#!/usr/bin/env python3
"""Work out task estimates from people's judgment and past work.

Usage:  python3 estimate.py work.json            (Markdown)
        python3 estimate.py work.json --json     (full results as JSON)

work.json:
{
  "past_work": [
    {"id": "H-001", "work": "Password reset emails", "type": "Email feature",
     "size": "M", "quantity": 2, "estimated": 12, "actual": 15}
  ],
  "tasks": [
    {"id": "T-002", "name": "Build the emails", "availability": 0.5, "use": "three_point",
     "methods": [
       {"method": "expert", "opinions": [{"by": "Sam", "days": 10}, {"by": "Nina", "days": [8, 12, 20]}]},
       {"method": "analogous", "like": ["H-001"], "factor": 1.2, "reason": "One more template"},
       {"method": "parametric", "type": "Email feature", "quantity": 3},
       {"method": "bottom_up", "parts": [{"name": "Template", "days": 3}, {"name": "Sending", "days": [2, 4, 9]}]},
       {"method": "tshirt", "size": "M"},
       {"method": "three_point", "days": [5, 8, 15], "formula": "pert"}
     ]}
  ]
}

All days are effort: working days for one person on it full time.
"estimated" and "quantity" are optional in past_work. "actual" is required.
"availability" is the share of a person's time, from above 0 to 1. Default 1.
"use" picks a method when several are given and they disagree.

Three-point formulas, with best (B), likely (L) and worst (W):
  pert        (B + 4L + W) / 6        the default
  triangular  (B + L + W) / 3
  spread      (W - B) / 6             the standard deviation PERT assumes
"""
import json
import math
import sys
from statistics import mean, median

METHODS = {"expert": "Expert judgment", "analogous": "Analogous", "parametric": "Parametric",
           "bottom_up": "Bottom-up", "tshirt": "T-shirt size", "three_point": "Three-point"}
DISAGREE = 1.25   # methods or people whose highest is over 1.25 times the lowest
FEW = 3           # fewer past items than this is thin evidence


class WorkError(Exception):
    """args[0] is a list of problems."""


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 and math.isfinite(v)


def key(text):
    return str(text or "").strip().lower()


def points(value, where, formula="pert"):
    """Return expected, low, high and spread for a number or [best, likely, worst]."""
    if is_number(value):
        return {"days": value, "low": value, "high": value, "sd": 0.0}
    if not (isinstance(value, list) and len(value) == 3 and all(is_number(v) for v in value)):
        raise WorkError([f"{where}: give days above 0, or [best, likely, worst]"])
    b, l, w = value
    if not b <= l <= w:
        raise WorkError([f"{where}: must run from best to worst, such as [5, 8, 15]"])
    if formula not in ("pert", "triangular"):
        raise WorkError([f"{where}: formula must be pert or triangular"])
    days = (b + 4 * l + w) / 6 if formula == "pert" else (b + l + w) / 3
    return {"days": days, "low": b, "high": w, "sd": (w - b) / 6}


def thin(count):
    return [f"based on only {count} past item{'s' if count > 1 else ''}"] if count < FEW else []


def expert(m, past, where):
    opinions = m.get("opinions") or []
    if not opinions or any(not o.get("by") for o in opinions):
        raise WorkError([f"{where}: expert judgment needs at least one estimate, with who gave it"])
    each = [points(o.get("days"), f"{where}, {o['by']}") for o in opinions]
    values = [e["days"] for e in each]
    notes = []
    if len(opinions) == 1:
        notes.append("one person's view")
    elif max(values) > DISAGREE * min(values):
        notes.append(f"people disagree, from {fmt(min(values))} to {fmt(max(values))} days. Ask what each one is assuming")
    return {"days": mean(values), "low": min(e["low"] for e in each), "high": max(e["high"] for e in each), "sd": None,
            "basis": "; ".join(f"{o['by']}: {describe(o['days'])}" for o in opinions), "notes": notes}


def analogous(m, past, where):
    index = {key(p["id"]): p for p in past}
    missing = [i for i in m.get("like", []) if key(i) not in index]
    if missing or not m.get("like"):
        raise WorkError([f"{where}: no past work found for {', '.join(missing) or 'this comparison'}"])
    factor = m.get("factor", 1)
    if not is_number(factor):
        raise WorkError([f"{where}: factor must be above 0"])
    if factor != 1 and not m.get("reason"):
        raise WorkError([f"{where}: say why the factor is {factor}"])
    actual = [index[key(i)]["actual"] * factor for i in m["like"]]
    basis = "Similar to " + ", ".join(f"{index[key(i)]['id']} ({fmt(index[key(i)]['actual'])})" for i in m["like"])
    if factor != 1:
        basis += f", times {fmt(factor)}: {m['reason']}"
    return {"days": mean(actual), "low": min(actual), "high": max(actual), "sd": None, "basis": basis, "notes": thin(len(actual))}


def parametric(m, past, where):
    if not is_number(m.get("quantity")):
        raise WorkError([f"{where}: parametric needs a quantity above 0"])
    items = [p for p in past if key(p.get("type")) == key(m.get("type")) and p.get("quantity")]
    if not m.get("type") or not items:
        raise WorkError([f"{where}: no past work of type '{m.get('type')}' has a quantity"])
    rates = [p["actual"] / p["quantity"] for p in items]
    rate, q = sum(p["actual"] for p in items) / sum(p["quantity"] for p in items), m["quantity"]
    return {"days": rate * q, "low": min(rates) * q, "high": max(rates) * q, "sd": None,
            "basis": f"{fmt(rate)} days each x {fmt(q)}, from {', '.join(p['id'] for p in items)}", "notes": thin(len(items))}


def bottom_up(m, past, where):
    parts = m.get("parts") or []
    if not parts:
        raise WorkError([f"{where}: bottom-up needs a list of parts"])
    each = [points(p.get("days"), f"{where}, {p.get('name', 'part')}") for p in parts]
    ranged = any(e["sd"] for e in each)
    return {"days": sum(e["days"] for e in each), "low": sum(e["low"] for e in each), "high": sum(e["high"] for e in each),
            "sd": math.sqrt(sum(e["sd"] ** 2 for e in each)) if ranged else None,
            "basis": " + ".join(f"{p.get('name', 'part')} {describe(p['days'])}" for p in parts), "notes": []}


def tshirt(m, past, where):
    items = [p for p in past if key(p.get("size")) == key(m.get("size"))]
    if not m.get("size") or not items:
        raise WorkError([f"{where}: no past work has size '{m.get('size')}', so it can't be turned into days"])
    actual = [p["actual"] for p in items]
    return {"days": median(actual), "low": min(actual), "high": max(actual), "sd": None,
            "basis": f"Size {str(m['size']).strip()}: middle of {', '.join(p['id'] for p in items)}", "notes": thin(len(items))}


def three_point(m, past, where):
    if not isinstance(m.get("days"), list):
        raise WorkError([f"{where}: three-point needs [best, likely, worst]"])
    formula = m.get("formula", "pert")
    r = points(m["days"], where, formula)
    return {**r, "basis": f"{describe(m['days'])}, {'PERT' if formula == 'pert' else 'triangular'}", "notes": []}


RUN = {"expert": expert, "analogous": analogous, "parametric": parametric,
       "bottom_up": bottom_up, "tshirt": tshirt, "three_point": three_point}


def fmt(v):
    return f"{round(v + 1e-9, 1):g}"


def describe(v):
    return "/".join(fmt(x) for x in v) if isinstance(v, list) else fmt(v)


def calculate(data):
    problems, past = [], data.get("past_work", [])
    seen = set()
    for p in past:
        label = p.get("id") or p.get("work") or "A past item"
        if not p.get("id") or key(p["id"]) in seen:
            problems.append(f"{label}: past work needs its own ID")
        seen.add(key(p.get("id")))
        if not is_number(p.get("actual")):
            problems.append(f"{label}: needs the actual days it took")
        for k in ("estimated", "quantity"):
            if p.get(k) is not None and not is_number(p[k]):
                problems.append(f"{label}: {k} must be above 0, or left out")
    if problems:
        raise WorkError(problems)
    if not data.get("tasks"):
        raise WorkError(["There are no tasks to estimate"])

    results = []
    for t in data["tasks"]:
        label = f"{t.get('id', '?')} ({t.get('name', '')})"
        share = t.get("availability", 1)
        if not is_number(share) or share > 1:
            problems.append(f"{label}: availability must be above 0 and at most 1")
            continue
        found = []
        for m in t.get("methods", []):
            if m.get("method") not in RUN:
                problems.append(f"{label}: unknown method '{m.get('method')}'. Use {', '.join(RUN)}")
                continue
            try:
                found.append({"method": m["method"], **RUN[m["method"]](m, past, label)})
            except WorkError as e:
                problems += e.args[0]
        if not t.get("methods"):
            problems.append(f"{label}: no estimate given yet")
        if not found:
            continue
        names = [f["method"] for f in found]
        if len(set(names)) < len(names):
            problems.append(f"{label}: the same method is given twice")
            continue
        values = [f["days"] for f in found]
        differ = max(values) > DISAGREE * min(values)
        chosen = None
        if t.get("use"):
            chosen = next((f for f in found if f["method"] == t["use"]), None)
            if not chosen:
                problems.append(f"{label}: use '{t['use']}' isn't one of its methods")
                continue
        elif len(found) == 1 or not differ:
            chosen = found[0]
        effort = chosen["days"] if chosen else None
        results.append({"id": t.get("id"), "name": t.get("name", ""), "methods": found, "differ": differ,
                        "used": chosen["method"] if chosen else None, "effort": effort, "availability": share,
                        "duration": math.ceil(round(effort / share, 9)) if chosen else None})
    if problems:
        raise WorkError(problems)

    both = [p for p in past if p.get("estimated")]
    history = None
    if both:
        history = {"items": len(both), "ratio": sum(p["actual"] for p in both) / sum(p["estimated"] for p in both)}
    return {"tasks": results, "history": history}


def to_markdown(r):
    out = ["| ID | Task | Technique | Effort (days) | Range | Spread | Based on |", "|---|---|---|---|---|---|---|"]
    for t in r["tasks"]:
        for f in t["methods"]:
            mark = " (used)" if f["method"] == t["used"] and len(t["methods"]) > 1 else ""
            out.append(f"| {t['id']} | {t['name']} | {METHODS[f['method']]}{mark} | {fmt(f['days'])} | "
                       f"{'' if f['low'] == f['high'] else fmt(f['low']) + ' to ' + fmt(f['high'])} | "
                       f"{'' if not f['sd'] else '±' + fmt(f['sd'])} | {f['basis']} |")
    out += ["", "| ID | Task | Effort (days) | Time available | For the schedule (working days) |", "|---|---|---|---|---|"]
    for t in r["tasks"]:
        out.append(f"| {t['id']} | {t['name']} | {fmt(t['effort']) if t['used'] else 'Not decided'} | {round(t['availability'] * 100)}% | "
                   f"{t['duration'] if t['used'] else 'Not decided'} |")
    checks = []
    for t in r["tasks"]:
        for f in t["methods"]:
            checks += [f"{t['id']} {METHODS[f['method']]}: {n}" for n in f["notes"]]
        if t["differ"]:
            v = [f["days"] for f in t["methods"]]
            checks.append(f"{t['id']}: the techniques range from {fmt(min(v))} to {fmt(max(v))} days. "
                          + ("Record why this one was used" if t["used"] else "Find out why, then choose one"))
    h = r["history"]
    if h:
        checks.append(f"Past work took {h['ratio']:.2f} times its estimate, across {h['items']} item{'s' if h['items'] > 1 else ''}. "
                      "This has not been applied to the numbers above")
    if checks:
        out += ["", "Check:"] + [f"- {c}" for c in checks]
    return "\n".join(out)


def main(argv):
    if len(argv) not in (2, 3) or (len(argv) == 3 and argv[2] != "--json"):
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            result = calculate(json.load(f))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Couldn't read the file: {e}")
        return 1
    except WorkError as e:
        print("No estimates were calculated. Fix these first:")
        print("\n".join(f"- {p}" for p in e.args[0]))
        return 1
    print(json.dumps(result, indent=2) if len(argv) == 3 else to_markdown(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
