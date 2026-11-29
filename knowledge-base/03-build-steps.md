# Build steps: idea → package

## 1. Pick the plugin idea
Pass all four before building:
- [ ] **Standalone value:** a user would install it even if Elunara sold nothing.
- [ ] **Product fit:** there is an Elunara product a satisfied user would naturally want next (see `06-elunara-facts.md`).
- [ ] **Skills-only works:** no live data needed.
- [ ] **Teen-safe:** fine for ages 13–17.

Add the idea to `plugins/_ideas.md` first. Create a plugin folder only once it's chosen.

## 2. Create the plugin folder
```
cp -r templates/skills-only-plugin plugins/<plugin-slug>/source
```
Then create `plugins/<plugin-slug>/README.md`, `TODO.md`, `CHANGELOG.md`, `decisions.md` (copy structure from `plugins/elunara-numerology/`).

## 3. Write the manifest
- `name`: permanent slug. Choose carefully — it can never change.
- Listing fields: see limits in `02-rules-and-limits.md`. Write the subtitle and display name first (30 chars each).
- Category: Entertainment for numerology/self-discovery.
- Four URLs: website (informational product page), support, privacy, terms.
- `publication.countries: []` unless there's a reason to restrict.
- Brand color: Elunara violet `#7E40E7`.

## 4. Write the skill(s)
- `description` = discovery. List the questions users actually ask ("Use when the user asks for their Life Path number, Personal Year…").
- Body: answer first, show working, keep it short by default, one optional follow-up.
- Put long tables and methods in `references/`. Keep `SKILL.md` focused on behavior.
- Add a product-mention section that follows `05-promotion-playbook.md` exactly.
- Add safety: no predictions, no guarantees, no medical/legal/financial decisions.

## 5. Add deterministic scripts (if math is involved)
- `scripts/calculate.py`, pure Python, no network, no imports beyond the standard library.
- Tests in `plugins/<slug>/tests/` that match the website's own examples.

## 6. Assets
- Square logo (SVG preferred, or PNG 512–1024 px, well under 5 MiB). Use Elunara brand marks only.

## 7. Validate and package
```
python3 tools/validate_plugin.py plugins/<slug>/source
python3 tools/package_plugin.py plugins/<slug>
```
Zero errors required. Warnings must be read and either fixed or noted in `decisions.md`.

## 8. Test in ChatGPT before submitting
- Install privately via Plugin Creator (chatgpt.com) or the Platform upload, then run every prompt in `plugins/<slug>/tests/conversation-tests.md`.
- Record pass/fail in that file. Fix and re-run until all pass.
- OpenAI recommends running Plugin Creator's **prepare-plugin-submission** skill before uploading.
