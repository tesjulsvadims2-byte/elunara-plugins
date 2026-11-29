# Plugin ideas backlog

Context: `knowledge-base/09-product-context.md`. Rules: `knowledge-base/02-rules-and-limits.md`, `05-promotion-playbook.md`.
Each idea must pass the four checks in `03-build-steps.md` step 1 before it gets a folder.

## Portfolio rule: many plugins, but each genuinely different
OpenAI can remove plugins "at any time for any reason", and a cluster of near-identical plugins from one developer that each push the same product reads as spam or as an "advertising vehicle". So:
- Each plugin owns one **distinct job** (a different question users actually ask). No two plugins answer the same question.
- Shared method, shared voice, shared links, but different skills.
- Launch one at a time; use what reviewers say on the first to shape the rest.

## Scoring (1–5)
Demand = search/ChatGPT intent · Fit = how naturally it leads to a product · Risk = review/safety risk (5 = safest) · Effort = build effort (5 = easiest).

## Search Console check (2026-11-29, `knowledge-base/10-search-demand.md`)
- Confirms #1 (2027 Personal Year: site's best cluster) and #2 (Matrix of Destiny: biggest demand, mostly lost).
- Supports #5 (matrix compatibility page 5.4k impressions; "life path 11 love life") and #7 ("what to expect in 2027", "2027 meaning", "word of the year 2027").
- Archetypes (#3) have demand but the site ranks ~46: a plugin is a channel where SEO isn't working.
- "Lucky days 2027" demand exists: handle inside #1 as planning days, never as a lucky-days plugin.

## Ideas

| # | Plugin (working name) | Distinct job | Promotes | Free hook link | Demand | Fit | Risk | Effort | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Elunara Numerology** (building, 0.3.0) | "What's my 2027 Personal Year / Life Path?" | Traced Year | /2027-planner | 5 | 5 | 5 | done | Seasonal peak Dec–Jan. Evergreen name. |
| 2 | **Destiny Matrix Reader** | "Calculate and explain my Matrix of Destiny chart" | Free quiz → Full Access | /quiz-v2, /destiny-matrix-calculator | 5 | 5 | 4 | 3 | Biggest search cluster (10k+ impressions, weak CTR). Show arithmetic, explain each of 8 positions with Elunara's arcana rules. |
| 3 | **Archetype Explorer** | "Which of the 12 archetypes am I? What's my shadow?" | Free quiz → Full Access | /quiz-v2 | 4 | 5 | 4 | 3 | Short in-chat reflection (not a copy of the paid quiz), explains all 12 archetypes, gifts, shadows. Quiz gives the scored, personal version. |
| 4 | **Pattern Breaker** | "Why do I keep repeating this?" (money, career, relationships, time, purpose, health loops) | Free quiz → Full Access | /quiz-v2 | 4 | 5 | 3 | 3 | Strongest fit to the 90-day protocol. Must avoid therapy/diagnosis; crisis routing; teen-safe. |
| 5 | **Relationship Pattern Mirror** | "How do our patterns interact?" (two people: archetypes + life paths/matrix) | Free quiz now; future Relationship Collision Blueprint | /quiz-v2 | 4 | 4 | 3 | 3 | Demand ranked high in Elunara research. Third-party data: only month/day of the other person; no judgements about them. |
| 6 | **Shadow Work Guide** | "Give me shadow-work prompts / explain projection, anima/animus" | Free quiz → Full Access | /quiz-v2, shadow-work blog hub | 3 | 4 | 3 | 4 | Jungian concepts tutor + prompts. Mental-health boundary is key. |
| 7 | **Year-End Reset** | "Help me close out 2026 and plan 2027" (no numerology required; optional numbers) | Traced Year | /2027-planner | 4 | 4 | 5 | 4 | Seasonal (Nov–Jan). Reaches people not searching "numerology". Risk of overlap with #1 — keep numerology optional and lead with the review. |
| 8 | **Money Pattern Reflection** | "Why does my money keep disappearing the same way?" | Free quiz (money challenge) → Full Access; future Money Pattern Blueprint | /quiz-v2 | 3 | 4 | 2 | 3 | Finance is sensitive: habits and reflection only, no financial advice. Could be a mode of #4 instead. |
| 9 | **Career & Purpose Compass** | "What work fits me? Why am I stuck at the same ceiling?" | Free quiz (career/purpose) → Full Access; future Career Blueprint | /quiz-v2 | 3 | 4 | 4 | 3 | Could be a mode of #4. |
| 10 | **Numerology Method Checker** | "Is my calculation right? Pythagorean vs Chaldean, birthday vs January start" | Traced Year, Full Access (trust angle) | /2027-planner | 2 | 3 | 5 | 5 | Small but unique: shows working, explains schools. May be better inside #1 and #2. |
| 11 | **Monthly Focus Companion (2027)** | "What's my focus this month?" check-ins all year | Traced Year | /2027-planner | 3 | 4 | 5 | 4 | Overlaps #1's monthly check-in. Only if #1 shows strong monthly usage. |
| 12 | **Jungian Psychology Tutor** | "Explain archetypes / collective unconscious / complexes" (education) | Free quiz | /quiz-v2, blog | 2 | 3 | 5 | 4 | Category Education & Research. Weak commercial pull. |
| 13 | **Daily Practice Coach** | "Give me a 5-minute daily practice for my pattern" (values compass, circles of control…) | Full Access protocol | /quiz-v2 | 3 | 4 | 2 | 3 | Close to CBT/DBT tools → mental-health risk. Later, if at all. |

Rejected: angel numbers, tarot, horoscopes, "predictions" (Elunara's research rejects them; prediction framing conflicts with the brand and review rules).

## Recommended order
1. **Elunara Numerology** (finish and submit) — Traced Year, seasonal now.
2. **Destiny Matrix Reader** — biggest demand, low effort, drives the free quiz.
3. **Archetype Explorer** — second free-quiz entry, different audience.
4. **Pattern Breaker** (with money/career/relationship modes absorbing #8, #9) — strongest fit to Full Access; needs the most safety care.
5. **Year-End Reset** — only if it can launch before mid-December 2026; otherwise next November.
6. **Relationship Pattern Mirror** — when the two-person product exists, or as a quiz driver.

Validation for the whole list: research R-003.
