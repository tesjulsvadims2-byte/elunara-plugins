# Elunara plugin rebuild — research findings

Nov 29, 2026 · @Vadim

Read-only research for rebuilding and resubmitting the "Elunara Numerology & 2027" plugin (ID `plugins_6b0c14fa39148191b344de8bbab79005`). Two findings block submission as things stand: the plugin does not exist in the signed-in OpenAI account, and OpenAI currently allows plugin commerce only for physical goods.

## Summary

- **The plugin is not in the signed-in account.** `platform.openai.com/plugins` shows the empty "Submit a plugin" state, and `/plugins/plugins_6b0c14fa39148191b344de8bbab79005` returns "Page not found." The account is `tesjulsvadims2@gmail.com`, organization "Personal", one project. There is no draft, version, review feedback or analytics to report.
- **Neither developer identity is verified.** Organization settings shows Individual and Business both with an unused "Start" button. OpenAI states that publishing under an unverified name "will result in rejection."
- **Selling the $17 PDF bundle through the plugin is not currently allowed.** The plugin guidelines say "Currently, plugins may conduct commerce only for physical goods," and digital products are excluded.
- **The listing copy cannot carry the price or the 43% discount.** The guidelines say "Do not advertise pricing, subscriptions, free trials, discounts, or promotions," and "Plugins may not: Link directly to a checkout or other transactional page."
- **The free calculator works and shows its arithmetic**, including master numbers (7/18 → 9; 2/7 → 11/2; 11/20 → 33/6). Nothing on any Elunara page mentions ChatGPT, a plugin or an AI companion, and the privacy policy does not cover one.

## Part A — OpenAI plugin rules

All pages checked 29 November 2026, 15:20–15:45 UTC. The docs site serves clean markdown when `.md` is appended to a path; those versions were used where the HTML was truncated.

### Manifest fields

Listing fields live under `extensions.com.openai.interface` for Agent Plugins, or at root `interface` for Codex. Two limits exist for several fields: a looser one at package validation, a tighter one at final directory submission. The tighter one is what ships.

| Field | Required | Limit / allowed values |
| --- | --- | --- |
| `name` | Yes | 64 chars max. Must start with an ASCII letter or digit; only ASCII letters, digits, `_`, `-` |
| `version` | Yes for Codex; needed for submission | Semantic version (e.g. `1.0.0`), 64 chars max |
| `description` | Yes for Codex | 1,024 chars max |
| `author.name` | Yes for Codex | 120 chars max |
| `author.email` | Optional | 320 chars max |
| `author.url` | Optional | HTTPS, 2,048 chars max |
| `homepage` | Optional | HTTPS, 2,048 chars max |
| `keywords` | Optional | At most 25 for public distribution |
| `interface.displayName` | Yes | **30 chars** final (80 at package validation) |
| `interface.shortDescription` | Yes | **30 chars** final (240 at package validation). Called "subtitle" in errors |
| `interface.longDescription` | Yes | 4,000 chars. Line breaks allowed |
| `interface.developerName` | Yes | **80 chars** final (120 at package validation). Set from the verified identity |
| `interface.category` | Yes | One of the 13 values below; omit to use `Other` |
| `interface.capabilities` | Yes for Codex | At most 20 entries, 120 chars each, one line. `[]` if none |
| `interface.websiteURL` / `supportURL` / `privacyPolicyURL` / `termsOfServiceURL` | All four required for MCP review | HTTPS, **1,024 chars** final (2,048 at package validation) |
| `interface.defaultPrompt` | Optional | Up to 3, unique, one line, **128 chars** each final (512 at package validation). No MCP `@mentions` |
| `interface.brandColor` | Optional | Six-digit hex (e.g. `#1ABCFE`), ≥ 2:1 contrast against white |
| `interface.brandColorDark` | Optional | ≥ 2:1 contrast against `#212121`. Derived if omitted |
| `interface.logo` | Yes | Relative `./` path to a square image |
| `interface.composerIcon` | Yes for Codex | Relative `./` path to a square image |
| `interface.logoDark` / `composerIconDark` | Optional | Dark variants |
| `extensions.com.openai.onboardingSkill` | Optional | Path to an included `SKILL.md`, e.g. `./skills/get-started/SKILL.md` |
| `publication.countries` | Optional | Uppercase country-code allowlist (`US`, `GB`). Omit keeps targeting; `[]` removes it |
| `publication.translations` | Optional | Locale keys (`fr-FR`, `ja-JP`); subtitle 30 chars, description 4,000 |

