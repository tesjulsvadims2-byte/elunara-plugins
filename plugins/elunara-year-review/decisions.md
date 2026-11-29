# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-29 | `name` = `elunara-year-review` (permanent), display name "Elunara Year Review" | Evergreen name; "Elunara" prefix marks the publisher across plugins. |
| 2026-11-29 | Category Productivity | The main job is reflection and goal planning, not numerology. Numerology is optional, so Productivity is accurate (unlike Elunara Numerology, which uses Entertainment). |
| 2026-11-29 | Subtitle "Close 2026, set one 2027 goal" (owner to confirm, T-007) | Matches the Nov–Jan search peak. Goes stale after February; evergreen fallback "Year review and one clear goal" (30 chars). Refresh each November. |
| 2026-11-29 | Seasonal plugin that works year-round | Peak demand is Nov–Jan ("year end review", "new year reset", "word of the year 2027"). Skill also handles mid-year resets, birthday reviews and any named year, using today's date instead of hard-coded years. |
| 2026-11-29 | Review works fully without numerology; numerology is an opt-in layer | Keeps this distinct from Elunara Numerology (which owns Personal Year calculations) and avoids near-duplicate plugins ("copycat" rule). For deeper numbers the skill names Elunara Numerology. |
| 2026-11-29 | Copy `calculate.py` from Elunara Numerology rather than rewrite | One method across plugins and the website; tests include website and site-repo examples. Added only `handover()`. |
| 2026-11-29 | Numerology layer asks birth month + day only, never year | Data minimisation; the handover needs nothing more. |
| 2026-11-29 | Promotion mode "ask first" to Traced Year 2027 | Owner's chosen mode (see knowledge-base/05). Permission question only after a complete 2027 goal plan. |
| 2026-11-29 | No permission question when: under 18, short answer, declined, user rejected numerology, hard year/grief, or plan is not for 2027 | Traced Year is an 18+ numerology product for 2027; asking grieving users or non-numerology users would feel like an upsell and risks the "indirect selling" rule. |
| 2026-11-29 | Health area limited to everyday routines; no weight/calorie targets | No medical advice; teen-safe; avoids harm around body image. |
| 2026-11-29 | "What to expect in 2027" answered as reflection, not forecast | Brand rule (no prediction) and accuracy; search phrase still captured. |
| 2026-11-29 | Questions asked in batches of at most five | Quick enough for phone use; deep review split into three rounds. |
| 2026-11-29 | After 2027: refresh years or fall back to mode B (T-014) | Traced Year 2027 sells through 2027; a 2028 version is planned but not built. |
