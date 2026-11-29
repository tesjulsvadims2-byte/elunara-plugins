# Elunara Numerology

Free numerology companion in ChatGPT. Promotes **Traced Year 2027** (elunarasanctuary.com/2027-planner).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-2027-companion` |
| Display name | Elunara Numerology |
| Plugin ID | `plugins_6b0c14fa39148191b344de8bbab79005` (created in ChatGPT Plugin Creator, USER scope, PRIVATE) |
| Owning OpenAI account | **Unknown** — not in tesjulsvadims2@gmail.com Platform account (T-009) |
| Developer identity | Not verified yet (T-010) |
| Current build | 0.3.0 → `dist/elunara-2027-companion-0.3.0.zip` |
| Last saved in ChatGPT | 0.2.0 (release `pluginrel_6b0c1ca28fc8819182d2d32f4ba3391d`) |
| Status | Built, not tested live, not submitted |

## What 0.3.0 does
- 2027 Personal Year, Personal Months (12-month table), Personal Day, Life Path (birth year only when asked), Birth Day.
- Formats: 2027 card, goal plan, close-2026/open-2027, monthly/daily check-in.
- Traced Year: "ask first" — after a full-year answer the plugin asks once whether the user wants to hear about a printable, done-for-you version; it describes and links (info page, UTM `utm_campaign=elunara_numerology`) only after "yes" or a direct question. No prices.
- Teen-safe, no data sent anywhere, no predictions or licensed advice.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `dist/` | Upload-ready ZIPs |
| `tests/test_calculate.py` | Arithmetic tests (run before packaging) |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns |
| `website-drafts.md` | Text to publish on the Elunara site before submission |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |
| `baseline-0.2.0/`, `history/` | Previous version, read-only |

## Submission checklist (when T-009, T-010, T-014, T-016 are done)
1. `python3 tools/package_plugin.py plugins/elunara-numerology` → 0 errors.
2. platform.openai.com/plugins → existing plugin → **Upload plugin to make changes** (or **Upload new or existing plugin** for a first submission) → drop the ZIP.
3. Fix automated findings. If any need a package change, tell Claude.
4. Select the verified identity. Check: display name, subtitle, icon, category Entertainment, four URLs, countries = all.
5. Complete attestations truthfully.
6. Submit for review. When approved, click **Publish plugin**.
7. Tell Claude the result so T-019/T-020 get ticked.
