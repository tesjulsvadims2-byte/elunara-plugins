# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-29 | `name` = `elunara-values-compass`, display "Elunara Values Compass" | Matches `_ideas.md` row 6; name is permanent. No "Plugin" suffix. |
| 2026-11-29 | Subtitle "Name your top 5 values" (22 chars) | Concrete outcome; under the 30-char limit. |
| 2026-11-29 | Category Productivity | Coordinator spec. A values exercise ends in a weekly action and decision reflection, so Productivity is accurate; Entertainment would undersell it. |
| 2026-11-29 | Ask-first target = free quiz `/quiz-v2`, not a paid product | Playbook: point Product B traffic to the free quiz; nothing is sold on that page. Lowest indirect-upsell risk. |
| 2026-11-29 | Permission question only after a complete profile (top 5 + alignment + action) | Free value must be complete first; one question per chat. |
| 2026-11-29 | Disclose that the quiz asks for birth date, name and email | The plugin itself collects nothing; users should know the site does before they click. |
| 2026-11-29 | No calculation script, no `tests/test_*.py` | Only averages and totals; the narrowing and gap rules are documented in `references/method.md` so results stay consistent. |
| 2026-11-29 | Curated list of 40 values in 8 groups of 5 | Long enough to cover common values, short enough to scan on a phone; groups make trade-off pairs meaningful. Own words allowed. |
| 2026-11-29 | Trade-off round = n − 5 pair questions + one swap check | Few questions (max 5 for 10 values), deterministic, and the swap check corrects a bad pairing. |
| 2026-11-29 | Biggest gap = lowest single score (value × area), fixed tie-breaks | Mirrors the site's Values Compass idea (importance vs alignment): top-5 values are high importance by definition, so a low alignment score is the gap. A single cell gives a more concrete action than an average. |
| 2026-11-29 | Areas = work/study, relationships, time use | Spec. "Study" makes it work for teens. |
| 2026-11-29 | Decision helper scores −2 to +2 and never names a winner | Reflection only; no life-changing directives, especially on jobs and relationships. |
| 2026-11-29 | Story route uses proud / angry / envy prompts | Common values-elicitation prompts; anger and envy surface values people don't list. Stories kept general for privacy. |
| 2026-11-29 | No product mention to users under 18; under-18 direct question → "designed for adults", no link | Project hard limit; the site's quiz has no age gate. |
