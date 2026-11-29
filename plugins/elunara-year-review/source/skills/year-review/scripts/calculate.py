"""Deterministic numerology arithmetic for the optional numerology layer of Elunara Year Review.
Standard library only; no network.

Copied from Elunara Numerology (plugins/elunara-numerology, 0.3.0) so both plugins use one method.
Method matches elunarasanctuary.com's free calculator and the Traced Year sample (checked 2026-11-29).
Added here: handover(month, day, review_year) for the year-to-year handover.

    personal_year(month, day, year=2027)
    personal_months(personal_year_digit)
    life_path(year, month, day)
    birth_day(day)
    personal_day(month, day, on_year, on_month, on_day)
    summary(month, day, year=2027, birth_year=None)   # everything at once
    handover(month, day, review_year)                  # review year -> next year
"""
import calendar

MASTERS = (11, 22, 33)
DAYS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def chain(n):
    """Digit-sum chain down to one digit, e.g. 33 -> [33, 6]."""
    values = [n]
    while n > 9:
        n = sum(int(c) for c in str(n))
        values.append(n)
    return values


def label(values, masters=MASTERS):
    master = next((v for v in values if v in masters), None)
    return f"{master}/{values[-1]}" if master else str(values[-1])


def _check(month, day, year=None):
    for x in (month, day) + ((year,) if year is not None else ()):
        if type(x) is not int:
            raise ValueError("Use whole numbers for month, day and year.")
    if not 1 <= month <= 12:
        raise ValueError("Month must be 1-12.")
    if year is not None:
        if not 1 <= year <= 9999:
            raise ValueError("Year must be 1-9999.")
        limit = calendar.monthrange(year, month)[1]
    else:
        limit = DAYS[month - 1]
    if not 1 <= day <= limit:
        raise ValueError("That date doesn't exist.")


def universal_year(year):
    return chain(year)


def personal_year(month, day, year=2027):
    _check(month, day)
    uy = universal_year(year)
    total = month + day + uy[-1]
    c = chain(total)
    return {"year": year, "universal_year": label(uy), "universal_chain": uy,
            "working": f"{month} + {day} + {uy[-1]} = {total}" + "".join(f" → {v}" for v in c[1:]),
            "chain": c, "number": c[-1], "label": label(c)}


def personal_months(py_digit):
    out = []
    for m in range(1, 13):
        c = chain(py_digit + m)
        out.append({"month": calendar.month_name[m], "working": f"{py_digit} + {m} = {py_digit + m}"
                    + "".join(f" → {v}" for v in c[1:]), "number": c[-1]})
    return out


def life_path(year, month, day):
    _check(month, day, year)
    digits = [int(c) for c in f"{year}{month:02d}{day:02d}"]
    total = sum(digits)
    c = chain(total)
    return {"working": " + ".join(map(str, digits)) + f" = {total}" + "".join(f" → {v}" for v in c[1:]),
            "chain": c, "number": c[-1], "label": label(c)}


def birth_day(day):
    if type(day) is not int or not 1 <= day <= 31:
        raise ValueError("Day must be 1-31.")
    c = chain(day)
    return {"chain": c, "number": c[-1], "label": label(c, (11, 22))}


def personal_day(month, day, on_year, on_month, on_day):
    """House convention: Personal Month digit + calendar day."""
    _check(on_month, on_day, on_year)
    py = personal_year(month, day, on_year)
    pm = chain(py["number"] + on_month)[-1]
    c = chain(pm + on_day)
    return {"personal_year": py["label"], "personal_month": pm,
            "working": f"{pm} + {on_day} = {pm + on_day}" + "".join(f" → {v}" for v in c[1:]), "number": c[-1]}


def summary(month, day, year=2027, birth_year=None):
    py = personal_year(month, day, year)
    prev = personal_year(month, day, year - 1)
    out = {"personal_year": py, "previous_year": prev, "months": personal_months(py["number"]),
           "birth_day": birth_day(day)}
    if birth_year is not None:
        out["life_path"] = life_path(birth_year, month, day)
    return out


def handover(month, day, review_year):
    """Personal Year of the year being reviewed and of the year being planned."""
    closing = personal_year(month, day, review_year)
    opening = personal_year(month, day, review_year + 1)
    return {"closing": closing, "opening": opening,
            "line": f"{review_year} Personal Year {closing['label']} → {review_year + 1} Personal Year {opening['label']}"}


if __name__ == "__main__":
    import json
    import sys
    args = [int(a) for a in sys.argv[1:]] or [7, 18, 2026]
    if len(args) != 3:
        sys.exit("Usage: calculate.py MONTH DAY REVIEW_YEAR")
    print(json.dumps(handover(*args), indent=1, ensure_ascii=False))
