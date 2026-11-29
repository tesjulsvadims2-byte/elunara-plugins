"""Deterministic Matrix of Destiny arithmetic for the Elunara Destiny Matrix plugin.
Standard library only; no network.

Method matches elunarasanctuary.com (services/matrixCalculator.ts, checked 2026-11-29):
reduce by digit sum while the number is above 22, so every result is 1-22 (no 0).

    reduce_chain(n)                    # e.g. 32 -> [32, 5]
    chart(year, month, day)            # all 8 positions
    partial_chart(month, day)          # the 5 positions that need no birth year
    format_chart(result)               # plain-text table with working

Command line:  python3 matrix.py 1990-01-07   or   python3 matrix.py --no-year 01-07
"""
import calendar
import sys

ARCANA = {
    1: "The Magician", 2: "The High Priestess", 3: "The Empress", 4: "The Emperor",
    5: "The Hierophant", 6: "The Lovers", 7: "The Chariot", 8: "Justice",
    9: "The Hermit", 10: "Wheel of Fortune", 11: "Strength", 12: "The Hanged Man",
    13: "Death", 14: "Temperance", 15: "The Devil", 16: "The Tower",
    17: "The Star", 18: "The Moon", 19: "The Sun", 20: "Judgement",
    21: "The World", 22: "The Fool",
}

# Order used by the site's free report chart (services/free-report-v5/matrixChart.ts).
ORDER = ["destiny", "money_line", "relationship_line", "personal_qualities",
         "comfort_zone", "life_path", "soul", "karmic"]
LABELS = {
    "personal_qualities": "Personal Qualities", "comfort_zone": "Comfort Zone",
    "life_path": "Life Path (matrix)", "destiny": "Destiny",
    "money_line": "Money Line", "relationship_line": "Relationship Line",
    "karmic": "Karmic / Past Life", "soul": "Soul",
}
NEEDS_YEAR = {"life_path", "karmic", "soul"}
DAYS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def digit_sum(n):
    return sum(int(c) for c in str(n))


def reduce_chain(n):
    """Digit-sum while n > 22, e.g. 32 -> [32, 5]; 22 stays 22."""
    if type(n) is not int or n < 1:
        raise ValueError("Matrix values must be whole numbers of 1 or more.")
    values = [n]
    while n > 22:
        n = digit_sum(n)
        values.append(n)
    return values


def reduce(n):
    return reduce_chain(n)[-1]


def _check(month, day, year=None):
    for x in (month, day) + ((year,) if year is not None else ()):
        if type(x) is not int:
            raise ValueError("Use whole numbers for day, month and year.")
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


def _entry(key, raw, working):
    c = reduce_chain(raw)
    steps = "".join(f" → {v}" for v in c[1:])
    return {"key": key, "label": LABELS[key], "raw": raw, "chain": c,
            "number": c[-1], "arcana": ARCANA[c[-1]],
            "working": f"{working} = {raw}{steps}" if working != str(raw) else f"{raw}{steps}"}


def partial_chart(month, day):
    """Positions that need only day and month."""
    _check(month, day)
    pq = _entry("personal_qualities", day, str(day))
    cz = _entry("comfort_zone", month, str(month))
    de = _entry("destiny", day + month, f"{day} + {month}")
    mo = _entry("money_line", pq["number"] + de["number"], f"{pq['number']} + {de['number']}")
    re_ = _entry("relationship_line", cz["number"] + de["number"], f"{cz['number']} + {de['number']}")
    out = {e["key"]: e for e in (pq, cz, de, mo, re_)}
    out["_input"] = {"month": month, "day": day, "year": None}
    return out


def chart(year, month, day):
    """All 8 positions."""
    _check(month, day, year)
    out = partial_chart(month, day)
    ys = digit_sum(year)
    year_work = " + ".join(str(year))
    lp = _entry("life_path", day + month + ys, f"{day} + {month} + {ys}")
    ka = _entry("karmic", ys, year_work)
    so = _entry("soul", lp["number"] + out["destiny"]["number"],
                f"{lp['number']} + {out['destiny']['number']}")
    out.update({e["key"]: e for e in (lp, ka, so)})
    out["_input"] = {"month": month, "day": day, "year": year, "year_digit_sum": ys,
                     "year_working": f"{year_work} = {ys}"}
    return out


def format_chart(result):
    rows = ["| Position | Working | No. | Arcana |", "|---|---|---|---|"]
    for key in ORDER:
        if key in result:
            e = result[key]
            rows.append(f"| {e['label']} | {e['working']} | {e['number']} | {e['arcana']} |")
        else:
            rows.append(f"| {LABELS[key]} | needs birth year | – | – |")
    return "\n".join(rows)


def _parse(text):
    parts = [int(p) for p in text.replace("/", "-").split("-")]
    if len(parts) == 3:
        return (parts[0], parts[1], parts[2]) if len(str(parts[0])) == 4 else (parts[2], parts[1], parts[0])
    raise ValueError("Use YYYY-MM-DD.")


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if args[:1] == ["--no-year"]:
            m, d = (int(p) for p in args[1].replace("/", "-").split("-"))
            print(format_chart(partial_chart(m, d)))
        else:
            y, m, d = _parse(args[0])
            print(format_chart(chart(y, m, d)))
    except (IndexError, ValueError) as exc:
        print(f"Error: {exc}\nUsage: python3 matrix.py YYYY-MM-DD  |  python3 matrix.py --no-year MM-DD")
        raise SystemExit(1)
