# Elunara Birthday Review

Free birthday-to-birthday review and planner in ChatGPT. Ask-first pointer to **Traced Year 2027** (elunarasanctuary.com/2027-planner).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-birthday-review` |
| Display name | Elunara Birthday Review |
| Subtitle | Look back, plan your next year |
| Category | Productivity |
| Skill | `birthday-review` |
| Plugin ID | not created yet |
| Current build | 0.1.0 → `dist/elunara-birthday-review-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- Look-back since the last birthday: quick (5 questions) or deep (about 12) — highlights, change, lessons, people, what to leave behind.
- "Year in a sentence" summary from the user's own answers.
- Plan for the next year of life: 1–3 themes, one goal with first step and "done when", check-ins at 3, 6, 9 months and next birthday with real dates (asks only month + day; 29 Feb → 28 Feb in non-leap years, stated).
- Personal quarterly review mode for any three months.
- Optional numerology layer (opt-in): Personal Year for this calendar year and next (Elunara's calendar-year method), birthday-to-birthday convention explained, Elunara's "cusp" idea in one line.
- Traced Year: "ask first" — after a complete birthday plan whose dates overlap 2027, one yes/no question; description + info-page link (UTM `utm_campaign=elunara_birthday_review`) only after "yes" or a direct question. No prices. Never to under-18s or in hard/grief conversations.
- Milestone and hard birthdays handled gently; crisis routing; teen-safe; no data sent anywhere.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/birthday-review/scripts/calculate.py` | Numerology (copied from Elunara Numerology) + birthday/quarter date helpers |
| `dist/` | Upload-ready ZIPs |
| `tests/test_calculate.py` | Arithmetic and date tests (run before packaging) |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |

## Submission checklist (when identity is verified and live tests pass)
1. `python3 -I plugins/elunara-birthday-review/tests/test_calculate.py` → all pass.
2. `python3 tools/package_plugin.py plugins/elunara-birthday-review` → 0 errors.
3. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
4. Fix automated findings. If any need a package change, tell Claude.
5. Select the verified identity. Check: display name, subtitle, icon, category Productivity, four URLs, countries = all.
6. Complete attestations truthfully.
7. Submit for review. When approved, click **Publish plugin**.
8. Tell Claude the result so the TODO tasks get ticked.
