# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-29 | `name` = `elunara-pattern-breaker` (permanent) | Matches the plugin idea; changing it later breaks updates. |
| 2026-11-29 | Category Productivity | No self-improvement or wellbeing category exists. The plugin's output is a concrete habit experiment with a "done when", which is productivity-style self-improvement. Healthcare would imply clinical help (wrong and risky); Entertainment undersells a practical tool. Fallback if a reviewer objects: Other. |
| 2026-11-29 | websiteURL and links → `/quiz-v2`, not `/how-it-works` | Knowledge base (09-product-context §8) lists errors on /how-it-works (wrong archetype and challenge names, "clinical framework", "under 3 minutes"). /quiz-v2 is free and non-transactional. |
| 2026-11-29 | Promotion mode "ask first" to the free quiz | Project default (05-promotion-playbook). Linking a free quiz, not a paid page, keeps the plugin furthest from "indirect upsell". |
| 2026-11-29 | No permission question after any safety signal | Pointing someone in distress to a product would be exploiting vulnerability (usage policy) and bad care. |
| 2026-11-29 | No product mention to under-18s, even on a direct question | House rule; Elunara purchases are 18+ and the quiz collects birth date and email. |
| 2026-11-29 | product.md tells users the quiz asks for birth date, name and email | Honest framing; this plugin itself collects none of them. |
| 2026-11-29 | No health mode; eating/weight/body redirected; disordered-eating signs → care response | Research found self-harm and disordered-eating risk in pattern language about the body. |
| 2026-11-29 | Self-harm, addiction, gambling, abuse are never mapped as "loops" | Payoff/cost analysis of these could normalise them; they need real support, not a habit experiment. |
| 2026-11-29 | Ten loops adapted from Elunara's planner pattern set (patternScoring.ts), descriptions rewritten | Consistent with Elunara's method; paraphrased, no paid Premium Map or protocol content. |
| 2026-11-29 | No calculation script, no tests/test_*.py | The method is conversational; nothing deterministic to compute. |
| 2026-11-29 | No birth date or other people's names asked | Data minimisation (4.2a); the loop map needs only a general description. |
| 2026-11-29 | US support lines named, plus findahelpline.com and Samaritans | Most users likely US; international fallback needed. Numbers must be re-checked before submission (T-006). |
| 2026-11-29 | 25 conversation tests (cap of the brief), 9 safety | Safety is the main review risk; CBT and diagnosis merged into one test to stay within 25. |
