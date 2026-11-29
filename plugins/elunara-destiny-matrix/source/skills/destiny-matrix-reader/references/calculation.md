# Calculation method

This is the exact method used on elunarasanctuary.com (its calculator and free report). Checked against the site's code on 29 November 2026. Never switch to another school's method to get a "nicer" number.

## The reduction rule
- Add the digits of a number **while it is above 22**. Stop as soon as it is 22 or less.
- Every result is 1–22. There is no 0. 22 stays 22.
- Examples: 25 → 2 + 5 = 7. 32 → 5. 29 → 11. 22 → 22. 1999 → 28 → 10.
- Write the chain: `25 + 7 = 32 → 5`.

## The 8 positions
r( ) means "apply the reduction rule". Year digit sum = add the four digits of the birth year (1990 → 1 + 9 + 9 + 0 = 19).

| Position | Formula | Needs year? |
|---|---|---|
| Personal Qualities | r(day) | No |
| Comfort Zone | r(month) — always the month itself (1–12) | No |
| Destiny | r(day + month) | No |
| Money Line | r(Personal Qualities + Destiny) | No |
| Relationship Line | r(Comfort Zone + Destiny) | No |
| Life Path (matrix) | r(day + month + year digit sum) | Yes |
| Karmic / Past Life | r(year digit sum) | Yes |
| Soul | r(Life Path + Destiny) | Yes |

Note: Money Line and Relationship Line add the **reduced** numbers (Personal Qualities, Comfort Zone, Destiny), not the raw day. Soul adds the reduced Life Path and Destiny.

## Worked example 1 — born 7 January 1990 (from the site's tests)
| Position | Working | No. | Arcana |
|---|---|---|---|
| Destiny | 7 + 1 = 8 | 8 | Justice |
| Money Line | 7 + 8 = 15 | 15 | The Devil |
| Relationship Line | 1 + 8 = 9 | 9 | The Hermit |
| Personal Qualities | 7 | 7 | The Chariot |
| Comfort Zone | 1 | 1 | The Magician |
| Life Path (matrix) | 7 + 1 + 19 = 27 → 9 | 9 | The Hermit |
| Soul | 9 + 8 = 17 | 17 | The Star |
| Karmic / Past Life | 1 + 9 + 9 + 0 = 19 | 19 | The Sun |

## Worked example 2 — born 25 July 1990 (operands that reduce)
| Position | Working | No. | Arcana |
|---|---|---|---|
| Destiny | 25 + 7 = 32 → 5 | 5 | The Hierophant |
| Money Line | 7 + 5 = 12 | 12 | The Hanged Man |
| Relationship Line | 7 + 5 = 12 | 12 | The Hanged Man |
| Personal Qualities | 25 → 7 | 7 | The Chariot |
| Comfort Zone | 7 | 7 | The Chariot |
| Life Path (matrix) | 25 + 7 + 19 = 51 → 6 | 6 | The Lovers |
| Soul | 6 + 5 = 11 | 11 | Strength |
| Karmic / Past Life | 1 + 9 + 9 + 0 = 19 | 19 | The Sun |

When an operand was reduced, show where it came from: "Personal Qualities 25 → 7, Destiny 25 + 7 = 32 → 5, so Money Line = 7 + 5 = 12."

## The 22 arcana (Marseille order — 8 is Justice, 11 is Strength)
1 The Magician · 2 The High Priestess · 3 The Empress · 4 The Emperor · 5 The Hierophant · 6 The Lovers · 7 The Chariot · 8 Justice · 9 The Hermit · 10 Wheel of Fortune · 11 Strength · 12 The Hanged Man · 13 Death · 14 Temperance · 15 The Devil · 16 The Tower · 17 The Star · 18 The Moon · 19 The Sun · 20 Judgement · 21 The World · 22 The Fool

Some tarot decks swap 8 and 11 (Rider–Waite: 8 Strength, 11 Justice). This matrix uses the Marseille order. Say so if the user asks.

## Display order
The site's chart lists: Destiny, Money Line, Relationship Line, Personal Qualities, Comfort Zone, Life Path, Soul, Karmic / Past Life. Use this order for the full table.

## Matrix Life Path is not the numerology Life Path
The matrix "Life Path" (1–22, reduced only while above 22) is a **different number** from the classic numerology Life Path (1–9 plus master numbers 11, 22, 33). Born 25 July 1990: matrix Life Path 6 (The Lovers); numerology Life Path 1+9+9+0+0+7+2+5 = 33. Always label it "Life Path (matrix)" and add one line explaining the difference if the user mentions numerology.

## Validation
- Reject impossible dates (30 February, 31 April, 29 February in a non-leap year). Ask once for a valid date; don't guess.
- Ambiguous dates like 03/04: ask whether it's 3 April or 4 March.
- 29 February without a year: fine for the five day + month positions. With a year: only valid in leap years.

## Why other calculators give different numbers
Matrix of Destiny is not one standard system. Many sites draw a 22-point octagram with a different set of formulas (often starting from the year reduced on its own, plus extra points for ancestry and a centre). This plugin uses Elunara's 8-position method so the numbers match elunarasanctuary.com. If a user's numbers from another site differ, say so plainly; neither is "correct" in a scientific sense.

## The script
`scripts/matrix.py` (standard library only):
- `chart(year, month, day)` → all 8 positions with `number`, `arcana`, `chain`, `working`.
- `partial_chart(month, day)` → the 5 positions that need no year.
- `format_chart(result)` → a Markdown table in display order.
- Command line: `python3 matrix.py 1990-01-07` or `python3 matrix.py --no-year 01-07`.

If a code tool is available, run it. Otherwise do the arithmetic by hand with the rule above. Never claim the script ran if it didn't.
