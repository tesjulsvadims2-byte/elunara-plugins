"""Arithmetic and date tests. Run: python3 -I plugins/elunara-birthday-review/tests/test_calculate.py

Numerology examples are the same website and sample-PDF examples used by the Elunara Numerology plugin
(site calculator and Traced Year sample, checked 2026-11-29). Cusp rule matches the site repo
services/planner2027/coreChart.ts (month < birth month = closing, = crossover, > established).
"""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "calc", HERE.parent / "source/skills/birthday-review/scripts/calculate.py")
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)

failures = 0


def eq(got, want, what):
    global failures
    if got != want:
        failures += 1
        print(f"FAIL {what}: got {got!r}, want {want!r}")


def raises(fn, *args, what=""):
    global failures
    try:
        fn(*args)
        failures += 1
        print(f"FAIL accepted invalid input: {what or args}")
    except ValueError:
        pass


# --- Numerology (copied method; website calculator, 2026-11-29) ---
eq(calc.personal_year(7, 18)["label"], "9", "July 18")
eq(calc.personal_year(2, 7)["label"], "11/2", "February 7")
eq(calc.personal_year(11, 20)["label"], "33/6", "November 20")
eq(calc.personal_year(11, 22)["label"], "8", "November 22")
eq(calc.personal_year(11, 9)["label"], "22/4", "November 9")
eq(calc.personal_year(2, 29)["label"], "33/6", "February 29")
eq(calc.personal_year(7, 18)["working"], "7 + 18 + 2 = 27 → 9", "working text")
eq(calc.personal_year(7, 18, 2026)["number"], 8, "2026 PY for July 18")
eq(calc.personal_year(7, 18, 2026)["working"], "7 + 18 + 1 = 26 → 8", "2026 working text")
eq([m["number"] for m in calc.personal_months(9)], [1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3], "months PY9")
eq(calc.personal_year(7, 24)["label"], "33/6", "Maya PY (sample PDF)")
eq(calc.life_path(1990, 7, 24)["label"], "5", "Maya Life Path")
eq(calc.universal_year(2027), [2027, 11, 2], "UY 2027")
eq(calc.universal_year(2026), [2026, 10, 1], "UY 2026")
for m in range(1, 13):
    for d in range(1, calc.DAYS[m - 1] + 1):
        eq(calc.personal_year(m, d)["number"], 1 + (m + d + 2 - 1) % 9, f"sweep {m}/{d}")
for bad in [(2, 30), (4, 31), (0, 1), (13, 1), (1, 0), (1, 1.5)]:
    raises(calc.personal_year, *bad)

# --- Birthday check-ins ---
dates = [c["date"] for c in calc.birthday_checkins(7, 18, 2026)]
eq(dates, ["2026-07-18", "2026-10-18", "2027-01-18", "2027-04-18", "2027-07-18"], "18 July check-ins")
eq(calc.birthday_checkins(7, 18, 2026)[1]["display"], "18 October 2026", "display format")
eq(any(c["adjusted"] for c in calc.birthday_checkins(7, 18, 2026)), False, "18 July no adjustment")

# 29 February: 28 Feb in non-leap years, real day elsewhere, and say so
leap = calc.birthday_checkins(2, 29, 2027)
eq([c["date"] for c in leap], ["2027-02-28", "2027-05-29", "2027-08-29", "2027-11-29", "2028-02-29"], "29 Feb from 2027")
eq(leap[0]["adjusted"], True, "29 Feb 2027 adjusted")
eq("28 February" in leap[0]["note"], True, "29 Feb note")
eq(leap[4]["adjusted"], False, "29 Feb 2028 is real (leap year)")
eq(calc.birthday_in(2, 29, 2026)["date"], "2026-02-28", "birthday_in non-leap")
eq(calc.birthday_in(2, 29, 2028)["date"], "2028-02-29", "birthday_in leap")

# Month-end clamping
eq([c["date"] for c in calc.birthday_checkins(1, 31, 2027)],
   ["2027-01-31", "2027-04-30", "2027-07-31", "2027-10-31", "2028-01-31"], "31 Jan check-ins")
eq([c["date"] for c in calc.birthday_checkins(11, 30, 2026)],
   ["2026-11-30", "2027-02-28", "2027-05-30", "2027-08-30", "2027-11-30"], "30 Nov check-ins")
eq([c["date"] for c in calc.birthday_checkins(12, 31, 2026)][1], "2027-03-31", "31 Dec rolls into next year")
raises(calc.birthday_checkins, 2, 30, 2026, what="birthday 30 Feb")

# --- Which birthday opens the plan ---
eq(calc.plan_start(7, 18, 2026, 7, 18)["start_year"], 2026, "birthday today")
eq(calc.plan_start(7, 18, 2026, 8, 1)["start_year"], 2026, "two weeks after birthday")
eq(calc.plan_start(7, 18, 2026, 10, 16)["start_year"], 2026, "90 days after: still this year")
eq(calc.plan_start(7, 18, 2026, 10, 17)["start_year"], 2027, "91 days after: next birthday")
eq(calc.plan_start(12, 10, 2026, 11, 29)["start_year"], 2026, "birthday next month")
eq(calc.plan_start(1, 5, 2026, 11, 29)["start_year"], 2027, "birthday in January")
eq(calc.plan_start(2, 29, 2026, 11, 29)["last_birthday"], "2026-02-28", "29 Feb last birthday in non-leap year")

# --- Quarterly review window ---
q = calc.quarter_span(2026, 12, 1)
eq((q["start"], q["end"], q["next_review"]), ("2026-12-01", "2027-02-28", "2027-03-01"), "Dec-Feb quarter")
eq(calc.quarter_span(2027, 1, 1)["end"], "2027-03-31", "Q1 2027")
eq(calc.quarter_span(2027, 11, 30)["end"], "2028-02-28", "30 Nov quarter end clamps")
raises(calc.quarter_span, 2027, 2, 29, what="29 Feb 2027 start")

# --- Cusp and year-of-life numbers ---
eq([calc.cusp_position(m, 7) for m in (6, 7, 8)], ["closing_cycle", "crossover", "established_cycle"], "cusp July")
eq(calc.cusp_position(1, 1), "crossover", "cusp January birthday")
y = calc.year_of_life_numbers(7, 18, 2026)
eq([s["personal_year"] for s in y["calendar_method"]], ["8", "9"], "18 July year of life 2026-27")
eq((y["calendar_method"][1]["from"], y["calendar_method"][1]["to"]), ("Jan 2027", "Jun 2027"), "second span months")
eq(y["birthday_school_number"], "8", "birthday school number")
eq(len(calc.year_of_life_numbers(1, 5, 2027)["calendar_method"]), 1, "January birthday: one calendar year")
eq(calc.year_of_life_numbers(11, 20, 2026)["next_calendar_year"]["label"], "33/6", "20 Nov next year 33/6")

print("All tests passed." if not failures else f"{failures} failure(s)")
raise SystemExit(1 if failures else 0)
