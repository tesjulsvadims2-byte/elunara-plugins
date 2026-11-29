# TODO — Elunara Destiny Matrix (elunara-destiny-matrix)

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

## Done
- [x] T-001 | owner: claude | Port the site's Matrix of Destiny method (services/matrixCalculator.ts) to scripts/matrix.py and verify it against the TS code over 47,847 dates | done: 2026-11-29
- [x] T-002 | owner: claude | Write tests/test_matrix.py (site repo examples, golden values, full 1900–2100 sweep, invalid dates) | done: 2026-11-29
- [x] T-003 | owner: claude | Write skill destiny-matrix-reader: SKILL.md, calculation, positions, arcana, formats, ask-first product reference | done: 2026-11-29
- [x] T-004 | owner: claude | Write plugin.json listing, review prompts and conversation tests | done: 2026-11-29
- [x] T-005 | owner: claude | Validate and package dist/elunara-destiny-matrix-0.1.0.zip (0 errors, 0 warnings) | done: 2026-11-29

## Open
- [ ] T-006 | owner: you | Check the listing text, the free-quiz description in product.md and that /destiny-matrix-calculator and /quiz-v2 are live and free of prices, ratings and user counts
- [ ] T-007 | owner: you | Install privately and run tests/conversation-tests.md; paste results to Claude
- [ ] T-008 | owner: claude | Fix test failures and re-package (bump to 0.1.1) | blocked-by: T-007
- [ ] T-009 | owner: you | Upload and submit for review (follow README submission checklist) | blocked-by: elunara-numerology T-010, T-007, T-006
- [ ] T-010 | owner: you | Publish after approval; tell Claude the outcome | blocked-by: T-009
- [ ] T-011 | owner: claude | After publish: update README status, log lessons | blocked-by: T-010
