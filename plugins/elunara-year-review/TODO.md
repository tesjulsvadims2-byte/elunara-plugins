# TODO — Elunara Year Review (elunara-year-review)

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

## Done
- [x] T-001 | owner: claude | Write skill: quick/deep review, life audit, one-goal plan, check-ins, word of the year, mid-year and birthday reviews | done: 2026-11-29
- [x] T-002 | owner: claude | Optional numerology layer: copy calculate.py from Elunara Numerology, add handover() | done: 2026-11-29
- [x] T-003 | owner: claude | Arithmetic tests incl. website and site-repo examples and the 2026 to 2027 handover | done: 2026-11-29
- [x] T-004 | owner: claude | Ask-first Traced Year rule (product.md), safety, privacy and teen sections | done: 2026-11-29
- [x] T-005 | owner: claude | Manifest and listing (Productivity, violet, Elunara logo), conversation tests | done: 2026-11-29
- [x] T-006 | owner: claude | Validate and package dist/elunara-year-review-0.1.0.zip (0 errors, 0 warnings) | done: 2026-11-29

## Open
- [ ] T-007 | owner: you | Decide the subtitle: keep "Close 2026, set one 2027 goal" (seasonal) or use evergreen "Year review and one clear goal"
- [ ] T-008 | owner: you | Install 0.1.0 privately and run tests/conversation-tests.md; paste results to Claude
- [ ] T-009 | owner: claude | Fix test failures and re-package (bump version) | blocked-by: T-008
- [ ] T-010 | owner: you | Add this plugin to the /privacy plugin section on elunarasanctuary.com (same text as Elunara Numerology)
- [ ] T-011 | owner: you | Upload ZIP at platform.openai.com/plugins, fix automated findings, submit for review (README checklist); aim for approval by ~20 Dec | blocked-by: T-008, T-009, T-010
- [ ] T-012 | owner: you | Publish after approval; tell Claude the outcome | blocked-by: T-011
- [ ] T-013 | owner: claude | After publish: update README status, log lessons | blocked-by: T-012
- [ ] T-014 | owner: claude | Before Nov 2027: refresh years in listing (subtitle, prompts), switch product facts to Traced Year 2028 if it exists, else switch to promotion mode B | blocked-by: T-012
