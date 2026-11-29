# Elunara product context (for plugin brainstorming and building)

Self-contained: paste this whole file into any AI chat that needs to understand Elunara. Source: the ElunaraSanctuary code repository (tesjulsvadims2-byte/ElunaraSanctuary), read 2026-11-29, plus the live site audit R-000. Code is the source of truth where docs disagree.

---

## 1. Company in one paragraph
Elunara Sanctuary (elunarasanctuary.com; legal name on /company: "Elunara Inc.") sells self-reflection products that combine **psychology-informed archetypes** with **numerology**. The brand is deliberately unmystical: "a reflective framework, not a prediction or professional assessment." Site in English, Spanish, Russian. Payments by Stripe, one-time only, no subscriptions. AI generation runs on Gemini via OpenRouter. There are two live products.

| | Product A — Traced Year 2027 | Product B — Archetype + Matrix of Destiny |
|---|---|---|
| What | Personal 2027 numerology forecast, workbook, guide | Free quiz → free report → paid "Full Access": 7-module Premium Map + adaptive 90-day protocol |
| Entry | `/2027-planner` (free Personal Year preview) | `/quiz-v2` (free, ~8 min) |
| Price | $17 one-time, USD only (compare-at $29.99 shown to US visitors; never actually charged) | $19.99 / €19.99 standard; $4.99 / €4.99 within 24 h of first viewing the free report |
| Age | 18+ to buy | No age gate found |
| Shelf life | Sells until 1 Jan 2027-ish; 2028 version planned, not built | Evergreen |
| Free hook a plugin can point to | Free Personal Year preview on the page | **Free quiz + free personalised report** (no purchase needed) |

Plugins never show these prices (OpenAI rule). They are here for internal context only.

---

## 2. Product A — Traced Year 2027

**Promise:** "Your personal 2027 numerology forecast. A clearer next step, month by month." One goal, one action per month, arithmetic shown.

**Funnel:** `/2027-planner` landing (free calculator: birth month + day + focus; no email) → `/start` (birth month, day, year 1900–2020, 18+, optional first name) → `/goal` → `/review` → optional `/patterns` (12 behaviour questions, 10 loop patterns) → `/preview` (80–150-word AI personal sample) → `/checkout` (email, opt-in monthly reminders) → generation → online workspace + PDF.

**Goal intake:** area (career, business/creative, money, relationship, confidence/visibility, wellbeing/routine, purpose/transition, custom), goal statement, stage (starting / rebuilding / growing / completing / uncertain), weekly hours, main constraint, optional obstacle, situation, deadline.

**What the buyer gets:**
- Personal forecast (~46 pages): Year Compass (work & money, relationships & support, growth & wellbeing), annual overview, a reading page + practice page for each month, 4 quarter reviews, closing the year, 2028 look-ahead. Each month: focus label, one action, "done when", deadline branch, reflection question. Numbers are computed deterministically; the AI never writes a number.
- Printable workbook (40 pages; colour + printer-friendly; Letter + A4).
- "Elunara 2027 Guide": 334 pages, all nine Personal Years month by month. Not sold separately.
- Workspace extras: "why / smaller / alternative" rewrite of a month's action; opt-in monthly email at 08:00 local.

**Method extras inside the product:** Life Path (all digits), Birth Day, Universal Year 11/2, previous/next Personal Year, "cusp" (birthday position in the year), Oct–Dec framed as a "second pass" of Jan–Mar. Expression and Soul Urge (name numbers) are coded but not used.

**Customer (research/traced-year):** "The practical Personal-Year navigator" — open to numerology but protective of their own choices; one unresolved life direction at the new-year reset; uses free calculators first; distrusts generic or fatalistic readings. Lists **ChatGPT as an existing alternative** and may reject "AI readings" that feel templated. Demand: "personal year calculator" ~6,600 searches/month, peaking ~27,100 in December. Competitors $14–29.95 (Numerologist $17).

