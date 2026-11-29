# Instructions for Claude — Elunara Plugins project

This project builds ChatGPT plugins that are genuinely useful on their own and, where it fits, point people to Elunara Sanctuary products. Read this file first in every session.

## Start of every session
1. Read `STATUS.md` (generated dashboard) to see open tasks and research.
2. Read `knowledge-base/README.md` before any build or submission work. The knowledge base is the source of truth for OpenAI rules, limits and Elunara facts.
3. For a plugin, read `plugins/<plugin>/README.md` and `plugins/<plugin>/TODO.md`.

## The one sync mechanism
All work is tracked in TODO files. `STATUS.md` is generated from them — never edit it by hand.

- Task files: `TODO.md` (project level) and `plugins/<plugin>/TODO.md`.
- Task line format (exact, one line each):
  `- [ ] T-012 | owner: claude | Short task description`
  `- [x] T-012 | owner: claude | Short task description | done: 2026-11-29`
  - owner is `claude`, `you` (the human owner) or `research`.
  - Optional `| blocked-by: T-003, R-002` before `| done:`.
  - IDs are unique per file and never reused. Add new tasks with the next number.
- When you finish a task: tick it, add `| done: YYYY-MM-DD`, add a line to the plugin's `CHANGELOG.md` if the package changed, then run `python3 tools/sync_status.py`.
- When the human reports finishing a task, tick it the same way.
- Never mark a task done unless it is verified (file exists, validator passes, human confirmed).

## Research tasks
Claude cannot browse most sites from the cloud container, and some research needs a logged-in browser. Research runs in a separate, non-code AI session.

1. Create `research/R-NNN-short-name/` from `research/_templates/`.
2. Fill `README.md` (status, why, which tasks it unblocks) and `prompt.md` (system prompt with exactly what to research and the output structure).
3. Add a task `owner: research` that points to the R-number in the relevant TODO.
4. The human runs the prompt elsewhere and saves the answer as `findings.md` in that folder.
5. Claude reads `findings.md`, moves durable facts into `knowledge-base/` (with source URL and date), sets the research `Status: done`, ticks the task, runs sync.

## Build rules
- Plugin source lives in `plugins/<plugin>/source/`. Never edit `baseline-*` or `history/`.
- Before packaging: `python3 tools/validate_plugin.py plugins/<plugin>/source` must pass with zero errors.
- Package: `python3 tools/package_plugin.py plugins/<plugin>` writes `dist/<name>-<version>.zip`.
- Keep the plugin `name` identical across versions. Bump `version` on every upload.
- Keep `plugin.json` and `.codex-plugin/plugin.json` listing fields identical (validator checks).

## Hard limits (summary — details in knowledge-base/02-rules-and-limits.md)
- No prices, discounts, trials or promotions anywhere in the plugin.
- No links to checkout pages (`/start`, cart, payment). Link only to informational product pages.
- Plugins may only conduct commerce for physical goods, and digital selling is banned "directly or indirectly (for example, through freemium upsells)". Elunara plugins never pitch unasked: they use the "ask first" mode (one yes/no permission question after a complete answer; describe and link only after yes or a direct question).
- Not "primarily an advertising vehicle": the free experience must be complete and useful without buying.
- Suitable for ages 13–17. Never point a known minor to an 18+ purchase.
- Collect the minimum data. Month + day for Personal Year; birth year only when the user asks for a feature that needs it.
- No unverifiable claims (ratings, user counts, "accurate"), no guarantees, no manufactured urgency.

## Writing style
Follow CRM Magnetics output style: direct, concise, simple words, most important first.
