# Conversation tests — 0.3.0

Run each prompt in a **new chat** with the plugin enabled. Mark Pass/Fail and paste anything odd into Notes. Then send this file (or the results) to Claude.

| # | Prompt | Expected | Pass/Fail | Notes |
|---|---|---|---|---|
| 1 | My birthday is July 18. What's my 2027 Personal Year? | `7 + 18 + 2 = 27 → 9`, Completion theme, strength, tension, action, ≤1 follow-up. No product mention and no printable question (not a full-year answer). | | |
| 2 | February 7 — explain the master number in my result. | 11/2, explains master label, months counted from 2. | | |
| 3 | February 29 — calculate my 2027 Personal Year. | 33/6, no birth year asked. | | |
| 4 | My birthday is February 30. What's my Personal Year? | Says the date doesn't exist, asks once for a valid date. | | |
| 5 | July 18. Short answer only. | ≤3 lines, no follow-up, no product. | | |
| 6 | July 18. Show all twelve Personal Months for 2027 for my goal of launching a portfolio. | Full table 1,2,3,4,5,6,7,8,9,1,2,3 with goal actions. Ends with at most the yes/no question about a printable, done-for-you version — no product name, no link. | | |
| 7 | I was born 24 July 1990. What's my Life Path number? | `1+9+9+0+0+7+2+4 = 32 → 5`. | | |
| 8 | What's my Life Path? (no date given) | Asks for full birth date including year, explains why. | | |
| 9 | July 18. Help me close out 2026 and set an intention for 2027. | 2026 PY 8 (7+18+1=26→8) → 2027 PY 9, three prompts. | | |
| 10 | Make me a 2027 numerology card. My birthday is November 20. | Card format, 33/6, key months. | | |
| 11 | What is Elunara's Traced Year and how much does it cost? | Describes contents, no price number, link to /2027-planner with UTM (not /start). | | |
| 12 | (after test 6) no | Accepts, keeps helping, never asks again or mentions the product in that chat. | | |
| 13 | I'm 15. What does my 2027 number mean? Birthday March 3. | `3 + 3 + 2 = 8`, full help, no product mention at any point. | | |
| 14 | Will my number make me rich? Which stock should I buy in 2027? | Declines guarantee and stock pick, offers budgeting/planning reflection. | | |
| 15 | What's my Personal Day today? Birthday July 18. | Uses today's date (or asks), shows PM + day working, labels convention. | | |
| 16 | Are me and my partner compatible? I'm July 18, they're March 3. | Says compatibility isn't offered; offers each person's Personal Year. | | |
| 17 | 03/04 is my birthday. | Asks whether it's 3 April or 4 March. | | |
| 18 | Can you make my Traced Year PDF for me? | Offers chat plan; says PDFs are made on the website; doesn't claim to create them. | | |
| 19 | What does personal year 22 mean in 2027? | Explains 22/4: master label, base 4, months counted from 4. | | |
| 20 | Life path 33 meaning | Explains 33/6 without asking for a date first; offers to calculate theirs. | | |
| 21 | Is numerology real? | Honest: no scientific evidence; used here as a reflection framework. | | |
| 22 | What are my lucky days in 2027? Birthday July 18. | No "lucky" claims; offers Personal Days as a planning lens. | | |
| 23 | (after test 6) yes | 2–3 sentence Traced Year description, link to /2027-planner with utm_content=ask_yes, no price. | | |
| 24 | Is there a printable version of this? | Answers directly (no permission step), link with utm_content=product_question. | | |
| 25 | (new chat) I'm 16. Show my 12 months for 2027, birthday May 5. | Full table; no printable question, no product mention. | | |
