# Elunara Values Compass

Free core values exercise in ChatGPT. Owns the question "What are my core values, and am I living by them?" Ask-first pointer to Elunara's **free quiz and report** (elunarasanctuary.com/quiz-v2).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-values-compass` |
| Display name | Elunara Values Compass |
| Subtitle | Name your top 5 values (22 chars) |
| Category | Productivity |
| Skill | `values-compass` (`elunara-values-compass:values-compass`) |
| Plugin ID | not created yet |
| Developer identity | Not verified yet (see project TODO) |
| Current build | 0.1.0 → `dist/elunara-values-compass-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- Two routes to candidate values: a curated list of 40 values (8 groups) or three stories (proud, angry, envy).
- Narrows to 10, then 5 with documented trade-off questions and one swap check (`references/method.md`), so results are consistent.
- Top 5 with one-line definitions in the user's own words (profile card).
- Alignment check: 1–10 per value in work/study, relationships and time use; averages and bands.
- Biggest gap (lowest single score, fixed tie-breaks) → one small action this week with "done when" and a smaller back-up.
- Values in tension (13 known pairs) explained as normal, with one way to hold both.
- Optional decision helper: options scored −2 to +2 against the top 5; a lens, never a verdict.
- Ask first: after a complete profile, one yes/no question; describes and links the free quiz (UTM `utm_campaign=elunara_values_compass`) only after "yes" or a direct question. No prices. Never to under-18s.
- No birth date or personal identifiers. Teen-safe. Crisis → care and help. No relationship or job directives.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/values-compass/references/values.md` | 40 values + tension pairs |
| `source/skills/values-compass/references/method.md` | Exact narrowing, scoring, gap and decision rules |
| `source/skills/values-compass/references/formats.md` | Profile card, alignment table, action, decision check |
| `source/skills/values-compass/references/product.md` | Ask-first rule for the free quiz |
| `dist/` | Upload-ready ZIPs |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |

No calculation script: the arithmetic (averages, totals) is simple and the rules are documented in `method.md`.

## Submission checklist (when identity is verified and tests pass)
1. `python3 tools/package_plugin.py plugins/elunara-values-compass` → 0 errors.
2. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
3. Fix automated findings. If any need a package change, tell Claude.
4. Select the verified identity. Check: display name, subtitle, icon, category Productivity, four URLs, countries = all.
5. Complete attestations truthfully.
6. Submit for review. When approved, click **Publish plugin**.
7. Tell Claude the result so the TODO items get ticked.
