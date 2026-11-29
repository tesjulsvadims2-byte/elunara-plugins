# Elunara facts

Short reference. Full product detail (funnels, methods, audience, content assets, demand data): `09-product-context.md`.

Checked 2026-11-29 (R-000, Part C). Re-check prices and offers before any listing change — but remember plugins never show prices.

## Products
| Product | What it is | Info page | Checkout (never link) |
|---|---|---|---|
| **Traced Year 2027** | Personal 2027 numerology forecast PDF (year overview + 12 monthly readings tied to one goal), printable workbook (colour + printer-friendly, Letter + A4), shared 2027 numerology guide. Digital only, one payment, no subscription, access doesn't expire. 18+. | `https://elunarasanctuary.com/2027-planner` | `/2027-planner/start` |
| Free Archetype + Matrix of Destiny quiz + free report | Free, ~8 min, collects birth date, name, email | `/quiz-v2` (free — good plugin link target) | — |
| Full Access: 7-module Premium Map + adaptive 90-Day Protocol | One payment, no subscription ($19.99 standard; $4.99 within 24 h of first viewing the free report) | `/how-it-works` | `/checkout`, `/pricing` |

Not sold: Life Path, name numerology, compatibility, gift products.

## Traced Year sample (46 pages)
Sample: `https://elunarasanctuary.com/planner2027/samples/sample-forecast.pdf`. Personalized: name, goal, hours, obstacles, Personal Year, 12 Personal Months, Life Path, Birth Day, monthly actions. Shared: how-to, practice pages, weekly check-ins, quarter reviews, method, disclaimers. Structure: year at a glance → 4 quarters × 3 months (2 pages each) + quarter review → closing the year → 2028.

## Website calculator (free preview on /2027-planner)
Inputs: birth month, birth day, focus (Money / Work / Relationships / Creativity / Wellbeing). Stores month/day in the browser 7 days. Method in `07-numerology-method.md`.

## Brand
| Element | Value |
|---|---|
| Primary | `#7E40E7` violet |
| Headings | `#4C1D95` deep violet |
| Body text | `#1E293B` |
| Background | `#FDFCFF`; dark navy panels |
| Fonts | Manrope (headings), Inter (body) |
| Logo | Circular tree (navy, violet, blue, gold) + "ELUNARA / SANCTUARY" wordmark. Source: site repo `public/brand/logo_14_main.svg`. Plugin icon = tree mark only on a near-white rounded square (`plugins/elunara-numerology/source/assets/elunara-logo.svg`). |
| Voice | Plain, measured, unmystical. Short sentences, British spelling, hedged verbs ("offers", "suggests"). Disclaims prediction. |

Standard disclaimer (site): "Elunara uses numerology as a reflective framework, not a prediction or professional assessment. You remain responsible for your choices. For medical, mental-health, legal or financial decisions, use a qualified professional."

## Policies and contact
| Page | State on 2026-11-29 |
|---|---|
| `/privacy` (10/26/2026) | No ChatGPT/plugin mention. Tracking section "being updated" (GTM, GA4, Google Ads, Meta Pixel + CAPI, Clarity). No retention period. No named processors. |
| `/terms` (10/26/2026) | No legal entity, no age rule, doesn't cover planner or plugin. "Entertainment and self-discovery purposes only." |
| `/refund` (2026-09-23) | Digital, generally non-refundable after delivery; make-right cases for access failure, wrong data, double charge. |
| `/company` | Says legal name "Elunara Inc." (not in Terms). |
| Support | `support@elunarasanctuary.com`, `/contact` form, 24–48 h. |

## Website issues that affect plugins
- The visible URL is cleaned after load, but the site **does capture UTMs first** (first + last touch, into Stripe metadata). Only non-UTM query parameters are lost. Visits tagged `utm_source=chatgpt` are reported as channel `utm:chatgpt`; there is no dedicated ChatGPT channel rule.
- `public/llms.txt` (retired $3.99→$29.99/month membership) and `public/pricing.md` ($27) are stale; AI answer engines read them.
- `/how-it-works` has factual errors (wrong archetype names, "clinical framework", "under 3 minutes").
- "$10,000–$100,000+ wrong decision" line, unsourced "4.9/5", "50,000+", "uncomfortably accurate" — reviewers may see these on linked pages.
- No page mentions a ChatGPT companion.