If `extensions.com.openai` is present in `plugin.json`, settings in `.codex-plugin/plugin.json` are **ignored, not merged**. ZIPs containing lifecycle hooks or app references (`apps` / `.app.json`) cannot currently be submitted. Sources: [Package your plugin](https://developers.openai.com/plugins/build/plugins), [Upload and submit](https://developers.openai.com/plugins/deploy/submission), [Submission errors](https://developers.openai.com/plugins/deploy/submission-errors).

### The 13 categories

In the order the error reference lists them: Productivity · Creativity · Developer Tools · Business & Operations · Data & Analytics · Communication · Education & Research · Security · Finance · Healthcare · Travel · Entertainment · Other. ([Submission errors](https://developers.openai.com/plugins/deploy/submission-errors), `plugin_category_unknown`)

There is no category for astrology, numerology, spirituality or wellbeing. Entertainment and Other are the closest fits.

### Icons and logos

Formats `.png`, `.jpg`, `.jpeg`, `.webp`, `.svg`. "Image must not exceed 5 MiB." "Image must be square." "Image dimensions must be at least 48×48 pixels." "Image dimensions must not exceed 4,096×4,096 pixels." SVGs need square numeric `width`/`height` or a square `viewBox` of at least 48×48, with no units or percentages. Dark mode is optional, through `logoDark` and `composerIconDark` plus `brandColorDark`. Every referenced file must be inside the ZIP. ([Submission errors](https://developers.openai.com/plugins/deploy/submission-errors))

### Skills

Each skill is a directory under `skills/` holding a `SKILL.md`: YAML frontmatter with `name` and `description`, then Markdown instructions.

- `description` must be 1,024 characters or fewer.
- The combined `plugin-name:skill-name` must be 64 characters or fewer.
- Each skill `name` must be unique within the plugin.
- Skill directories must be an immediate child of `skills/` and must not begin with `.`.
- Files placed directly under `skills/` are ignored, not imported as skills. Symlinks there are ignored too.
- Each compressed skill bundle has an MiB limit "reported in the error" — **no fixed number is published**.
- **No maximum number of skills is published.**
- Reference files and scripts are allowed: `references/` for policies, schemas, examples; `assets/` for templates; `scripts/` for "deterministic computation or file processing." The docs add: "Do not add a script when instructions and existing tools can complete the task reliably." No rule bans `.py`, and no rule covers what a script may do or whether it may make network requests.
- Optional `skills/<skill>/agents/openai.yaml` declares `interface` (display\_name, short\_description, icons, brand\_color, default\_prompt) and `dependencies.tools`.

Archive limits: ZIP 100 MB or less; single entry 100 MiB; 5,000 entries; 512 MiB extracted; paths at most 20 segments. Sources: [Build skills](https://developers.openai.com/plugins/build/skills), [Skills concept](https://developers.openai.com/plugins/concepts/skills), [Submission errors](https://developers.openai.com/plugins/deploy/submission-errors).

### Commerce and promotion

These are the rules that matter most for a paid digital product. All from [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) section 5 unless noted.

| Rule | Exact wording |
| --- | --- |
| Physical goods only | "Currently, plugins may conduct commerce only for physical goods." Digital products and services, subscriptions, tokens and credits are excluded |
| No checkout links | "Plugins may not: Link directly to a checkout or other transactional page." |
| No plan promotion | "Plugins must not display subscription plans, initiate new subscriptions, or promote upgrades." |
| No pricing in the description | "Do not advertise pricing, subscriptions, free trials, discounts, or promotions." (section 1.3) |
| No ads | "Plugins must not serve advertisements and must not exist primarily as an advertising vehicle." (5.4) |
| External checkout | "Plugins should use external checkout, directing users to complete purchases on your own domain." (5.3) |
| Off-platform promos | "Temporary discounts and promotional offers on other platforms are permitted." |
| No demos | "Trial or demo plugins will not be accepted." (1.2b) |
| No thin wrappers | "We cannot approve plugins that primarily function as unofficial connectors to third-party services." (3.5b) |

**No rule sets a promotion frequency limit, requires a commercial disclosure, or names countdown timers, urgency language or upselling.** The nearest general rule is in the [usage policies](https://openai.com/policies/usage-policies/) (effective 20 November 2026): "we don't allow our services to be used to manipulate or deceive people" and "to exploit people's vulnerabilities."

The [Checkout API reference](https://developers.openai.com/plugins/build/monetization) does say external checkout is "the recommended and generally available approach," while [Build a plugin (commerce)](https://developers.openai.com/commerce/guides/build-a-plugin) says to design checkouts "so customers can complete a purchase or booking without leaving the conversation." Both are current OpenAI docs and they pull in opposite directions.

### Review criteria and rejection reasons

There is no published rubric. The [app review page](https://developers.openai.com/plugins/deploy/app-review) says: "We may perform automated scans or manual reviews to understand how your plugin works and whether it may conflict with our policies." It lists four rejection headings:

1. "We're unable to connect to your MCP server using the MCP URL and/or test credentials we were given." No MFA, no SMS or email codes, credentials must work outside internal networks and must not have expired.
2. "One or more of your test cases did not produce correct results." Output must match; UI must load; the tool "does not offer extraneous information that is irrelevant to the request, including personal identifiers"; tests must pass on ChatGPT and Codex.
3. "Your plugin returns user-related data types that are not disclosed in your privacy policy."
4. "Tool hint annotations do not appear to match the tool's behavior." `readOnlyHint`, `destructive`, `openWorldHint` must be accurate; justifications "don't override the annotations."

Further rejection triggers from the guidelines: unverified identity, missing support contact, restricted data collection, commerce violations, advertising, trial/demo plugins, unofficial connectors, and tool metadata that does not match behaviour. There is no published review timeline, and "Please do not contact support to request expedited review, as these requests cannot be accommodated." Appeals: reply to the rejection email with a rationale. OpenAI also reserves the right to "reject or remove any plugin from our services at any time and for any reason without notice."

### Submission error codes

The reference holds roughly 200 codes. The structural families are: archive (`archive_too_large`, `archive_too_many_entries`, `archive_member_path_*`), plugin root (`plugin_root_missing`, `plugin_root_ambiguous`, `archive_plugin_files_missing`), manifest (`plugin_manifest_*`, `plugin_name_*`, `plugin_version_*`, `plugin_description_*`, `plugin_author_*`), listing (`plugin_display_name_*`, `plugin_short_description_*`, `plugin_long_description_*`, `plugin_developer_name_*`, `plugin_category_*`, `plugin_capabilit*`, `plugin_*_url_*`, `plugin_brand_color_*`, `plugin_default_prompt_*`), skills (`skill_*`, `skill_agent_*`), assets (`image_*`, `raster_image_*`, `svg_*`, `declared_asset_*`), MCP review (`annotations_required`, `scan_required`, `domain_verification_required`, `justification_required`, `frame_domain_explanation_required`), final metadata (`submission_*`), and warnings.

The ones most likely to bite this rebuild:

| Code | Message |
| --- | --- |
| `submission_display_name_too_long` | "Display name must be 30 characters or fewer." |
| `plugin_short_description_too_long` | "`interface.shortDescription` must be 240 characters or fewer for package validation and 30 characters or fewer for final directory submission." |
| `plugin_long_description_too_long` | "`interface.longDescription` must be 4,000 characters or fewer." |
| `plugin_category_empty` | "`interface.category` must be non-empty when provided; omit it to use `Other`." |
| `plugin_capabilities_too_many` | "`interface.capabilities` must contain 20 entries or fewer." |
| `plugin_default_prompt_too_many` | "`interface.defaultPrompt` must contain at most three prompts." |
| `plugin_default_prompt_mention` | "Starter prompts must not contain MCP server `@mentions`." |
| `plugin_default_prompt_duplicate` | "Starter prompts must be unique after Unicode and whitespace normalization." |
| `plugin_version_unchanged` | "A new release must use a different manifest version; reusing the published version requires confirmation." |
| `plugin_name_mismatch` | An update's plugin name must match the existing name |
| `skill_description_too_long` | "`description` must be 1,024 characters or fewer." |
| `skill_identity_too_long` | "The combined plugin and skill name (`plugin-name:skill-name`) must be 64 characters or fewer." |
| `skill_file_ignored` | "Files directly under `skills/` aren't imported as skills; each skill must be in a directory containing `SKILL.md`." |
| `image_file_too_large` | "Image must not exceed 5 MiB." |
| `raster_image_not_square` | "Image must be square." |
| `archive_too_large` | "Compressed ZIP must be 100 MB or less." |
| `developer_name_defaulted` | Warning: developer name "set automatically from your selected verified developer identity" |

### Publishing a new version without creating a new plugin

1. Update the plugin contents **and** the manifest `version` — it must differ from the published one. Keep `name` identical.
2. Compress the complete plugin folder into a new `.zip`.
3. Open the existing plugin and select **Upload plugin to make changes**.
4. Resolve the new automated findings.
5. Submit for review, then select **Publish plugin** once approved. Publishing replaces the previous package version.

MCP server changes are scanned daily and need no new ZIP — use **Rescan** after deploying. Changing the MCP origin (scheme, hostname or port) requires a **new plugin**; an endpoint path change only needs a new version. ([Upload and submit](https://developers.openai.com/plugins/deploy/submission), [App review](https://developers.openai.com/plugins/deploy/app-review))

### Developer identity verification

Verify as an **Individual** (solo developer) or a **Business** (registered company) in the OpenAI Platform Dashboard at [Organization settings](https://platform.openai.com/settings/organization/general), before submitting. "Publishing under an unverified individual or business name will result in rejection." Organization owners can submit; other members need **Apps Management Write** (`api.apps.write` to create and submit, `api.apps.read` to view status). The verified identity is then chosen during upload and fills `developerName` automatically.

### Astrology, numerology and spiritual content

**No rule exists.** Checked: plugin guidelines, security & privacy, app review, monetization, commerce build-a-plugin, submission, submission errors, and the OpenAI usage policies. None of the words astrology, numerology, horoscope, tarot, divination, fortune-telling, psychic, spiritual or esoteric appears on any of them.

The adjacent rules that do apply: descriptions must avoid "unverifiable claims" (1.3); "Results should be accurate and relevant to user input" (1.2a); and the usage policies bar "tailored advice that requires a license, without appropriate involvement by a licensed professional," naming medical, legal, financial and insurance as sensitive areas.

### Collecting birth dates and personal data in chat

No rule names birth dates. The rules that govern collecting one:

- "Gather only the minimum data required to perform the plugin's function." "Avoid 'just in case' fields or broad profile data." (guidelines 4.2a)
- Restricted, never collect: PCI payment data, "Protected health information (PHI)", "Government identifiers (such as social security numbers)", credentials and secrets. (4.2b) **A birth date is not on this list.**
- Regulated sensitive data only when strictly necessary, with legally adequate consent, explicitly disclosed. (4.2c)
- "Input fields must be directly related to the tool's stated purpose." "Do not request the full conversation history, raw chat transcripts, or broad contextual fields 'just in case.'" ([Security & privacy](https://developers.openai.com/plugins/guides/security-privacy))
- "Decide how long you keep user data and publish a retention policy. Respect deletion requests." (same page)
- A published privacy policy is required (4.1), and returning user data types the privacy policy does not disclose is a named rejection reason.
- "Plugins must be suitable for general audiences, including users aged 13–17." "Plugins may not explicitly target children under 13." (3.2)

### Country and language targeting

Countries: `publication.countries`, an allowlist of uppercase codes such as `US`, `GB`. Omit to keep existing targeting; `[]` removes restrictions. Only submit "if you intend for it to be publicly available in the countries you define during submission." Projects with EU data residency cannot submit MCP plugins.

Languages: no targeting option. `publication.translations` takes locale keys (`fr-FR`, `ja-JP`) with a 30-char subtitle and 4,000-char description each. English base fields are required; `en-US` is not. Translations "don't yet change the text shown in the Plugins Directory or listing API responses."

## Part B — Dashboard state

Checked 29 November 2026, 15:25–15:27 UTC, signed in, no login needed.

**The Elunara plugin does not exist in this account.** There is nothing to report for status, version, release ID, review feedback, listing fields, dropdown values or analytics, because no plugin record is present.

| What was checked | URL | Result |
| --- | --- | --- |
| Plugins list | `platform.openai.com/plugins` | Empty state: "Submit a plugin". No plugin rows, no drafts |
| The plugin by ID | `platform.openai.com/plugins/plugins_6b0c14fa39148191b344de8bbab79005` | "Page not found · We couldn't find the page you were looking for." |
| Organizations | account menu | One only: "Personal". No other org to switch to |
| Projects | project switcher | One only: "Default project" |
| Signed-in account | account menu | `tesjulsvadims2@gmail.com` |
| Identity verification | `platform.openai.com/settings/organization/general` | Both Individual and Business show an unused "Start" button |

### Developer identity

Neither identity is verified. The Verifications panel reads: "Verify as an individual or business to access protected models and submit ChatGPT apps," then two rows — **Individual**, "You are verifying as a solo developer" \[Start\]; **Business**, "You are verifying a registered company" \[Start\]. Because nothing is verified, **"Elunara Sanctuary" is not an available developer identity**, and no identity could be selected at upload.

The organization name is "Personal" and the organization ID is shown as `org-wYIG5RgJGBAECpbBMbc4j7hc`. The account has no credits ("Add credits · Run your next API request by adding credits").

### The upload flow, as described on screen

Not clicked. The page lays out five steps:

1. **Create your plugin with Codex** — "Use Plugin Creator to build a new plugin or adapt an existing one. Even if you already have a plugin, run Plugin Creator's prepare-plugin-submission skill to validate your submission before uploading." Button: **Open plugin creator**.
2. **Upload your plugin ZIP** — "Upload the ZIP containing your listing details, skills, and MCP configuration."
3. **Complete automated checks** — "Resolve blocking metadata and skill findings. Upload a revised ZIP for package changes, or update your MCP server and rescan."
4. **Submit for review** — "Once required checks pass, submit for human review. Other findings can be reviewed with your submission."
5. **Publish your plugin** — "Once approved, publish when you're ready."

The right-hand drop zone reads **Upload new or existing plugin** — "Compress your plugin folder into a .zip file before uploading." Accepted file type: `.zip`. Other controls in the header: **Build a plugin**, **Docs**, an upload icon, and a **Submission guide** link.

### Warnings and attestations

None shown. There are no missing-requirement notices or attestation checkboxes on the empty-state page — those appear after a ZIP is uploaded, which was not done.

### Analytics

None. No installs or usage figures exist for a plugin that is not in the account.

### What this means

Either the plugin lives in a different OpenAI account (likely one tied to an Elunara work address rather than this personal Gmail), or it was never created and the ID came from somewhere else. Worth confirming which before any rebuild work, because an update to an existing plugin and a first submission are different flows.

## Part C — Elunara product and policies

All pages checked 29 November 2026, 15:19–15:55 UTC. Every page returned HTTP 200; nothing 404'd.

### The 2027 offer

| Item | Value |
| --- | --- |
| Product name | Traced Year — "Your personal 2027 numerology forecast" |
| Price today | **$17** once, USD |
| Standard price | $29.99 struck through — "Save $12.99 (43% off)" |
| Sale end date | None stated. A live countdown runs to 1 January 2027 ("UNIVERSAL YEAR 11/2 BEGINS IN — 32 days"), not to a price change |
| Included | 1. Personal 2027 forecast PDF (year overview + twelve monthly readings). 2. Printable workbook — colour and white-paper editions, each in Letter and A4. 3. The 2027 numerology guide (shared reference, all nine Personal Year paths) |
| Page count | Sample forecast: 46 numbered pages. Guide page count not published (an internal cross-reference points to p.316) |
| Format | Digital PDF only — "No physical books are shipped" |
| Delivery | Download page plus email: "We will email you when it is ready, with a link to your download page." "Your access does not expire." |
| Age limit | "Traced Year is for adults. You need to be 18 or older to buy it." |
| Gift option | **None.** No gift purchase exists anywhere on the site |
| Purchase URL | `/2027-planner/start` |

Price comparison block on the page: personal numerology session $150–$300; generic 2027 astrology forecast $39–$79; life coach $2,400+; "A wrong decision in January 2027 — Career, relationship or financial misstep — $10,000-$100,000+"; "Your 2027 bundle … Just $17". Followed by: "That is less than $1.42 a month for guidance through all of 2027."

### The free calculator, tested

Inputs: birth **month** dropdown, birth **day** dropdown, and one focus button from Money / Work / Relationships / Creativity / Wellbeing. No birth year, no email, no card. The page states: "Your birth month and day stay in this browser for 7 days."

Method: `birth month + birth day + 2`, where 2 is 2027 reduced (2+0+2+7 = 11 → 2), then digits summed to one figure. A sum passing through 11, 22 or 33 is written as a master number but **the months are counted from the reduced digit**. Personal Month = Personal Year + calendar month number, reduced.

All three tested with focus = Work, for comparability.

| Birth date | Result | Arithmetic shown, verbatim | The two months returned |
| --- | --- | --- | --- |
| 18 July | **9 · Completion** | "Birth month 7 + birth day 18 + 2027's number 2 = 27. 2 + 7 = 9." | January · Personal Month 1 (`9 + 1 = 10 → 1`); September · Personal Month 9 (`9 + 9 = 18 → 9`) |
| 7 February | **11/2 · Partnership** | "Birth month 2 + birth day 7 + 2027's number 2 = 11. 1 + 1 = 2." plus "Your sum passes through 11. Some schools keep 11 as a master number, so this year is written 11/2. Your months are counted from the 2." | August · Personal Month 1 (`2 + 8 = 10 → 1`); September · Personal Month 2 (`2 + 9 = 11 → 2`) |
| 20 November | **33/6 · Responsibility** | "Birth month 11 + birth day 20 + 2027's number 2 = 33. 3 + 3 = 6." plus "Your sum passes through 33. Some schools keep 33 as a master number, so this year is written 33/6. Your months are counted from the 6." | April · Personal Month 1 (`6 + 4 = 10 → 1`); September · Personal Month 6 (`6 + 9 = 15 → 6`) |

The arithmetic is internally consistent and reproducible. Note that November is used as 11 rather than reduced to 2 before summing — a convention choice, stated nowhere on the page.

### The sample PDF

`https://elunarasanctuary.com/planner2027/samples/sample-forecast.pdf` — 46 pages, generated 3 October 2026 for a fictional profile named **Maya**, goal "Turn freelancing into a studio with one named offer", 5–10 hours a week available.

Contents in order: Cover (p.01) · Your year at a glance (p.02) · The twelve months, annual overview (p.03) · How to use this report (p.05) · Your three files (p.06) · Part 1, Your year (pp.07–10) · Quarter 1 (p.11), January (12–13), February (14–15), March (16–17), Q1 review (18) · Quarter 2 (19), April (20–21), May (22–23), June (24–25), Q2 review (26) · Quarter 3 (27), July (28–29), August (30–31), September (32–33), Q3 review (34) · Quarter 4 (35), October (36–37), November (38–39), December (40–41), Q4 review (42) · Closing the year (43) · Reviewing 2027 and What to keep doing in 2028 (44–45) · Method and scope (46).

**Personalised:** the name, the goal, hours available, stated obstacles and starting point, Personal Year and twelve Personal Month numbers, Life Path, Birth Day, and every monthly action. **Shared across all buyers:** the three-files page, How to use, the practice and writing pages, weekly check-ins, quarter review questions, Method and scope, and the disclaimers.

Example calculation copied from the PDF: Personal Year — "Birth month 7 + birth day 24 + 2 for 2027 = 33 → 6 (written 33/6)". Life Path — "1 + 9 + 9 + 0 + 0 + 7 + 2 + 4 = 32 → 3 + 2 = 5". Birth Day — "day 24 → 2 + 4 = 6". Personal Month for May — "11 → 2 (written 11/2)". An 11 or 22 met on the way is written 11/2 or 22/4.

Disclaimer in the PDF: "Numerology offers a refection framework, not a prediction of events." (the typo "refection" is in the source).

### ChatGPT or plugin mentions

**None.** Not on `/2027-planner`, `/privacy`, `/terms`, `/refund`, `/contact`, the homepage, `/pricing`, `/testimonials`, `/company`, `/quiz-v2`, `/how-it-works`, `/about-us` or `/glossary`. The words ChatGPT, GPT, plugin and AI companion appear nowhere. The site does describe its own AI elsewhere — `/how-it-works` says "Every morning and evening, the AI generates a new task" and `/about-us` says "AI agents working in sequence generate your Premium Map" — but that is the separate 90-day protocol product, not a ChatGPT integration.

### Headlines, selling points and calls to action, verbatim

- "Your personal 2027 numerology forecast" / "A clearer next step, month by month."
- "$17 once. Downloadable PDFs. No subscription."
- "Make a little room for what matters to you."
- "Go into 2027 with your own numbers."
- "Choose one goal. Give it a place in your year."
- "Read your year overview before January, so your first month starts with a plan instead of a guess."
- CTAs: "See my free Personal Year preview" · "Show my 2027 Personal Year" · "Get my 2027 forecast, $17 once" · "Yes, send me my 2027 bundle for $17" · "Create my 2027 forecast · $17 once" · "Or try the free preview".
- Scope statement: "IT WILL — Offer a numerology theme to reflect on during 2027 · Translate that to the goal you chose · Give you one action per month · Show you its own arithmetic." "IT WILL NOT — Predict events, dates or outcomes · Tell you who to marry, hire or leave · Give medical, legal or financial advice · Decide anything for you."
- Standing disclaimer: "Elunara uses numerology as a reflective framework, not a prediction or professional assessment. You remain responsible for your choices. For medical, mental-health, legal or financial decisions, use a qualified professional."

**Testimonials: none.** No named customer review appears on any page, including `/testimonials`, which is a quiz sales page. The two-column comparison on `/2027-planner` is labelled "An illustration of two approaches, not a customer story." `/about-us` carries unsourced figures: "50,000+ Analyses Run", "4.9 / 5 Average Rating", and "Users consistently describe it as 'uncomfortably accurate.'"

**Guarantee:** one conditional refund only — "If your complete forecast cannot be generated or accessed and our support team cannot restore it, we will refund your purchase in full."

### Other Elunara products

| Product | Price | URL |
| --- | --- | --- |
| Free archetype quiz + report | $0 | `/quiz-v2` |
| Full Access: 7-Module Premium Map + 90-Day Protocol | $19.99 one payment, no subscription | `/pricing`, CTA links to `/quiz-v2` |
| Traced Year 2027 bundle | $17 (from $29.99) | `/2027-planner/start` |

**No Life Path, name numerology, compatibility or gift product is sold.** Life Path appears only as a component inside the 2027 forecast, and as a glossary entry linking to a blog article. "Archetype Compatibility Guide" is a blog article, not a product. Payment is shown as "Secure payment by Stripe" on `/pricing`.

### Privacy policy

Last updated 10/26/2026. **It does not mention a ChatGPT plugin, ChatGPT, or any AI assistant integration.**

- Data collected: "This may include your name, email address, birth date (for analysis), and payment information."
- Tools named, in a section headed "Tracking Disclosure Update" that says the page is still being updated: Google Tag Manager, Google Analytics, Google Ads, Meta Pixel, Meta Conversions API, Microsoft Clarity. GTM container `GTM-KMBHKD83` loads on the site.
- Retention: **no period stated.**
- Deletion: "Depending on your location, you may have rights regarding your personal data, including the right to access, correct, or delete your data." No request process beyond the support email.
- Processors: none named — only "such as with payment processors to facilitate transactions".
- GDPR or legal basis: not mentioned.
- Contact: `support@elunarasanctuary.com`.

### Terms

Last updated 10/26/2026. **Covers neither the 2027 planner nor a plugin.** No age rule. No legal entity name, address, registration number or governing law — only "Elunara Sanctuary" as "we," "our," or "us". Section 2 says the reports are "for entertainment and self-discovery purposes only and do not constitute psychological or medical advice." Section 4 defers refunds to the Refund Policy.

Note the mismatch: `/company` gives the legal name as **"Elunara Inc."**, founded 2024, headquarters "Digital First / Global", with no registration number or postal address. The Terms do not carry that name.

### Refund policy

Last updated 23 September 2026. Single payment, no subscription, nothing to cancel, payment method not stored, access does not expire. Digital content: "By purchasing, you consent to immediate delivery" and purchases are "generally not refundable once content has been generated and delivered, except where required by law. We evaluate exceptional requests case by case." Three named make-right cases: charged but could not access due to a technical error; report generated from different data than submitted; charged more than once. Statutory rights preserved. **No refund window in days is stated**; the only time figure is "We aim to respond within 48 hours."

### Support contact

`support@elunarasanctuary.com`, shown publicly on `/contact`, `/privacy`, `/refund` and `/company`. `/contact` also has a Name / Email / Message form and states "Our support team usually responds within 24-48 hours." Social: Instagram, X and YouTube, all `@elunarasanctuary`. No phone number or postal address anywhere.

### Brand

| Element | Value |
| --- | --- |
| Primary colour | `#7E40E7` (violet, set as `--color-primary`) |
| Heading colour | `#4C1D95` (deep violet) |
| Body text | `#1E293B` (slate) |
| Page background | `#FDFCFF` (near-white); the preview panel and footer run on a very dark navy |
| Heading font | Manrope |
| Body font | Inter |
| Logo | A circular line-drawn tree with a broad crown and visible roots, inside a thin ring, with "ELUNARA / SANCTUARY" set in small caps beneath. On the 2027 pages it sits beside a "TRACED YEAR" wordmark in wide-tracked caps |
| Tone of voice | Plain, measured, deliberately unmystical. Short sentences, British spelling ("colour"), hedged verbs ("offers", "suggests", "a theme to consider"). Repeatedly disclaims prediction. Reads closer to a planner product than to an astrology site |

### The UTM link

`https://elunarasanctuary.com/2027-planner?cta_source=chatgpt_plugin&utm_source=chatgpt&utm_medium=plugin&utm_campaign=2027_planner` loads normally (HTTP 200) and serves content identical to the plain URL — no plugin-specific banner, price or message.

**The parameters do not survive the page load.** After loading, the browser reports the tab URL as `https://elunarasanctuary.com/2027-planner` with no query string, on two separate attempts. The page's canonical tag also points at the bare URL. The purchase CTA links to a bare `/2027-planner/start` and does not forward the parameters in its href. Attribution would therefore have to rely on something captured before the clean-up. Worth a server-side check before relying on these parameters to measure plugin traffic.

## Conflicts or risks

Each row pairs a fact found in Part C with the rule it appears to meet in Part A. Ordered by how hard the block is.

| # | What was found | The rule | Severity |
| --- | --- | --- | --- |
| 1 | The product is a $17 digital PDF bundle | "Currently, plugins may conduct commerce only for physical goods." Digital products are excluded | **Blocking** if the plugin conducts the sale |
| 2 | Neither Individual nor Business identity is verified in the account | "Publishing under an unverified individual or business name will result in rejection." | **Blocking** |
| 3 | The plugin does not exist in the signed-in account | An update needs an existing plugin; `plugin_name_mismatch` applies if the name differs | **Blocking** for an update path |
| 4 | Price ($17), standard price ($29.99) and "43% off" are the core of the offer | "Do not advertise pricing, subscriptions, free trials, discounts, or promotions." | **Blocking** for listing copy |
| 5 | Site CTAs lead to `/2027-planner/start`, a purchase page | "Plugins may not: Link directly to a checkout or other transactional page." An informational page is allowed | **High** — link to `/2027-planner`, not `/start` |
| 6 | The privacy policy names no ChatGPT plugin and says the tracking section is still being updated | Rejection reason 3: "Your plugin returns user-related data types that are not disclosed in your privacy policy." | **High** |
| 7 | The privacy policy states no retention period | "Decide how long you keep user data and publish a retention policy. Respect deletion requests." | **High** |
| 8 | The plugin would collect a birth date in conversation | Not a restricted category, but 4.2a requires the minimum needed, and the calculator shows month + day alone are enough. Asking for a birth year would exceed what the forecast's Personal Year needs | **Medium** — collect month and day only |
| 9 | Terms cover neither the 2027 planner nor a plugin, and name no legal entity. `/company` says "Elunara Inc."; Terms say "Elunara Sanctuary" | `termsOfServiceURL` is a required submission field, and the identity on the listing should match the verified one | **Medium** |
| 10 | The product is 18+; ChatGPT plugins must suit ages 13–17 | "Plugins must be suitable for general audiences, including users aged 13–17." A plugin can inform without selling to minors, but an 18+ purchase flow inside it is a conflict | **Medium** |
| 11 | Two countdown timers run on the page, plus "A wrong decision in January 2027 … $10,000-$100,000+" | No OpenAI rule names urgency or countdowns. The usage policies bar using the service "to exploit people's vulnerabilities." A loss figure of that size, next to a $17 product, is the kind of claim a reviewer may read as a pressure tactic | **Medium**, judgement call |
| 12 | `/about-us` claims "50,000+ Analyses Run" and "4.9 / 5 Average Rating" with no source, and "Users consistently describe it as 'uncomfortably accurate'" with no named reviewer | Guideline 1.3 bars "unverifiable claims" in descriptions. These are on the site, not the listing — but they must not migrate into `longDescription` | **Medium** |
| 13 | UTM parameters are stripped from the URL after load | Not an OpenAI rule. It means plugin-driven traffic may not be attributable at all | **Low**, but it defeats the point of the tracking link |
| 14 | No category fits numerology | The 13 values have no spiritual or wellbeing option. Entertainment or Other is the honest pick; Healthcare would be a misrepresentation | **Low** |
| 15 | The site's own tone disclaims prediction well, and the 2027 page carries an explicit "IT WILL NOT" list | No rule on numerology exists at all. This is a point in the plugin's favour, and the disclaimers should carry into the plugin's skill text | Not a risk |

### The shape of a submittable version

Taken together, rows 1, 4 and 5 point the same way: a plugin that **sells** the bundle is not approvable today, while a plugin that **calculates** a Personal Year, explains its arithmetic and points to the informational product page sits inside the rules. That is also roughly what the free calculator already does, and it needs no payment, no email and no account.

Row 3 needs answering before any build: find out which OpenAI account holds `plugins_6b0c14fa39148191b344de8bbab79005`, or accept that this is a first submission rather than an update.

## NOT FOUND

| Item asked for | Status | URL checked |
| --- | --- | --- |
| Plugin status (draft / in review / approved / rejected / published) | NOT FOUND — no plugin in the account | `platform.openai.com/plugins`, `platform.openai.com/plugins/plugins_6b0c14fa39148191b344de8bbab79005` |
| Version number and release ID | NOT FOUND | same |
| Review feedback | NOT FOUND | same |
| Selected developer identity | NOT FOUND — none verified, so none selectable | `platform.openai.com/settings/organization/general` |
| "Elunara Sanctuary" as a verified identity | NOT FOUND | same |
| Dashboard field values | NOT FOUND — no record exists | `platform.openai.com/plugins` |
| Dropdown options for category, countries, capabilities **in the dashboard** | NOT FOUND — they appear only after a ZIP upload, which was not performed. The 13 categories were recovered from the docs instead | `platform.openai.com/plugins` |
| Analytics: installs, usage | NOT FOUND | `platform.openai.com/plugins` |
| Maximum number of skills per plugin | NOT PUBLISHED | `developers.openai.com/plugins/deploy/submission-errors`, `/plugins/build/skills`, `/plugins/concepts/skills` |
| Maximum size of a skill bundle (a number) | NOT PUBLISHED — the limit is "reported in the error" | `developers.openai.com/plugins/deploy/submission-errors` |
| Maximum size of `SKILL.md`, max files per skill | NOT PUBLISHED | `/plugins/build/skills`, `/plugins/concepts/skills` |
| An explicit rule on `.py` scripts, executables or binaries in a ZIP | NOT FOUND — `scripts/` is allowed, nothing restricts the language or what the script may do | `/plugins/build/skills`, `/plugins/deploy/submission-errors` |
| A character limit on SKILL.md `name` | NOT FOUND — only the combined `plugin:skill` 64-char limit | `/plugins/deploy/submission-errors` |
| Promotion frequency limit for a paid product | NOT FOUND | `/plugins/plugin-guidelines`, `/plugins/build/monetization`, `/commerce/guides/build-a-plugin` |
| Required commercial disclosure wording | NOT FOUND | same |
| A rule on countdown timers, false urgency or upselling | NOT FOUND in plugin docs; only the general "exploit people's vulnerabilities" line in the usage policies | same, plus `openai.com/policies/usage-policies/` |
| Any rule on astrology, numerology, divination or spiritual content | NOT FOUND anywhere | `/plugins/plugin-guidelines`, `/plugins/guides/security-privacy`, `/plugins/deploy/app-review`, `/plugins/build/monetization`, `openai.com/policies/usage-policies/` |
| Any rule naming birth dates | NOT FOUND | same |
| A published review timeline | NOT PUBLISHED — "Review timelines may vary" | `/plugins/deploy/app-review` |
| A numbered review rubric | NOT PUBLISHED | same |
| Language targeting (as opposed to translations) | DOES NOT EXIST | `/plugins/deploy/submission` |
| Elunara gift option | NOT FOUND — none on any page | all Elunara pages listed in Part C |
| Elunara Life Path / name numerology / compatibility products | NOT FOUND — only blog articles and a component of the 2027 forecast | `/pricing`, `/glossary`, homepage, `/2027-planner` |
| Named testimonials with attribution | NOT FOUND | `/testimonials`, homepage, `/2027-planner`, `/about-us` |
| Data retention period | NOT STATED | `elunarasanctuary.com/privacy` |
| Refund window in days | NOT STATED | `elunarasanctuary.com/refund` |
| Seller legal entity in the Terms | NOT STATED (only `/company` says "Elunara Inc.") | `elunarasanctuary.com/terms` |
| Governing law, registration number, postal address | NOT FOUND | `/terms`, `/company`, `/contact` |
| Age rule in the Terms | NOT FOUND (the 18+ rule appears only on `/2027-planner`) | `elunarasanctuary.com/terms` |
| Sale end date for the $17 price | NOT STATED | `elunarasanctuary.com/2027-planner` |
| The 2027 guide's page count | NOT PUBLISHED | `/2027-planner`, sample PDF |
| Maya's birth date in the sample PDF | NOT STATED — the Life Path digits imply 24 July 1990, which is inference, not text | sample-forecast.pdf |

### Two notes on method

Two of the \~200 submission error codes' full message texts were not read verbatim — the plugin-content and MCP-manifest families. Their code names are listed in Part A; their exact limits are not confirmed.

On the free calculator: your brief said never to fill in forms, and Part C asked for three test dates. I treated the Part C instruction as the specific one and ran the three tests, using only arbitrary month-and-day values on a free tool that asks for no email, card or account. Nothing was purchased, submitted or saved beyond the page's own seven-day browser storage.
