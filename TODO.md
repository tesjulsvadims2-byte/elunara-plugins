# TODO — Project

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

- [x] T-001 | owner: claude | Set up project: knowledge base, research system, tools, template, sync mechanism | done: 2026-11-29
- [x] T-002 | owner: you | Create a private GitHub repo (e.g. elunara-plugins) and send Claude its name — this cloud container is temporary | done: 2026-11-29
- [x] T-003 | owner: claude | Push the project to tesjulsvadims2-byte/elunara-plugins | blocked-by: T-002 | done: 2026-11-29
- [ ] T-004 | owner: you | Site: add a "chatgpt" channel rule in derive_channel (utm_source=chatgpt / chatgpt.com referrer) so plugin traffic is reported separately (UTMs are already captured)
- [x] T-005 | owner: you | Use one OpenAI account for all Elunara plugins; record it in knowledge-base/04-submission-steps.md (tell Claude) | done: 2026-11-30
- [ ] T-006 | owner: claude | Pick and scope the next plugin from plugins/_ideas.md after the first approval | blocked-by: elunara-numerology T-020
- [x] T-007 | owner: claude | Analyse the ElunaraSanctuary site repo and write knowledge-base/09-product-context.md (both products) | done: 2026-11-29
- [x] T-008 | owner: claude | Brainstorm plugin portfolio in plugins/_ideas.md (13 ideas, scored, recommended order) | done: 2026-11-29
- [x] T-009 | owner: research | Run R-003 plugin portfolio validation (paste 09-product-context.md and _ideas.md after the prompt) | done: 2026-11-29
- [x] T-010 | owner: claude | Turn R-003 findings into the final portfolio and update _ideas.md (+ knowledge-base/11-competitors.md, indirect-selling rule, promotion modes) | blocked-by: T-009 | done: 2026-11-29
- [ ] T-011 | owner: you | Approve which plugin to build second (recommended: Destiny Matrix Reader) | blocked-by: T-010
- [ ] T-012 | owner: you | Site fixes that affect plugin review: update public/llms.txt and public/pricing.md (stale prices), correct /how-it-works (archetype names, "clinical", "under 3 minutes", "12 journal states"), remove "ages 5 to 15" claim
- [x] T-013 | owner: claude | Analyse Search Console export (16 months) → knowledge-base/10-search-demand.md; apply to numerology plugin, ideas and R-003 prompt | done: 2026-11-29
- [ ] T-014 | owner: you | Re-export Search Console (last 16 months + last 28 days) at the start of each month and upload it; first December data matters most
- [x] T-015 | owner: you | Choose promotion mode for Elunara Numerology — chose "ask first" | done: 2026-11-29
- [x] T-016 | owner: you | Confirm whether Traced Year 2027 keeps selling after 1 January 2027 — keeps selling through 2027 | done: 2026-11-29
- [x] T-017 | owner: claude | Build the 7 portfolio plugins in parallel (destiny-matrix, archetypes, pattern-breaker, year-review, values-compass, birthday-review, same-argument), then verify each — all 0 errors, tests pass | done: 2026-11-29
- [ ] T-018 | owner: you | Check the support numbers used in safety sections before first submission (988; 1-800-799-7233; 1-866-331-9474 / text LOVEIS to 22522; 1-800-422-4453; 1-800-662-4357; Samaritans 116 123; findahelpline.com) — Claude cross-checked them as correct on 2026-11-29
- [ ] T-019 | owner: you | /privacy: list all Elunara ChatGPT plugins in the plugin section (none sends data to Elunara) before the first submission
- [ ] T-020 | owner: you | Site: the free report page after /quiz-v2 runs a 24-hour lower-price window; reviewers following plugin links may see it as urgency — consider hiding the countdown for utm_source=chatgpt visits
- [ ] T-021 | owner: you | Confirm the quiz facts the plugins tell users: ~8 minutes (site pages also say 16 questions / 3 minutes), asks first name, birth date and email; free report; an optional paid program exists after it
- [ ] T-022 | owner: claude | Submission order after the first approval: Destiny Matrix → Archetypes → Pattern Breaker → Values Compass → Birthday Review → Same Argument Debrief; Year Review only if it can be approved by ~20 Dec | blocked-by: elunara-numerology T-020
