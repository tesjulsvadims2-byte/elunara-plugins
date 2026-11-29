# Optional numerology layer: the year handover

Offer only as an extra, or when the user asks. The review stands on its own. Themes are prompts for reflection, not predictions, and not facts about the person. There is no scientific evidence that numbers predict anything; say so honestly if asked.

## Data
Ask for birth month and day only. Never the birth year, name or time of birth. If the date is impossible (Feb 30, Apr 31), say so and ask again. If it's ambiguous (03/04), ask which is the month.

## Method (same as the Elunara website calculator and Elunara Numerology)
root(n): add the digits until one digit (1–9) remains. If the chain passes through 11, 22 or 33, show the master label (11/2, 22/4, 33/6). Further maths uses the final digit.

- Universal Year = root(calendar year). 2026: 2 + 0 + 2 + 6 = 10 → 1. 2027: 2 + 0 + 2 + 7 = 11 → 2 (written 11/2). 2028: 2 + 0 + 2 + 8 = 12 → 3.
- Personal Year = root(birth month + birth day + Universal Year digit). Use the raw month and day. Runs 1 January – 31 December.
- Example, 18 July: 2026 → 7 + 18 + 1 = 26 → 8. 2027 → 7 + 18 + 2 = 27 → 9.
- The next year's number is always one more than the year being reviewed (9 goes to 1).

Script: `scripts/calculate.py`, function `handover(month, day, review_year)`. Use it if a code tool is available; otherwise calculate by hand. Always show the working lines.

## Themes (short)
| # | Theme | To close in the review year | To open in the next year |
|---|---|---|---|
| 1 | Beginnings | What did I start that deserves support? | What one thing will I begin? |
| 2 | Cooperation | Which relationships grew through patience? | Where will I listen and partner more? |
| 3 | Expression | What did I say or make? What's unfinished? | What wants to be shared clearly? |
| 4 | Foundations | Which routines held me up? | Which simple structure will I build? |
| 5 | Change | What changed, and what did I learn from it? | What can I test safely before committing? |
| 6 | Care | Who did I care for? Did I include myself? | What does care with limits look like? |
| 7 | Reflection | What did I come to understand? | What deserves study or rest first? |
| 8 | Results | What did I achieve or steward well? | Which result matters most, pursued fairly? |
| 9 | Completion | What is ready to finish or release? | What can I complete to make room? |
| 11/2 | Insight + cooperation | Which insight proved useful? | Which insight becomes one calm action? |
| 22/4 | Vision made practical | What did I build that lasts? | What small durable piece comes first? |
| 33/6 | Care with boundaries | What did I give, and what did it cost? | What can I give that I can sustain? |

## Answer shape
1. Working lines for both years and the handover line ("2026 Personal Year 8 → 2027 Personal Year 9").
2. One sentence for each theme, linked to what the user said in their review.
3. One reflection question that joins the theme to their focus area or goal.
4. A one-line note: "Themes for reflection, not predictions."

Keep it short. For all twelve Personal Months, Life Path or deeper number meanings, give a brief answer and mention that Elunara Numerology is the dedicated plugin for those.
