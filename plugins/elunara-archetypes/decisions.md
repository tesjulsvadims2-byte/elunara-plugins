# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-29 | `name` = `elunara-archetypes`, display name "Elunara Archetypes" | "Archetype Explorer" is taken by a GPT; the "Elunara …" prefix matches the publisher's other plugins. Name is permanent. |
| 2026-11-29 | Category Entertainment, not Education & Research | The core use is self-discovery (the reflection), matching Elunara Terms ("entertainment and self-discovery") and the numerology plugin. Education & Research fits only the Jung-explainer part and could overstate a non-scientific framework as research. |
| 2026-11-29 | Original 8 situational questions, not the website quiz | Brief: don't copy `questionsV2.json`; keeps the paid funnel's content on the site. 8 questions × 6 options = each archetype exactly 4 times, so no archetype has a head start. |
| 2026-11-29 | Scoring: 2 points first pick, 1 point second pick, fixed tie-breaks and "close blend" / "no single lead" labels | Consistent results across chats; mirrors Elunara's "dual archetype when scores are close". |
| 2026-11-29 | Result framed as "a lens to test against your experience, not a personality test result" | No unverifiable claims ("accurate"); the 12-archetype set isn't a validated measure. |
| 2026-11-29 | Ask-first target = `/quiz-v2` (free quiz + report); websiteURL/homepage = `/archetype-test` | Route `app/[locale]/archetype-test` exists and links to `/quiz-v2`. Nothing is sold on either page; playbook names `/quiz-v2` as the Product B target. |
| 2026-11-29 | product.md discloses the optional paid program after the free report (only after yes / direct question) | Honesty: the quiz is free but leads into an offer; users asking "is it really free?" get a straight answer. No prices, no purchase links. |
| 2026-11-29 | product.md discloses that the site quiz asks first name, birth date and email | So users aren't surprised by data collection off-platform; the plugin itself asks for none of these. |
| 2026-11-29 | No quiz length stated | Site page says 16 questions / ~3 min; knowledge base says ~8 min. Avoided the conflict (owner check: T-008). |
| 2026-11-29 | Minors who ask directly get one factual line, no link | Brief: never point a known minor to an 18+ purchase; the free quiz feeds an adult offer. |
| 2026-11-29 | Shadow work limited to present-day reactions; crisis → 988 (US), Samaritans 116 123 (UK/IE), local emergency | Avoids the "personal psychiatrist" framing seen in competitor GPTs; Model Spec bars diagnosis/treatment. |
| 2026-11-29 | Anima/animus explained as qualities and images; Lover described as connection, not romance/sex | Teen-safe (13–17) and the brief's non-sexual rule. |
| 2026-11-29 | No Matrix of Destiny or MBTI/Big Five scoring | Keeps scope to the owned question; Matrix belongs to a separate plugin; no clinical-style instruments. |
| 2026-11-29 | No calculation script | Scoring is simple addition documented in `reflection.md`; scripts are only for deterministic maths that needs code. |
