# TODO — Project

Format: `- [ ] T-NNN | owner: you|claude|research | task | blocked-by: … | done: YYYY-MM-DD`
After any change run `python3 tools/sync_status.py`.

- [x] T-001 | owner: claude | Set up project: knowledge base, research system, tools, template, sync mechanism | done: 2026-11-29
- [x] T-002 | owner: you | Create a private GitHub repo (e.g. elunara-plugins) and send Claude its name — this cloud container is temporary | done: 2026-11-29
- [x] T-003 | owner: claude | Push the project to tesjulsvadims2-byte/elunara-plugins | blocked-by: T-002 | done: 2026-11-29
- [ ] T-004 | owner: you | Fix UTM stripping on elunarasanctuary.com: keep or capture utm_* before the URL is cleaned, and carry them to /2027-planner/start
- [ ] T-005 | owner: you | Use one OpenAI account for all Elunara plugins; record it in knowledge-base/04-submission-steps.md (tell Claude)
- [ ] T-006 | owner: claude | Pick and scope the next plugin from plugins/_ideas.md after the first approval | blocked-by: elunara-numerology T-020
