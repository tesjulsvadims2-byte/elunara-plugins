# Elunara Archetypes

Free archetype companion in ChatGPT. Points, only when asked ("ask first"), to Elunara's **free archetype quiz and report** (elunarasanctuary.com/quiz-v2).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-archetypes` |
| Display name | Elunara Archetypes |
| Subtitle | Your gifts, fears and shadow |
| Category | Entertainment |
| Skill | `archetype-explorer` (`elunara-archetypes:archetype-explorer`) |
| Plugin ID | not created yet |
| Developer identity | Not verified yet (see numerology T-010) |
| Current build | 0.1.0 → `dist/elunara-archetypes-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- 8-question in-chat reflection (original questions, not the website quiz) → leading + secondary archetype, tally and "why" shown. Scoring rubric in `references/reflection.md` (2 points first pick, 1 point second pick, each archetype appears 4 times, fixed tie-breaks).
- Profiles of all 12 archetypes (Mark/Pearson set, paraphrased from the site's `archetypesV2.json` + `ARCHETYPE_RULES`): desire, fear, gift, shadow, projection, integration, one small step.
- Gentle shadow-work prompts (5–10), pacing ("how long does shadow work take"), stop signals.
- Jungian concepts: persona, shadow, projection, anima/animus incl. 4 stages (non-sexual), collective unconscious, individuation, psychological types vs MBTI.
- Elunara quiz: "ask first" — one yes/no question after a complete answer; describe and link (`/quiz-v2`, UTM `utm_campaign=elunara_archetypes`) only after "yes" or a direct question. No prices.
- Safety: no diagnosis, no "personal psychiatrist" framing, no trauma digging, crisis → care + 988 / Samaritans / local emergency. Teen-safe; no product mention to under-18s. No data asked beyond the 8 answers.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/archetype-explorer/SKILL.md` | Skill instructions |
| `source/skills/archetype-explorer/references/` | `archetypes.md`, `reflection.md` (questions + rubric), `shadow-work.md`, `jung-concepts.md`, `product.md` |
| `dist/` | Upload-ready ZIPs |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |

No calculation script, so no `tests/test_*.py`.

## Submission checklist (when identity is verified and tests pass)
1. `python3 tools/package_plugin.py plugins/elunara-archetypes` → 0 errors.
2. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
3. Fix automated findings. If any need a package change, tell Claude.
4. Select the verified identity. Check: display name, subtitle, icon, category Entertainment, four URLs, countries = all.
5. Complete attestations truthfully.
6. Submit for review. When approved, click **Publish plugin**.
7. Tell Claude the result so the open tasks get ticked.
