"""Deterministic date and numerology arithmetic for Elunara Birthday Review. Standard library only; no network.

Numerology functions are copied unchanged from the Elunara Numerology plugin (elunara-2027-companion 0.3.0).
Method matches elunarasanctuary.com's free calculator and the Traced Year sample (checked 2026-11-29).
Birthday and quarter date helpers were added for this plugin.

    personal_year(month, day, year=2027)
    personal_months(personal_year_digit)
    life_path(year, month, day)
    birth_day(day)
    personal_day(month, day, on_year, on_month, on_day)
    summary(month, day, year=2027, birth_year=None)   # everything at once

    birthday_in(month, day, year)                     # 29 Feb -> 28 Feb in non-leap years
    plan_start(month, day, today_y, today_m, today_d) # which birthday opens the year being planned
    birthday_checkins(month, day, start_year)         # 3-, 6-, 9-month check-ins + next birthday
    quarter_span(year, month, day)                    # any 3-month review window
    cusp_position(month, birth_month)                 # closing_cycle / crossover / established_cycle
    year_of_life_numbers(month, day, start_year)      # calendar Personal Years across one year of life
"""
import calendar
import datetime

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


# ---------------------------------------------------------------------------
# Birthday and quarter dates (added for Elunara Birthday Review)
# ---------------------------------------------------------------------------

def _clamp(year, month, day):
    """Return (date, adjusted). Days past the end of the month move to its last day."""
    last = calendar.monthrange(year, month)[1]
    return datetime.date(year, month, min(day, last)), day > last


def add_months(year, month, day, n):
    """Same day-of-month n months later; clamps to month end (31 Jan + 3 -> 30 Apr)."""
    idx = (month - 1) + n
    return _clamp(year + idx // 12, idx % 12 + 1, day)


def birthday_in(month, day, year):
    """The date the birthday is marked in a given year. 29 Feb -> 28 Feb in non-leap years."""
    _check(month, day)
    d, adjusted = _clamp(year, month, day)
    note = "29 February doesn't exist this year, so 28 February is used." if adjusted else ""
    return {"date": d.isoformat(), "adjusted": adjusted, "note": note}


def plan_start(month, day, today_y, today_m, today_d, grace_days=90):
    """Year of the birthday that opens the year of life being planned.

    If the last birthday was at most `grace_days` ago, the plan starts there (the first
    3-month check-in is still ahead). Otherwise it starts at the next birthday.
    """
    _check(month, day)
    today = datetime.date(today_y, today_m, today_d)
    this_year = datetime.date.fromisoformat(birthday_in(month, day, today_y)["date"])
    last_year = today_y if this_year <= today else today_y - 1
    last = datetime.date.fromisoformat(birthday_in(month, day, last_year)["date"])
    since = (today - last).days
    start = last_year if since <= grace_days else last_year + 1
    return {"start_year": start, "last_birthday": last.isoformat(), "days_since_last": since,
            "starts_at": birthday_in(month, day, start)["date"]}


def birthday_checkins(month, day, start_year):
    """Birthday-to-birthday plan: start, 3-, 6-, 9-month check-ins, next birthday.

    Offsets are counted from the real birth day, so 31 Jan gives 30 Apr (clamped),
    31 Jul, 31 Oct, 31 Jan, and 29 Feb gives 29 May, 29 Aug, 29 Nov, then 28 Feb in a
    non-leap year.
    """
    _check(month, day)
    labels = ["Birthday: plan starts", "3-month check-in", "6-month check-in (half-birthday)",
              "9-month check-in", "Next birthday: full review"]
    out = []
    for i, lab in enumerate(labels):
        d, adjusted = add_months(start_year, month, day, 3 * i)
        note = ""
        if adjusted:
            note = (f"{calendar.month_name[d.month]} has no day {day}, so the last day of the month is used."
                    if not (month == 2 and day == 29 and d.month == 2)
                    else "29 February doesn't exist this year, so 28 February is used.")
        out.append({"label": lab, "date": d.isoformat(), "display": f"{d.day} {calendar.month_name[d.month]} {d.year}",
                    "adjusted": adjusted, "note": note})
    return out


def quarter_span(year, month, day):
    """A 3-month review window starting on the given date: last day = start + 3 months - 1 day."""
    _check(month, day, year)
    start = datetime.date(year, month, day)
    end_plus, _ = add_months(year, month, day, 3)
    end = end_plus - datetime.timedelta(days=1)
    return {"start": start.isoformat(), "end": end.isoformat(), "days": (end - start).days + 1,
            "next_review": end_plus.isoformat()}


def cusp_position(month, birth_month):
    """Elunara's cusp idea: where a calendar month sits relative to the birth month."""
    if not (1 <= month <= 12 and 1 <= birth_month <= 12):
        raise ValueError("Months must be 1-12.")
    if month < birth_month:
        return "closing_cycle"
    if month == birth_month:
        return "crossover"
    return "established_cycle"


def year_of_life_numbers(month, day, start_year):
    """Calendar Personal Years (Elunara method) across the year of life that starts on the birthday in start_year.

    Also returns the number a birthday-to-birthday school would use for the whole year of life,
    labelled as the other convention (for explanation only).
    """
    first = personal_year(month, day, start_year)
    second = personal_year(month, day, start_year + 1)
    m = calendar.month_abbr
    split = [{"from": f"{m[month]} {start_year}", "to": f"Dec {start_year}", "personal_year": first["label"],
              "working": first["working"]}]
    if month > 1:
        split.append({"from": f"Jan {start_year + 1}", "to": f"{m[month - 1]} {start_year + 1}",
                      "personal_year": second["label"], "working": second["working"]})
    return {"calendar_method": split, "this_calendar_year": first, "next_calendar_year": second,
            "birthday_school_number": first["label"]}


if __name__ == "__main__":
    import json
    import sys
    args = [int(a) for a in sys.argv[1:]] or [7, 18]
    print(json.dumps(summary(*args), indent=1, ensure_ascii=False))
