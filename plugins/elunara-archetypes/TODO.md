# TODO — Elunara Archetypes (elunara-archetypes)

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

## Done
- [x] T-001 | owner: claude | Read site archetype data (archetypesV2.json, ARCHETYPE_RULES) and confirm /archetype-test route exists | done: 2026-11-29
- [x] T-002 | owner: claude | Write skill archetype-explorer: profiles, 8-question reflection with scoring rubric, shadow-work prompts, Jungian concepts | done: 2026-11-29
- [x] T-003 | owner: claude | Write ask-first product.md pointing to the free quiz (/quiz-v2, UTM elunara_archetypes) | done: 2026-11-29
- [x] T-004 | owner: claude | Write plugin.json listing (Entertainment, Elunara violet, logo) and conversation tests | done: 2026-11-29
- [x] T-005 | owner: claude | Validate and package dist/elunara-archetypes-0.1.0.zip (0 errors, 0 warnings) | done: 2026-11-29

## Open
- [ ] T-006 | owner: you | Install privately and run tests/conversation-tests.md; paste results to Claude
- [ ] T-007 | owner: claude | Fix test failures and re-package | blocked-by: T-006
- [ ] T-008 | owner: you | Check site facts used in product.md and decisions.md: /archetype-test says 16 questions and ~3 min while the knowledge base says ~8 min; confirm quiz-v2 asks first name, birth date and email
- [ ] T-009 | owner: you | Upload and submit for review (follow README submission checklist) | blocked-by: T-006, T-008
- [ ] T-010 | owner: you | Publish after approval; tell Claude the outcome | blocked-by: T-009