**Free vs paid line (from Elunara's own research):** free = the number, the calculation, one personalised month. Paid = the synthesis, the goal plan, 12 distinct months, print.

**Don't target:** free-only users, certainty seekers, people in crisis, gambling/medical/financial decision seekers, daily-fortune users, fear-driven buyers.

---

## 3. Product B — Archetype + Matrix of Destiny ("Elunara" core product)

**Promise:** "Most personality tests tell you who you are. Elunara shows you why you keep getting stuck — and what to do about it." The core idea is a **collision** between who you became (archetype) and your birth-date "blueprint" (Matrix of Destiny), which explains a recurring pattern in one life challenge.

**Funnel:** home / blog / calculators → `/quiz-v2` → `/analysis-v4` → free report `/free-report-v5/<id>` → `/checkout` (one-time) → Premium Map generation → magic-link email → dashboard `/dashboard/transformation` → 90 days → completion email offers a second cycle.

**Quiz (~8 min):** pick one challenge (Money, Relationships, Career, Health, Purpose, Time) → 7 archetype questions → 3 challenge-specific questions (pattern, trigger, cost) → daily patterns (morning, coping, evening) → shadow questions → birth date, name, email. Emotional-charge sliders mark which answers get quoted back. Example questions:
- "If you could wave a magic wand and fix ONE thing in your life right now, what would it be?"
- "It's 11pm. Big deadline tomorrow. You're way behind. What do you ACTUALLY do?"
- "Complete this sentence: 'My friends always tell me I should...'"
- "When you're close to getting what you want, what usually trips you up?"

**12 archetypes (Mark/Pearson set):** Innocent, Hero, Everyman, Caregiver, Ruler, Creator, Sage, Magician, Lover, Jester, Explorer, Rebel. Each profile: tagline, summary, core desire, core fear, superpower, shadow trait, Jungian shadow (what they suppress, projection pattern, integration path, anima/animus), gifts, challenges. Dual archetype ("Internal War") when two scores are close.

**Matrix of Destiny** (22-arcana numerology; reduce while n > 22; range 1–22; Marseille order, 8 = Justice, 11 = Strength):

| Position | Formula |
|---|---|
| Personal Qualities | r(day) |
| Comfort Zone | r(month) |
| Life Path (matrix) | r(day + month + digit-sum(year)) |
| Destiny | r(day + month) |
| Money Line | r(Personal Qualities + Destiny) |
| Relationship Line | r(Comfort Zone + Destiny) |
| Karmic / Past Life | r(digit-sum(year)) |
| Soul | r(Life Path + Destiny) |

Example from tests: born 7 Jan 1990, money challenge → Money Line 7 + 8 = 15, The Devil. Note: the matrix "Life Path" (1–22) is a different number from the classic numerology Life Path (1–9 + masters) used in Traced Year. Plugins must label which one they mean.

**Free report (9 chapters):** your own words (3 quoted answers), your archetype blend, the calculation (transparent arithmetic, octagram, 1 of 8 positions decoded — the one tied to the chosen challenge), the loop (collision, steps, cost), a pattern test to run yourself, the offer, method notes, personalised close. Free = 3 answers, 1 matrix position, collision and loop. Locked = all 8 positions, decision rules, protocol.

**Full Access (paid):**
- **Premium Map, 7 modules** (11.5k–16k words): Start Here · Archetype Map (shadow, stress pattern, decision rule, Internal War) · Pattern Map (all 8 positions, constructive/distorted) · The Collision · Challenge Loop (8 steps + interruption playbook) · Integration Rules (24-hour and 7-day practices, metric) · Day 90.
- **90-Day Protocol:** 13 weeks with a Matrix "spine"; each day a morning task + one of 9 tools (notepad, timer, counter, thought record, chain analysis, defusion, somatic map, circles of control, values compass) + evening journal. An AI reads the journal and adjusts the next day (CBT/DBT/ACT/somatic/habit frameworks). Weekly reviews. Permanent access, no renewal.

**Customer ("The Conscious Striver"):** 28–45, ~70% female, college-educated, US/UK/CA/AU, has tried therapy/coaching/self-help, Enneagram, Human Design, astrology. Pains: financial ceiling, relationship loops ("same conflicts, different partners"), career paralysis, time traps, purpose void. Core feeling: "I know I'm capable, but I keep sabotaging myself and I don't know why." Jobs: tell me what's unique about *my* pattern; turn insight into action; help me understand another person and our loop; give timing without pretending certainty; let me trust the math and the billing; don't intensify anxiety.

---

## 4. Brand and voice
- **Logo:** circular tree (crown + roots, navy with violet, blue and gold) — `public/brand/logo_14_main.svg` in the site repo. Plugin icon uses the tree mark cropped without the wordmark.
- **Colours:** primary violet `#7E40E7` (also seen: `#9333EA`), deep violet `#4C1D95`, gold `#F59E0B`, slate text `#1E293B`, near-white `#FDFCFF`, dark `#0F0B15`.
- **Fonts:** Inter (site), Manrope/DM Sans/Gelasio (reports, ebook).
- **Voice:** Sage + Magician; "compassionate but direct"; "You're not broken, you're in a pattern"; "precision over platitudes". Plain, short sentences, British spelling on planner pages. Avoid: "manifest", hype, medical claims, prediction, urgency, guarantees. Timing = "conditions to work with", never forecasts of events.
- **Standing disclaimer:** "Elunara uses numerology as a reflective framework, not a prediction or professional assessment. You remain responsible for your choices. For medical, mental-health, legal or financial decisions, use a qualified professional."

---

## 5. Demand signals (Google Search Console)
Latest full analysis (16 months to 2026-11-27): `10-search-demand.md`. Headline: Nov 2026 = 4,880 clicks / 129k impressions and rising; 2027 Personal Year wins (CTR 11.7%, position 3.5); Matrix of Destiny has the most impressions (18.5k) but is mostly lost (CTR 1.5%, position 12); Archetypes rank at position ~46.

Older snapshot (90 days to 2026-10-24):
| Topic cluster | Impressions | Notes |
|---|---|---|
| Destiny Matrix | 10,329 | Biggest cluster; "matrix of destiny" 2,031 at position ~10; "how to read destiny matrix chart" 1,328; low click-through |
| 2027 numerology | 7,646 | Position ~2.6; "2027 numerology" 701 / 64 clicks; "personal year N in 2027" ~300 each |
| Personal year | 4,439 | "personal year calculator for 2027" 246 |
| Master numbers | 2,494 | |
| Life path | 1,969 | "life path 11" 207 at position 23 (weak) |
| Archetypes | small | "lover archetype" 117, "archetype test" 106 at positions 70+ (weak) |

Blog: ~224 published posts (+100 queued) across Shadow Work, Archetypes, Numerology, Matrix of Destiny, Relationships, Practical Growth, Pattern Breaking, Transformation. Free calculator pages exist: `/life-path-number-calculator`, `/personal-year-calculator`, `/destiny-matrix-calculator`, `/archetype-test`.

Rejected by Elunara's own research: angel numbers, tarot, prediction framing.

---

## 6. Content a plugin can draw on (site repo paths)
| Asset | Path | Size |
|---|---|---|
| Numerology knowledge base (numbers 1–9, 11/22/33, Personal Years, Months, all 81 Year×Month combos, domains, transitions, glossary) | `services/planner2027/knowledge/v3/` | ~1.26 MB JSON |
| Approved actions (24), reflection bank, year headlines, Life Path lens | `services/planner2027/contentLibrary.ts` | |
| 12 archetype profiles | `data/archetypeData/archetypesV2.json` | |
| 22 arcana rules (essence, constructive, distorted, questions, prohibited claims) | `services/free-report-v5/interpretationRules.ts` | |
| 22 arcana × 14 matrix roles | `data/granularDatabase/en.json` | ~968 entries |
| Quiz questions | `data/quizData/questionsV2.json` | |
| 2027 Guide manuscript | `ebook/manuscript/*.md` | 334 pages |

Rule: plugins use **summaries and short meanings**, not the paid content wholesale (no full Premium Map modules, no full monthly forecasts, no full guide chapters). Plugin files can be read by users.

---

## 7. What plugins may link to (and how)
| Target | URL | Allowed? |
|---|---|---|
| Traced Year info page | `https://elunarasanctuary.com/2027-planner` | Yes |
| Free quiz | `https://elunarasanctuary.com/quiz-v2` | Yes — free, not transactional |
| How it works | `https://elunarasanctuary.com/how-it-works` | Yes (but page has accuracy issues, see §8) |
| Free calculators, blog articles | `/destiny-matrix-calculator`, `/blog/<slug>` … | Yes |
| `/2027-planner/start`, `/checkout`, `/pricing` | — | **No** (transactional or price-led) |

Link format: `?utm_source=chatgpt&utm_medium=plugin&utm_campaign=<plugin-slug>&utm_content=<moment>`. The site captures UTMs (first and last touch) into Stripe metadata; it drops other query parameters from the landing path, so use UTMs only. Its channel logic will report these visits as `utm:chatgpt`. `cta_source` is the site's internal parameter and is also kept for the planner.

---

## 8. Site issues that matter for plugin review
- Traced Year page: never-charged $29.99 anchor, countdown, and a "$10,000–$100,000+ wrong decision" row (fear framing).
- `/about-us`: unsourced "50,000+ analyses", "4.9/5", "uncomfortably accurate".
- `/how-it-works`: wrong archetype names (Orphan, Warrior…), wrong challenge names, "under 3 minutes", "12 journal states" (code has 6), "clinical framework", "team of behavioural researchers".
- Home: "survival strategy you built between ages 5 and 15" stated as fact; `/testimonials` link redirects (fake testimonials were removed).
- Free report "Challenge Line" (challenge-mapped) may differ from the Premium "Challenge Line" (always Personal Qualities).
- `public/llms.txt` still describes a retired $3.99→$29.99/month membership; `public/pricing.md` says $27. AI answer engines read these.
- No age gate on Product B, though the protocol stores sensitive journal data.
- Privacy policy doesn't mention any ChatGPT integration; no retention period.

---

## 9. Planned / possible products (from site repo research docs)
Test-priced ideas, not built: Full Matrix Pattern Blueprint, Money Pattern Blueprint, Shadow Archetype Diagnostic, Career & Purpose Blueprint, Relationship Collision Blueprint (two-person), Traced Year 2028, $97 human "activation session". Affiliates are gated until 200+ purchases and a claims policy exist.
