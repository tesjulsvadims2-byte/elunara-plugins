# Lessons learned

Newest first. Format: date — what happened — what we do now.

- **2026-11-29 — The plugin ID wasn't in the Platform account.** `plugins_6b0c14fa39148191b344de8bbab79005` was created in ChatGPT's Plugin Creator (USER scope, PRIVATE). The Platform dashboard for tesjulsvadims2@gmail.com showed no plugins. → Before any update, confirm which account owns a plugin. Keep all Elunara plugins in one verified account and record the account + plugin ID in each plugin README.
- **2026-11-29 — Version 0.2.0 set `commerce: true` for a digital product.** Plugin commerce is physical-goods only. → Elunara plugins never declare commerce; they inform and link to an info page.
- **2026-11-29 — 0.2.0 listing mentioned "paid bundle" and "current price".** Listings may not advertise pricing or promotions. → Validator blocks price/discount words.
- **2026-11-29 — 0.2.0 never named the product (Traced Year) and used bronze branding.** Users wouldn't connect the plugin to the site. → Use real product names and Elunara violet.
- **2026-11-29 — Live conversation tests were never run on 0.2.0.** → Every version needs `tests/conversation-tests.md` run in ChatGPT before submission.
- **2026-11-29 — Cloud Claude sessions can't reach developers.openai.com or elunarasanctuary.com.** → Use research prompts in a browser-capable AI session (`research/`).
