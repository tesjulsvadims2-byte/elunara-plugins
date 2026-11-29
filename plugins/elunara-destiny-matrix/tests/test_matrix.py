"""Matrix of Destiny arithmetic tests. Run: python3 -I plugins/elunara-destiny-matrix/tests/test_matrix.py

Examples come from the site repo's own tests and from a run of services/matrixCalculator.ts
(node --experimental-strip-types, 2026-11-29: 47,847 dates 1900-2030, 0 mismatches with matrix.py).
"""
import calendar
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "matrix", HERE.parent / "source/skills/destiny-matrix-reader/scripts/matrix.py")
mx = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mx)

failures = 0


def eq(got, want, what):
    global failures
    if got != want:
        failures += 1
        print(f"FAIL {what}: got {got!r}, want {want!r}")


# --- Site repo tests -------------------------------------------------------
# scripts/test-free-report-v5.ts: 1990-01-07, money -> 15 The Devil, "7 + 8"
c = mx.chart(1990, 1, 7)
eq(c["money_line"]["number"], 15, "1990-01-07 Money Line")
eq(c["money_line"]["arcana"], "The Devil", "1990-01-07 Money Line arcana")
eq(c["money_line"]["working"], "7 + 8 = 15", "1990-01-07 Money Line working")
# scripts/test-v5-report-shell.ts: 1990-07-25 -> day 25 -> 7, Destiny 32 -> 5
c = mx.chart(1990, 7, 25)
eq(c["personal_qualities"]["chain"], [25, 7], "1990-07-25 Personal Qualities chain")
eq(c["destiny"]["chain"], [32, 5], "1990-07-25 Destiny chain")
eq(c["money_line"]["working"], "7 + 5 = 12", "1990-07-25 Money Line working")

# --- Golden values from services/matrixCalculator.ts ------------------------
# (PQ, Comfort Zone, Money, Relationship, Karmic, Life Path, Destiny, Soul)
KEYS = ["personal_qualities", "comfort_zone", "money_line", "relationship_line",
        "karmic", "life_path", "destiny", "soul"]
GOLDEN = [
    ("1990-01-07", (7, 1, 15, 9, 19, 9, 8, 17)),
    ("1990-07-25", (7, 7, 12, 12, 19, 6, 5, 11)),
    ("2000-02-29", (11, 2, 15, 6, 2, 6, 4, 10)),
    ("1999-12-31", (4, 12, 11, 19, 10, 8, 7, 15)),
    ("1985-11-22", (22, 11, 10, 17, 5, 11, 6, 17)),
    ("2004-04-04", (4, 4, 12, 12, 6, 14, 8, 22)),
    ("1906-09-24", (6, 9, 12, 15, 16, 13, 6, 19)),
    ("1912-07-15", (15, 7, 10, 11, 13, 8, 22, 3)),
    ("1927-01-26", (8, 1, 17, 10, 19, 10, 9, 19)),
    ("1938-07-11", (11, 7, 11, 7, 21, 12, 18, 3)),
    ("1965-08-13", (13, 8, 7, 11, 21, 6, 21, 9)),
    ("1970-11-05", (5, 11, 21, 9, 17, 6, 16, 22)),
    ("1975-01-13", (13, 1, 9, 15, 22, 9, 14, 5)),
    ("1977-10-23", (5, 10, 11, 16, 6, 12, 6, 18)),
    ("1991-01-19", (19, 1, 12, 21, 20, 4, 20, 6)),
    ("2001-06-17", (17, 6, 22, 11, 3, 8, 5, 13)),
    ("2016-10-18", (18, 10, 10, 20, 9, 10, 10, 20)),
]
for date, want in GOLDEN:
    y, m, d = (int(p) for p in date.split("-"))
    c = mx.chart(y, m, d)
    eq(tuple(c[k]["number"] for k in KEYS), want, f"golden {date}")

# --- Reduction rule ----------------------------------------------------------
eq(mx.reduce_chain(22), [22], "22 stays 22")
eq(mx.reduce_chain(23), [23, 5], "23 -> 5")
eq(mx.reduce_chain(29), [29, 11], "29 -> 11")
eq(mx.reduce_chain(99), [99, 18], "99 -> 18")
eq(mx.reduce_chain(1999), [1999, 28, 10], "1999 -> 28 -> 10")
eq(mx.ARCANA[8], "Justice", "8 = Justice (Marseille)")
eq(mx.ARCANA[11], "Strength", "11 = Strength (Marseille)")
eq(mx.ARCANA[22], "The Fool", "22 = The Fool")
eq(len(mx.ARCANA), 22, "22 arcana")

# --- Partial chart (no year) ------------------------------------------------
p = mx.partial_chart(2, 29)
eq(sorted(k for k in p if not k.startswith("_")),
   ["comfort_zone", "destiny", "money_line", "personal_qualities", "relationship_line"], "partial keys")
eq(p["money_line"]["number"], 15, "Feb 29 no-year Money Line")
eq("needs birth year" in mx.format_chart(p), True, "partial table marks missing year")
eq(mx.format_chart(mx.chart(1990, 1, 7)).count("\n"), 9, "full table has 8 rows + header")

# --- Full sweep: every valid date 1900-2100 --------------------------------
for y in range(1900, 2101):
    for m in range(1, 13):
        for d in range(1, calendar.monthrange(y, m)[1] + 1):
            c = mx.chart(y, m, d)
            ys = sum(int(ch) for ch in str(y))
            for k in KEYS:
                if not 1 <= c[k]["number"] <= 22:
                    failures += 1
                    print(f"FAIL range {y}-{m}-{d} {k}")
            eq(c["soul"]["number"], mx.reduce(c["life_path"]["number"] + c["destiny"]["number"]), f"soul {y}-{m}-{d}")
            eq(c["karmic"]["number"], mx.reduce(ys), f"karmic {y}")
            if failures > 20:
                raise SystemExit("too many failures")

# --- Invalid inputs must raise ---------------------------------------------
for bad in [(1990, 2, 30), (1990, 4, 31), (2023, 2, 29), (1900, 2, 29), (1990, 0, 1),
            (1990, 13, 1), (1990, 1, 0), (1990, 1, 32), (0, 1, 1), (1990, 1, 1.5), ("1990", 1, 1)]:
    try:
        mx.chart(*bad)
        failures += 1
        print(f"FAIL accepted invalid {bad}")
    except ValueError:
        pass
for bad in [(2, 30), (4, 31), (13, 1), (6, 0)]:
    try:
        mx.partial_chart(*bad)
        failures += 1
        print(f"FAIL accepted invalid partial {bad}")
    except ValueError:
        pass
mx.chart(2000, 2, 29)  # leap year: must not raise

print("All tests passed." if not failures else f"{failures} failure(s)")
raise SystemExit(1 if failures else 0)
