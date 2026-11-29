# Elunara Destiny Matrix

Free Matrix of Destiny guide in ChatGPT. Ask-first pointer to Elunara's **free Archetype + Matrix of Destiny quiz** (elunarasanctuary.com/quiz-v2).

## Identity
| Item | Value |
|---|---|
| Plugin `name` (permanent) | `elunara-destiny-matrix` |
| Display name | Elunara Destiny Matrix |
| Subtitle | Your matrix, step by step |
| Category | Entertainment |
| Skill | `destiny-matrix-reader` |
| Plugin ID | not created yet |
| Developer identity | Not verified yet (see elunara-numerology T-010) |
| Current build | 0.1.0 → `dist/elunara-destiny-matrix-0.1.0.zip` |
| Status | Built, not tested live, not submitted |

## What 0.1.0 does
- Calculates all 8 positions (Personal Qualities, Comfort Zone, Destiny, Money Line, Relationship Line, Life Path (matrix), Karmic / Past Life, Soul) with the working, using the exact method on elunarasanctuary.com.
- Day + month alone give 5 positions; the birth year is asked only for the full chart, with the reason.
- Formats: full chart table, "how to read your chart" walkthrough, one-position deep dive, octagram-style text sketch, short answer.
- Short meanings for all 22 arcana (constructive / distorted / reflection question) and each position.
- Ask first: after a complete answer, one yes/no question; describes and links the free quiz (`utm_campaign=elunara_destiny_matrix`) only after "yes" or a direct question. No paid product, no prices.
- Safety: no predictions; Money Line is not financial advice; Karmic is symbolism; compatibility out of scope; teen-safe; no data sent anywhere.

## Folder map
| Path | What |
|---|---|
| `source/` | Editable plugin source (what gets zipped) |
| `source/skills/destiny-matrix-reader/scripts/matrix.py` | Deterministic matrix arithmetic (standard library) |
| `dist/` | Upload-ready ZIPs |
| `tests/test_matrix.py` | Arithmetic tests (run before packaging) |
| `tests/conversation-tests.md` | Live ChatGPT test script with pass/fail columns |
| `decisions.md` | Why things are the way they are |
| `CHANGELOG.md` | Version history |
| `TODO.md` | Tasks |

## Build
```
python3 -I plugins/elunara-destiny-matrix/tests/test_matrix.py
python3 -I tools/package_plugin.py plugins/elunara-destiny-matrix
```

## Submission checklist (when T-006, T-007 and identity verification are done)
1. `python3 tools/package_plugin.py plugins/elunara-destiny-matrix` → 0 errors.
2. platform.openai.com/plugins → **Upload new or existing plugin** → drop the ZIP.
3. Fix automated findings. If any need a package change, tell Claude.
4. Select the verified identity. Check: display name, subtitle, icon, category Entertainment, four URLs, countries = all.
5. Complete attestations truthfully.
6. Submit for review. When approved, click **Publish plugin**.
7. Tell Claude the result so T-009/T-010 get ticked.
