# Calculation contract

Aligned to the visible Elunara preview checked 29 November 2026.

Personal Year convention: January 1 through December 31 of the target year. Some traditions start on the birthday or preserve masters at different stages; acknowledge this if needed, then show this convention rather than mixing methods.

Let root(n) repeatedly sum decimal digits until n is 1–9.
Universal Year: root(target calendar year). For 2027, 2 + 0 + 2 + 7 = 11 → 2; its shared traditional notation is 11/2. Use 2, not 11, in the Personal Year sum.

Use the actual calendar birth month M (1–12) and day D (1–31), without separately reducing either component. Compute S = M + D + Universal Year. Repeatedly sum the digits of S until 1–9; record the chain. If that chain, including S, passes through 11, 22 or 33, retain the encountered master label alongside its base as 11/2, 22/4 or 33/6. Always calculate further months from the final single digit. Do not introduce master labels merely because a birth component equals 11 or 22, or because the Universal Year passes through 11.

Equivalently, fully reducing month/day first gives the same base digit, but can erase a master encountered in the combined sum. Therefore show the raw calendar components first and never switch component methods. Explain component reductions only as an equivalence for the base, not as the source of master notation.

Examples for 2027:

- July 18: 7 + 18 + 2 = 27 → 2 + 7 = 9.
- February 7: 2 + 7 + 2 = 11 → 1 + 1 = 2; display 11/2.
- November 9: 11 + 9 + 2 = 22 → 2 + 2 = 4; display 22/4.
- November 20: 11 + 20 + 2 = 33 → 3 + 3 = 6; display 33/6.
- November 22: 11 + 22 + 2 = 35 → 3 + 5 = 8, not a master Personal Year.
- February 29: 2 + 29 + 2 = 33 → 6; display 33/6. A leap-day birthday is valid even though 2027 is not a leap year.

Personal Month: root(Personal Year's single digit + calendar month 1–12). Show the complete sum and reductions. Match the website's month labels 1–9, even if the sum passes through a master. Example: Personal Year 11/2, September: 2 + 9 = 11 → 2, Personal Month 2. Do not add 11 instead of 2. December uses 12, not a birth month.

If a different calendar year is explicitly requested, calculate its own Universal Year and Personal Year first using this same algorithm. No birth year is needed.

Date validation: require integers, month 1–12; days up to 31 for Jan/Mar/May/Jul/Aug/Oct/Dec, 30 for Apr/Jun/Sep/Nov, 29 for Feb. Reject zero, negatives, decimals and impossible dates such as April 31 or February 30. Do not invent missing inputs or silently swap an ambiguous date such as 03/04. Ask one concise clarification.
