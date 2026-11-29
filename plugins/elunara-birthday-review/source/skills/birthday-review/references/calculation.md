# Dates and numbers

If a code tool is available, run `scripts/calculate.py`. Otherwise use these rules by hand. Never claim the script ran if it didn't.

## Ask only for birth month and day
Never ask for the birth year, age, name, email or location. Use today's date from the conversation context; if you don't know it, ask "What's today's date?" once.

Reject impossible dates (30 February, 31 April). For ambiguous dates like 03/04, ask which is the month.

## Which year of life to plan
- Birthday today, or within the last 90 days → the plan starts at that birthday (`plan_start`).
- Otherwise → the plan starts at the next birthday, and the look-back covers the time since the last one.
- If the user says which they want, do that instead.

## Birthday-to-birthday check-ins (`birthday_checkins`)
Four check-ins, counted from the real birth day: 3 months, 6 months (half-birthday), 9 months, next birthday.
- 18 July 2026 → 18 Oct 2026, 18 Jan 2027, 18 Apr 2027, 18 Jul 2027.
- If a month doesn't have that day, use its last day: 31 January → 30 April, 31 July, 31 October, 31 January.
- 29 February birthdays: use 28 February in non-leap years and say so ("29 February doesn't exist in 2027, so I've used 28 February"). The 3-, 6- and 9-month dates use the 29th (29 May, 29 August, 29 November). 2028 is a leap year.

## Quarterly review window (`quarter_span`)
Any start date. End = start + 3 months − 1 day. Next review = start + 3 months.
- 1 December 2026 → 28 February 2027; next review 1 March 2027.
- Calendar quarters: Jan–Mar, Apr–Jun, Jul–Sep, Oct–Dec.

## Personal Year (only in the optional numerology layer)
Same method as Elunara's website calculator and the Elunara Numerology plugin:

root(n) = add the digits until one digit remains; show the chain; if it passes through 11, 22 or 33, show the master label (11/2, 22/4, 33/6) and use the single digit in further sums.

- Universal Year = root(calendar year). 2026 → 10 → 1. 2027 → 11 → 2 (written 11/2).
- Personal Year = root(birth month + birth day + Universal Year digit). Use the raw month and day.

| Birthday | 2026 | 2027 |
|---|---|---|
| 18 July | 7 + 18 + 1 = 26 → 8 | 7 + 18 + 2 = 27 → 9 |
| 7 February | 2 + 7 + 1 = 10 → 1 | 2 + 7 + 2 = 11 → 2 (11/2) |
| 20 November | 11 + 20 + 1 = 32 → 5 | 11 + 20 + 2 = 33 → 6 (33/6) |
| 29 February | 2 + 29 + 1 = 32 → 5 | 2 + 29 + 2 = 33 → 6 (33/6) |

The next year's number is always one more (9 goes to 1).

## Year of life across two calendar years (`year_of_life_numbers`)
Elunara runs the Personal Year 1 January – 31 December. A year of life that starts on 18 July 2026 spans:
- Jul–Dec 2026: Personal Year 8 (2026).
- Jan–Jun 2027: Personal Year 9 (2027).
A January birthday sits almost entirely in one calendar year.

Cusp position of a calendar month (Elunara's term): before the birth month = **closing cycle**, the birth month = **crossover**, after it = **established cycle**.
