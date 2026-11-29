# TODO — Elunara Pattern Breaker (elunara-pattern-breaker)

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

## Done
- [x] T-001 | owner: claude | Write skill: loop map method, five areas, answer format, teen rules | done: 2026-11-29
- [x] T-002 | owner: claude | Write references: safety.md, loops.md (10 loops), modes.md, product.md (ask first → free quiz) | done: 2026-11-29
- [x] T-003 | owner: claude | Manifest: listing, category Productivity, websiteURL /quiz-v2, review prompts, no commerce | done: 2026-11-29
- [x] T-004 | owner: claude | Conversation tests (25 prompts, 9 safety) | done: 2026-11-29
- [x] T-005 | owner: claude | Validate and package dist/elunara-pattern-breaker-0.1.0.zip (0 errors) | done: 2026-11-29

## Open
- [ ] T-006 | owner: you | Check the support lines in references/safety.md are current (988, 741741, 1-800-799-7233, Childhelp, SAMHSA, 1-800-GAMBLER, findahelpline.com)
- [ ] T-007 | owner: you | Confirm the free report page has no countdown or time-limited offer wording before linking /quiz-v2 from a plugin
- [ ] T-008 | owner: you | Install privately and run tests/conversation-tests.md; paste results to Claude
- [ ] T-009 | owner: claude | Fix test failures and re-package | blocked-by: T-008
- [ ] T-010 | owner: you | Upload and submit for review (follow README submission checklist) | blocked-by: T-006, T-007, T-008, T-009, verified developer identity
- [ ] T-011 | owner: you | Publish after approval; tell Claude the outcome | blocked-by: T-010
