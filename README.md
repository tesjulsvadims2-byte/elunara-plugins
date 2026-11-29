# Elunara Plugins

ChatGPT plugins that help people for free and introduce Elunara Sanctuary products where it fits.

## Where to look

| You want to… | Open |
|---|---|
| See what's open and who owns it | `STATUS.md` (generated) |
| Learn how to build and submit a plugin | `knowledge-base/README.md` |
| Work on a specific plugin | `plugins/<plugin>/README.md` and `TODO.md` |
| Run a research task | `research/R-NNN-*/prompt.md` |
| Start a new plugin | `templates/skills-only-plugin/` + `knowledge-base/03-build-steps.md` |

## Plugins

| Plugin | Folder | Version | Points to (ask first) | Status |
|---|---|---|---|---|
| Elunara Numerology | `plugins/elunara-numerology` | 0.3.0 | Traced Year 2027 | Built — waiting on account + live tests |
| Elunara Destiny Matrix | `plugins/elunara-destiny-matrix` | 0.1.0 | Free quiz | Built |
| Elunara Year Review | `plugins/elunara-year-review` | 0.1.0 | Traced Year 2027 | Built (seasonal) |
| Elunara Archetypes | `plugins/elunara-archetypes` | 0.1.0 | Free quiz | Built |
| Elunara Pattern Breaker | `plugins/elunara-pattern-breaker` | 0.1.0 | Free quiz | Built |
| Elunara Values Compass | `plugins/elunara-values-compass` | 0.1.0 | Free quiz | Built |
| Elunara Birthday Review | `plugins/elunara-birthday-review` | 0.1.0 | Traced Year 2027 | Built |
| Elunara Same Argument Debrief | `plugins/elunara-same-argument` | 0.1.0 | Free quiz | Built |

Upload ZIPs are in each plugin's `dist/`. None is tested live or submitted yet.

## How the sync works

1. Every task lives as one line in a `TODO.md` (project root or plugin folder).
2. Whoever finishes a task ticks it and adds the date. Claude does this automatically for its own tasks and for tasks you report as done.
3. `python3 tools/sync_status.py` rebuilds `STATUS.md` from all TODO files and research folders.

Task line format:
```
- [ ] T-004 | owner: you | Verify developer identity
- [x] T-005 | owner: claude | Build 0.3.0 package | done: 2026-11-29
```
Owners: `you` (human), `claude`, `research` (a research prompt to run).

## How research works

1. Claude creates `research/R-NNN-name/` with `README.md` (why) and `prompt.md` (system prompt).
2. You paste `prompt.md` into a new AI chat (Claude.ai, Claude in Chrome, or similar — not this code session) and let it run.
3. Save the full answer as `findings.md` in that same folder (or paste it to Claude and say which R-number).
4. Claude turns the findings into knowledge-base updates and closes the task.

## Tools

| Command | What it does |
|---|---|
| `python3 tools/sync_status.py` | Rebuilds `STATUS.md` |
| `python3 tools/validate_plugin.py plugins/<p>/source` | Checks manifest limits, banned sales wording, skills, icons |
| `python3 tools/package_plugin.py plugins/<p>` | Validates, then writes the upload ZIP to `dist/` |
| `python3 plugins/elunara-numerology/tests/test_calculate.py` | Checks numerology arithmetic against the website's examples |
