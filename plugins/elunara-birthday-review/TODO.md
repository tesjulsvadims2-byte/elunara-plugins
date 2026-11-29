# TODO — Elunara Birthday Review (elunara-birthday-review)

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

## Done
- [x] T-001 | owner: claude | Write skill: quick/deep look-back, year in a sentence, birthday plan, quarterly mode, opt-in numerology, safety, privacy | done: 2026-11-29
- [x] T-002 | owner: claude | Copy calculate.py from Elunara Numerology and add birthday check-in, plan-start, quarter and cusp helpers | done: 2026-11-29
- [x] T-003 | owner: claude | Add tests/test_calculate.py (website examples, 18 July check-ins, 29 Feb, month-end clamping, quarters, cusp) | done: 2026-11-29
- [x] T-004 | owner: claude | Ask-first Traced Year rule (product.md), listing, review prompts and conversation tests | done: 2026-11-29
- [x] T-005 | owner: claude | Validate and package dist/elunara-birthday-review-0.1.0.zip (0 errors, 0 warnings) | done: 2026-11-29

## Open
- [ ] T-006 | owner: you | Install privately and run tests/conversation-tests.md; paste results to Claude
- [ ] T-007 | owner: claude | Fix test failures and re-package | blocked-by: T-006
- [ ] T-008 | owner: you | Decide whether Traced Year stays the ask-first target, or switch to the free quiz or a 2028 product once 2027 birthdays no longer overlap
- [ ] T-009 | owner: you | Upload and submit for review (follow README submission checklist) | blocked-by: T-006, T-007, project developer identity verification
- [ ] T-010 | owner: you | Publish after approval; tell Claude the outcome | blocked-by: T-009
