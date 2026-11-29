"""Arithmetic tests for the optional numerology layer. Run: python3 -I plugins/elunara-year-review/tests/test_calculate.py

Adapted from plugins/elunara-numerology/tests/test_calculate.py. Examples come from the Elunara website
calculator, the Traced Year sample, and the site repo's own test (scripts/test-planner-numerology.ts).
"""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "calc", HERE.parent / "source/skills/year-review/scripts/calculate.py")
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)

failures = 0


def eq(got, want, what):
    global failures
    if got != want:
        failures += 1
        print(f"FAIL {what}: got {got!r}, want {want!r}")


# Website calculator, 2026-11-29 (2027)
eq(calc.personal_year(7, 18)["label"], "9", "July 18")
eq(calc.personal_year(2, 7)["label"], "11/2", "February 7")
eq(calc.personal_year(11, 20)["label"], "33/6", "November 20")
eq(calc.personal_year(11, 22)["label"], "8", "November 22")
eq(calc.personal_year(11, 9)["label"], "22/4", "November 9")
eq(calc.personal_year(2, 29)["label"], "33/6", "February 29")
eq(calc.personal_year(7, 18)["working"], "7 + 18 + 2 = 27 → 9", "working text")

# Site repo scripts/test-planner-numerology.ts
eq(calc.universal_year(2027), [2027, 11, 2], "UY 2027 = 11/2")
eq(calc.personal_year(7, 24)["working"], "7 + 24 + 2 = 33 → 6", "site: July 24 expression")
eq(calc.personal_year(1, 1)["working"], "1 + 1 + 2 = 4", "site: January 1 expression")
eq([m["number"] for m in calc.personal_months(6)], [7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 8, 9], "site: PY6 months")

# Sample PDF (Maya): 24 July 1990
eq(calc.life_path(1990, 7, 24)["label"], "5", "Maya Life Path")

# 2026 -> 2027 handover (the review layer)
eq(calc.universal_year(2026), [2026, 10, 1], "UY 2026 = 1")
h = calc.handover(7, 18, 2026)
eq(h["closing"]["number"], 8, "July 18: 2026 PY 8")
eq(h["closing"]["working"], "7 + 18 + 1 = 26 → 8", "July 18: 2026 working")
eq(h["opening"]["number"], 9, "July 18: 2027 PY 9")
eq(h["line"], "2026 Personal Year 8 → 2027 Personal Year 9", "handover line")
eq(calc.handover(11, 20, 2026)["closing"]["label"], "5", "Nov 20: 2026 PY 5")
eq(calc.handover(11, 20, 2026)["opening"]["label"], "33/6", "Nov 20: 2027 PY 33/6")
eq(calc.handover(2, 7, 2026)["opening"]["label"], "11/2", "Feb 7: 2027 PY 11/2")
# Any year, not hard-coded: 2027 -> 2028 (UY 2028 = 12 -> 3)
eq(calc.universal_year(2028), [2028, 12, 3], "UY 2028")
eq(calc.handover(7, 18, 2027)["opening"]["working"], "7 + 18 + 3 = 28 → 10 → 1", "July 18: 2028 PY 1")

# Handover always steps +1 in the 1-9 cycle (9 -> 1), for every valid date and several years
for y in (2025, 2026, 2027, 2028, 2035):
    for m in range(1, 13):
        for d in range(1, calc.DAYS[m - 1] + 1):
            hv = calc.handover(m, d, y)
            a, b = hv["closing"]["number"], hv["opening"]["number"]
            eq(b, a % 9 + 1, f"handover step {y} {m}/{d}")

# Full sweep 2027: digital-root identity
for m in range(1, 13):
    for d in range(1, calc.DAYS[m - 1] + 1):
        n = calc.personal_year(m, d)["number"]
        eq(n, 1 + (m + d + 2 - 1) % 9, f"sweep {m}/{d}")

# Invalid inputs must raise
for bad in [(2, 30), (4, 31), (0, 1), (13, 1), (1, 0), (1, 1.5)]:
    try:
        calc.handover(*bad, 2026)
        failures += 1
        print(f"FAIL accepted invalid {bad}")
    except ValueError:
        pass

print("All tests passed." if not failures else f"{failures} failure(s)")
raise SystemExit(1 if failures else 0)
