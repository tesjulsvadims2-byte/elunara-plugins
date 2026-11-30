# TODO — Elunara Numerology (elunara-2027-companion)

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

## Done
- [x] T-001 | owner: claude | Analyse 0.2.0 package and list gaps | done: 2026-11-29
- [x] T-002 | owner: research | Rules, dashboard and website audit (R-000) | done: 2026-11-29
- [x] T-003 | owner: claude | Rewrite skill for 0.3.0: Life Path, Birth Day, Personal Day, 2027 card, close-2026 reflection, goal tables | done: 2026-11-29
- [x] T-004 | owner: claude | Remove commerce flag and all price/paid wording from listing; link only to info page | done: 2026-11-29
- [x] T-005 | owner: claude | Rename to "Elunara Numerology", category Entertainment, Elunara violet, name Traced Year | done: 2026-11-29
- [x] T-006 | owner: claude | Extend calculate.py and add arithmetic tests (website + sample PDF examples, full date sweep) | done: 2026-11-29
- [x] T-007 | owner: claude | Placeholder violet tree icon (SVG, 512×512) | done: 2026-11-29
- [x] T-008 | owner: claude | Validate and package dist/elunara-2027-companion-0.3.0.zip (0 errors) | done: 2026-11-29
- [x] T-017 | owner: claude | Draft website and policy text for 0.3.0 (website-drafts.md) | done: 2026-11-29

## Open
- [x] T-009 | owner: you | Find which account owns plugin ID plugins_6b0c14fa39148191b344de8bbab79005 (open chatgpt.com/plugins/plugins_6b0c14fa39148191b344de8bbab79005 signed in) and tell Claude — it is a private draft made with Plugin Creator in ChatGPT, never submitted on the Platform | done: 2026-11-30
- [x] T-010 | owner: you | Verify developer identity at platform.openai.com → Settings → Organization → General (Individual unless Elunara Inc. is a registered company with documents) — verified as Individual | done: 2026-11-30
- [x] T-011 | owner: you | Decide: update existing plugin or first submission, based on T-009 — first submission on the Platform | blocked-by: T-009 | done: 2026-11-30
- [x] T-012 | owner: you | Send the real Elunara tree logo (square SVG, or PNG ≥512 px) — found in site repo public/brand/logo_14_main.svg | done: 2026-11-29
- [x] T-013 | owner: claude | Swap in the real logo (tree mark, no wordmark) and re-package | blocked-by: T-012 | done: 2026-11-29
- [ ] T-014 | owner: you | Install 0.3.0 privately and run tests/conversation-tests.md; paste results to Claude
- [ ] T-015 | owner: claude | Fix any test failures, bump to 0.3.1, re-package | blocked-by: T-014
- [ ] T-016 | owner: you | Publish website-drafts.md changes: /privacy plugin section + retention, /terms entity + age + planner/plugin, companion section on /2027-planner
- [ ] T-018 | owner: you | Remove the "$10,000–$100,000+" line and unsourced "4.9/5", "50,000+", "uncomfortably accurate" claims from linked pages
- [ ] T-019 | owner: you | Upload ZIP at platform.openai.com/plugins, fix automated findings, submit for review (follow README submission checklist) | blocked-by: T-010, T-011, T-014, T-016
- [ ] T-020 | owner: you | Publish after approval; tell Claude the outcome | blocked-by: T-019
- [ ] T-021 | owner: research | Run R-001 market and competitor scan
- [ ] T-022 | owner: research | Run R-002 open rule questions
- [ ] T-023 | owner: claude | Apply R-001/R-002 findings to listing, skill and knowledge base | blocked-by: T-021, T-022
- [ ] T-024 | owner: claude | After publish: update README status, log lessons, plan 0.4.0 | blocked-by: T-020
- [x] T-025 | owner: claude | Apply "ask first" promotion mode to skill, product.md and tests; re-package | blocked-by: project T-015 | done: 2026-11-29
