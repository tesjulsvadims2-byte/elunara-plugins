# Numerology method (shared by all plugins)

Matches the website calculator and the Traced Year sample PDF (verified 2026-11-29). All plugins must use this method so chat answers match the product.

`root(n)`: sum decimal digits repeatedly until 1–9. Record the chain. A **master label** (11, 22, 33) is shown when the chain passes through it; further maths always uses the final digit.

| Number | Formula | Example |
|---|---|---|
| Universal Year | root(year) | 2027 → 11 → 2 (written 11/2) |
| Personal Year | root(month + day + root(year)), raw month and day (November = 11) | 7/18: 7+18+2 = 27 → 9 · 2/7: 2+7+2 = 11 → 2 (11/2) · 11/20: 11+20+2 = 33 → 6 (33/6) · 11/22: 35 → 8 |
| Personal Month | root(Personal Year digit + calendar month 1–12) | PY 9, January: 9+1 = 10 → 1 · PY 2, September: 2+9 = 11 → 2 |
| Life Path | root(sum of all digits of the full birth date) | 24 July 1990: 1+9+9+0+0+7+2+4 = 32 → 5 |
| Birth Day | root(day); 11 and 22 keep a master label | 24 → 6 |
| Personal Day (house convention) | root(Personal Month digit + calendar day) | PM 1, day 15: 1+15 = 16 → 7 |

Notes:
- Personal Months show only the 1–9 digit as the website does (the sample PDF may annotate 11/2; optional).
- Feb 29 is valid for Personal Year without a birth year. For Life Path, Feb 29 requires a leap birth year.
- Personal Year runs January 1 – December 31 (some schools use the birthday; say so if asked).
- Personal Day is not on the website; it's a plugin-only extra. Label it as one common convention.
- Reference implementation: `plugins/elunara-numerology/source/skills/2027-personal-year-companion/scripts/calculate.py`; tests in `plugins/elunara-numerology/tests/`.
