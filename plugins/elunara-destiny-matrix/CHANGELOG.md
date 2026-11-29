# Changelog

## 0.1.0 — 2026-11-29 (built, not submitted)
- First build. Skill `destiny-matrix-reader`: full 8-position Matrix of Destiny chart with working, "how to read your chart" walkthrough, one-position deep dive, optional octagram-style text sketch, short answer mode.
- `scripts/matrix.py` ports the site's method exactly (reduce while above 22; Marseille order). Verified against `services/matrixCalculator.ts` on every date 1900–2030 (0 mismatches). `tests/test_matrix.py` added.
- Short arcana and position meanings paraphrased from the site's interpretation rules and position database.
- Promotion = "ask first", pointing only to the free Archetype + Matrix quiz (`/quiz-v2`, `utm_campaign=elunara_destiny_matrix`). No paid product mentioned.
- Safety: Money Line is never financial advice; Karmic / Past Life read as symbolism; no predictions; two-person compatibility out of scope; teen-safe.
