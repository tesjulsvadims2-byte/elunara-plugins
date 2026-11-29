# Elunara Year Review

Free guided year end review in ChatGPT. Owns the question "Help me close the year and plan the next". Works without numerology; a Personal Year handover is an optional layer. Ask-first pointer to **Traced Year 2027** (elunarasanctuary.com/2027-planner).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-year-review` |
| Display name | Elunara Year Review |
| Subtitle | Close 2026, set one 2027 goal |
| Category | Productivity |
| Skill | `year-review` (`elunara-year-review:year-review`) |
| Plugin ID | not created yet |
| Developer identity | Not verified yet (see project TODO / Elunara Numerology T-010) |
| Current build | 0.1.0 → `dist/elunara-year-review-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- Quick (5 questions) or deep (15 questions, three rounds) year review across work/school, money habits, relationships, health routines, growth, fun.
- Wins, lessons, stop/keep/start; life audit 1–10 per area; pick ONE focus area.
- One goal → first step, "done when", first 30 days, quarterly check-in plan; saveable year review card.
- Optional word of the year helper; mid-year reset, birthday review, any year (uses today's date, not hard-coded).
- Optional numerology layer: review-year → next-year Personal Year handover (birth month + day only), same method as Elunara Numerology (`scripts/calculate.py`, copied).
- "Ask first": after a complete 2027 goal plan, one yes/no question about a printable month-by-month version; Traced Year described and linked (info page, UTM `utm_campaign=elunara_year_review`) only after "yes" or a direct question. No prices.
- No predictions; health = everyday routines only; gentle mode for hard years/grief; crisis → 988 / local support; teen-safe; no data sent anywhere.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/year-review/references/` | Questions, life audit, goal plan, numerology layer, product rule |
| `source/skills/year-review/scripts/calculate.py` | Numerology arithmetic (copied from Elunara Numerology, plus `handover()`) |
| `dist/` | Upload-ready ZIPs |
| `tests/test_calculate.py` | Arithmetic tests (run before packaging) |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |

## Submission checklist (when identity is verified and live tests pass)
1. `python3 -I plugins/elunara-year-review/tests/test_calculate.py` → all pass.
2. `python3 tools/package_plugin.py plugins/elunara-year-review` → 0 errors.
3. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
4. Fix automated findings. If any need a package change, tell Claude.
5. Select the verified identity. Check: display name, subtitle, icon, category Productivity, four URLs, countries = all.
6. Complete attestations truthfully.
7. Submit for review. When approved, click **Publish plugin**.
8. Tell Claude the result so T-013/T-014 get ticked.
