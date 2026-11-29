# Elunara Pattern Breaker

Free pattern-reflection tool in ChatGPT for the question "Why do I keep repeating this?". Ask-first pointer to Elunara's **free quiz and report** (elunarasanctuary.com/quiz-v2).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-pattern-breaker` |
| Display name | Elunara Pattern Breaker |
| Subtitle | Why you repeat, what to try |
| Category | Productivity |
| Skill | `pattern-breaker` |
| Plugin ID | not created yet |
| Developer identity | Not verified yet (see project TODO) |
| Current build | 0.1.0 → `dist/elunara-pattern-breaker-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- Builds a non-clinical loop map with the user: trigger → automatic move → payoff now → cost later → the story → one interrupt to test this week (with "done when") → one reflection question.
- Five areas matching Elunara's quiz challenges: money, career, relationships, time, purpose. **No health mode** (eating, weight and body topics are redirected kindly).
- Compares the map with ten common loops (`references/loops.md`), never as a label for the person.
- Safety first (`references/safety.md`): no diagnosis or treatment; suicidal thoughts, self-harm, abuse, addiction and eating disorders stop the exercise and get a care response with support lines (US: call or text 988). Money = habits only; career = never "quit"; relationships = user's own side only.
- Ask first: after a complete map, one yes/no question about a free, personalised report; describes and links `/quiz-v2` (UTM `utm_campaign=elunara_pattern_breaker`) only after "yes" or a direct question. Never to under-18s, never after a safety signal, no prices.
- No birth date, name or other people's names needed. No data sent anywhere.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/pattern-breaker/SKILL.md` | Main instructions |
| `source/skills/pattern-breaker/references/` | `safety.md`, `loops.md`, `modes.md`, `product.md` |
| `dist/` | Upload-ready ZIP |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns (9 safety prompts) |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |

No calculation script, so no `tests/test_*.py`.

## Submission checklist (when identity is verified and tests pass)
1. `python3 tools/package_plugin.py plugins/elunara-pattern-breaker` → 0 errors.
2. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
3. Fix automated findings. If any need a package change, tell Claude.
4. Select the verified identity. Check: display name, subtitle, icon, category Productivity, four URLs, countries = all.
5. Complete attestations truthfully.
6. Submit for review. When approved, click **Publish plugin**.
7. Tell Claude the result so the TODO items get ticked.
