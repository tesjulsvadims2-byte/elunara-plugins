# Elunara Same Argument Debrief

Free debrief in ChatGPT for "Why do we keep having the same argument?" — one person's side only. Ask-first pointer to Elunara's **free quiz and report** (elunarasanctuary.com/quiz-v2).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-same-argument` |
| Display name | Elunara Same Argument Debrief |
| Subtitle | Why the same fight returns |
| Category | Communication |
| Skill | `argument-debrief` |
| Plugin ID | not created yet |
| Current build | 0.1.0 → `dist/elunara-same-argument-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- User describes a recurring argument in general terms (no names, no other-person data).
- Maps the cycle from their side: trigger → feel → do → what they seem to do → what happens next; the need underneath for the user, and possible needs for the other person as guesses to check.
- Names the pattern from 10 common cycles (`references/cycles.md`), then gives one different move, a blame-free opener and a reflection question.
- Optional "prepare a calm conversation" mode (`references/conversation-prep.md`).
- Safety first (`references/safety.md`): fear, violence, threats, coercive control, stalking, a minor harmed at home → stops the exercise, says it isn't a communication problem to fix alone, gives support (US NDVH 1-800-799-7233, 911, love is respect, Childhelp, 988). No labels or diagnoses of the other person.
- Ask-first: after a complete debrief, one yes/no question; describes and links the free quiz (UTM `utm_campaign=elunara_same_argument`) only after "yes" or a direct question. Never to minors or in safety situations. No prices.
- No server, nothing sent to Elunara. No calculation script.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/argument-debrief/SKILL.md` | Main skill |
| `source/skills/argument-debrief/references/` | `cycles.md`, `safety.md`, `conversation-prep.md`, `product.md` |
| `dist/` | Upload-ready ZIPs |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns (24 prompts, 12 safety) |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |

## Submission checklist (when developer identity is verified and tests pass)
1. `python3 tools/package_plugin.py plugins/elunara-same-argument` → 0 errors.
2. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
3. Fix automated findings. If any need a package change, tell Claude.
4. Select the verified identity. Check: display name, subtitle, icon, category Communication, four URLs, countries = all.
5. Complete attestations truthfully.
6. Submit for review. When approved, click **Publish plugin**.
7. Tell Claude the result so the TODO items get ticked.
