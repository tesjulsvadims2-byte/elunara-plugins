# Rules and limits

Checked 2026-11-29 (research R-000). Sources in `sources.md`. Where two limits exist, the **final submission** limit is the one that counts and the one listed here.

## 1. Manifest fields

| Field | Required | Limit |
|---|---|---|
| `name` | Yes | ≤64, ASCII letters/digits/`_`/`-`, starts with letter or digit. **Must not change between versions.** |
| `version` | Yes | Semver. Must differ from the published version on every upload. |
| `description` | Yes | ≤1,024 |
| `author.name` / `author.email` / `author.url` | name yes | ≤120 / ≤320 / HTTPS ≤2,048 |
| `homepage` | No | HTTPS ≤2,048 |
| `keywords` | No | ≤25 |
| `interface.displayName` | Yes | **≤30** |
| `interface.shortDescription` (subtitle) | Yes | **≤30** |
| `interface.longDescription` | Yes | ≤4,000, line breaks OK |
| `interface.developerName` | Yes | ≤80. Overwritten by the verified identity. |
| `interface.category` | Yes | One of 13 (below). Omit → Other. |
| `interface.capabilities` | Codex | ≤20 entries, ≤120 chars each |
| `interface.websiteURL`, `supportURL`, `privacyPolicyURL`, `termsOfServiceURL` | All four required for MCP review; recommended always | HTTPS ≤1,024 |
| `interface.defaultPrompt` | No | ≤3, unique, one line, **≤128** each, no `@mentions` |
| `interface.brandColor` | No | `#RRGGBB`, contrast ≥2:1 vs white |
| `interface.brandColorDark` | No | contrast ≥2:1 vs `#212121` |
| `interface.logo`, `composerIcon` | Yes | Relative `./` path, square image inside the ZIP |
| `publication.countries` | No | Uppercase allowlist. `[]` = no restriction. |
| `publication.translations` | No | Locale keys; don't yet change the directory text |

**Categories (13):** Productivity, Creativity, Developer Tools, Business & Operations, Data & Analytics, Communication, Education & Research, Security, Finance, Healthcare, Travel, Entertainment, Other. No spiritual/wellbeing category. **Use Entertainment** for numerology (matches Elunara Terms: "entertainment and self-discovery").

## 2. Assets
- `.png .jpg .jpeg .webp .svg`; square; 48×48 to 4,096×4,096; ≤5 MiB.
- SVG: square numeric width/height or square viewBox ≥48, no units/percent.
- Dark variants optional (`logoDark`, `composerIconDark`).

## 3. Skills
- Folder directly under `skills/`, not starting with `.`; holds `SKILL.md`.
- Frontmatter `name` (unique) and `description` (≤1,024).
- `plugin-name:skill-name` ≤64.
- Files directly under `skills/` and symlinks are ignored.
- `references/`, `assets/`, `scripts/` allowed. Scripts only for deterministic computation.
- No published max skill count or skill size (size limit appears in the error if hit).

## 4. Archive
ZIP ≤100 MB, entry ≤100 MiB, ≤5,000 entries, ≤512 MiB extracted, paths ≤20 segments. No lifecycle hooks or `apps`/`.app.json` files.

## 5. Commerce and promotion — the rules that shape everything

| Rule | Wording (verbatim) | What it means for us |
|---|---|---|
| Physical goods only | "Currently, plugins may conduct commerce only for physical goods." | The plugin never sells Elunara's digital products. It informs and links. |
| **No indirect digital selling** (found 2026-11-29, R-003) | "Selling digital products or services—including subscriptions, digital content, tokens, or credits—is not allowed, whether offered directly or indirectly (for example, through freemium upsells)." (guidelines §5.1; also app-submission-guidelines) | A free plugin whose job is to funnel users into a paid digital product can be read as an indirect upsell. **Biggest risk to our whole model.** See `05-promotion-playbook.md` promotion modes. |
| No checkout links | "Plugins may not: Link directly to a checkout or other transactional page." | Link to `/2027-planner`, never `/2027-planner/start`. |
| No pricing in listing | "Do not advertise pricing, subscriptions, free trials, discounts, or promotions." | No `$`, `%`, "off", "sale", "free trial", "discount" in listing or skill offer text. |
| No plan promotion | "must not display subscription plans, initiate new subscriptions, or promote upgrades." | No "upgrade to premium" language. |
| No ads | "must not serve advertisements and must not exist primarily as an advertising vehicle." | Free value must be complete. One product mention per chat, when relevant. |
| No demos | "Trial or demo plugins will not be accepted." | Never gate answers to push a purchase. |
| No unverifiable claims | Guideline 1.3 | No ratings, user counts, "accurate", testimonials. |
| Usage policy | "don't allow our services to be used to manipulate or deceive people" / "exploit people's vulnerabilities" | No fear, loss framing, countdown pressure. |

Other rules found in R-003:
- "Do not engage in misleading or copycat designs, impersonation, spam, or static frames with no meaningful interaction." → many near-identical plugins from one publisher is a risk.
- "Plugin names and descriptions must be clear, accurate, and straightforward." Don't append "MCP", "MCP Server" or "Plugin" to a name.
- "Previously approved plugins may be removed for policy violations or failure to respond promptly to our communications." → watch the developer email.
- Plugins should "meaningfully help common user intents beyond built-in capabilities" (§1.1).
- Model Spec: the assistant should "refrain from … providing diagnoses, or recommending specific treatments"; on financial matters "equip the user with information without providing definitive advice".

Not found in the docs: a promotion frequency limit, required disclosure wording, explicit rules on urgency/upsell. We set our own stricter rule (see `05-promotion-playbook.md`).

## 6. Data and audience
- Minimum data only (4.2a). No "just in case" fields.
- Never collect: payment card data, health data (PHI), government IDs, credentials.
- Birth dates are not restricted, but ask only for what the requested feature needs.
- Privacy policy required; user data types the plugin handles must be disclosed. Publish retention and honor deletion.
- Suitable for ages 13–17; not targeted at under-13.

## 7. Numerology / spiritual content
No rule mentions astrology, numerology, tarot or spirituality (checked 2026-11-29). Related rules that apply: accurate, relevant results (1.2a); no unverifiable claims; no licensed advice (medical, legal, financial, insurance).

## 8. Review and rejection
No public rubric or timeline. Named rejection reasons: MCP connection failure, test cases with wrong results or irrelevant/personal output, user data not in privacy policy, wrong tool annotations. Other triggers: unverified identity, no support contact, commerce violations, ads, demos, unofficial connectors. Appeal by replying to the rejection email. Don't ask support to speed up review.

## 9. Error codes that most often bite
`submission_display_name_too_long`, `plugin_short_description_too_long`, `plugin_long_description_too_long`, `plugin_category_empty`, `plugin_default_prompt_too_many`, `plugin_default_prompt_duplicate`, `plugin_version_unchanged`, `plugin_name_mismatch`, `skill_description_too_long`, `skill_identity_too_long`, `skill_file_ignored`, `image_file_too_large`, `raster_image_not_square`, `archive_too_large`. Full list: developers.openai.com/plugins/deploy/submission-errors. `tools/validate_plugin.py` checks all of these locally.
