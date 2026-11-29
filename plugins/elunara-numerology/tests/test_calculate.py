"""Arithmetic tests against website and sample-PDF examples. Run: python3 plugins/elunara-numerology/tests/test_calculate.py"""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "calc", HERE.parent / "source/skills/2027-personal-year-companion/scripts/calculate.py")
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)

failures = 0


def eq(got, want, what):
    global failures
    if got != want:
        failures += 1
        print(f"FAIL {what}: got {got!r}, want {want!r}")


# Website calculator, 2026-11-29
eq(calc.personal_year(7, 18)["label"], "9", "July 18")
eq(calc.personal_year(2, 7)["label"], "11/2", "February 7")
eq(calc.personal_year(11, 20)["label"], "33/6", "November 20")
eq(calc.personal_year(11, 22)["label"], "8", "November 22")
eq(calc.personal_year(11, 9)["label"], "22/4", "November 9")
eq(calc.personal_year(2, 29)["label"], "33/6", "February 29")
eq(calc.personal_year(7, 18)["working"], "7 + 18 + 2 = 27 → 9", "working text")
eq([m["number"] for m in calc.personal_months(9)], [1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3], "months PY9")
eq(calc.personal_months(2)[8]["number"], 2, "PY2 September")
eq(calc.personal_months(2)[7]["number"], 1, "PY2 August")
eq(calc.personal_months(6)[3]["number"], 1, "PY6 April")
eq(calc.personal_months(6)[8]["number"], 6, "PY6 September")
# Sample PDF (Maya): 24 July 1990
eq(calc.personal_year(7, 24)["label"], "33/6", "Maya PY")
eq(calc.life_path(1990, 7, 24)["label"], "5", "Maya Life Path")
eq(calc.birth_day(24)["number"], 6, "Maya Birth Day")
eq(calc.birth_day(29)["label"], "11/2", "Birth Day 29")
eq(calc.universal_year(2027), [2027, 11, 2], "UY 2027")
eq(calc.personal_year(7, 18, 2026)["number"], 8, "2026 PY for July 18")
# Personal Day: July 18, on 2027-01-15 → PY9, PM1, 1+15=16→7
eq(calc.personal_day(7, 18, 2027, 1, 15)["number"], 7, "Personal Day")

# Full sweep: every valid month/day, digital-root identity
for m in range(1, 13):
    for d in range(1, calc.DAYS[m - 1] + 1):
        n = calc.personal_year(m, d)["number"]
        eq(n, 1 + (m + d + 2 - 1) % 9, f"sweep {m}/{d}")

# Invalid inputs must raise
for bad in [(2, 30), (4, 31), (0, 1), (13, 1), (1, 0), (1, 1.5)]:
    try:
        calc.personal_year(*bad)
        failures += 1
        print(f"FAIL accepted invalid {bad}")
    except ValueError:
        pass
try:
    calc.life_path(2027, 2, 29)
    failures += 1
    print("FAIL accepted Feb 29 in non-leap year for Life Path")
except ValueError:
    pass

print("All tests passed." if not failures else f"{failures} failure(s)")
raise SystemExit(1 if failures else 0)
