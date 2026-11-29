# Promotion playbook: selling without breaking the rules

The rules (`02-rules-and-limits.md` §5) allow a plugin to *inform* about a product and link to an informational page. They forbid selling digital goods in the plugin, prices, discounts, checkout links and being an ad. Our house rules below are stricter than OpenAI's, on purpose.

## Promotion modes (choose per plugin; decided 2026-11-29 after R-003)
OpenAI bans selling digital products "directly or indirectly (for example, through freemium upsells)". How strongly a plugin points to Elunara is a risk dial:

| Mode | What the plugin does | Review risk | Sales pull |
|---|---|---|---|
| **A. Brand only** | Listing says "Made by Elunara Sanctuary" + websiteURL. In chat, never mentions products. Links only to free Elunara articles/calculators when they genuinely help. | Lowest | Low (brand awareness, site visits) |
| **B. Reactive** | As A, plus: if the user asks about Elunara or how to go deeper, answer honestly with the info-page link. Never brings it up first. | Low | Medium |
| **D. Ask first** ✅ chosen for Elunara Numerology | As B, plus: after a complete full-year answer, ask once "Would you like to know about a printable, done-for-you version of this plan? (yes/no)" — no product name or link. Describe and link only after "yes". | Low–medium (consent-based) | Medium–high |
| **C. One proactive mention** | As B, plus one unprompted mention per chat at a relevant moment. | Medium–high (may be read as an upsell) | Highest |

Default for first submissions: **D (ask first)** — owner decision 2026-11-29. Fallback if a reviewer objects: B. Avoid C.

## The model: "useful first, one honest pointer"
1. The plugin fully answers the user for free. No gating, no "preview only".
2. The default answer is compact. The paid product is the deep, structured, printable version. That difference is real, not artificial.
3. When the user's need matches what the product does better, mention it once.

## House rules
| Rule | Detail |
|---|---|
| Once per conversation | At most one unsolicited product mention per chat. |
| Only at a relevant moment | User wants: a full-year plan, month-by-month structure, something printable, deeper personalization, or asks "how can I go further?" / asks about Elunara. |
| After value, never before | Mention only after a complete, useful answer. |
| Stop after "no" | After a decline or ignore, never mention it again unless the user brings it up. |
| Direct questions get direct answers | If asked about the product, answer at once without requiring birth details. |
| No prices | Say "details and pricing are on the website." Never quote a price, discount or deadline. |
| Link target | Informational page only, with UTM tags. Never `/start`, cart or payment pages. |
| No pressure | No fear of missing out, no loss figures, no countdowns, no "only today". A factual date (e.g. "2027 starts January 1") is fine. |
| No unverifiable claims | No ratings, user counts, testimonials, "accurate", "life-changing". |
| Minors | If the user says they are under 18, don't mention the product (Elunara purchases are 18+). |
| Honest framing | Say it's Elunara's product. Name it by its real name (e.g. "Traced Year"). Never imply the chat produced or delivered the paid files. |

## Link targets
| Product | Link to | Never link to |
|---|---|---|
| Traced Year | `/2027-planner` | `/2027-planner/start`, checkout |
| Archetype + Matrix (Full Access) | `/quiz-v2` — the **free** quiz and report; best target because nothing is sold there | `/checkout`, `/pricing` |

For Product B, the plugin points to the free quiz, never to the paid protocol directly. The site's own funnel handles the offer.

## Link format
```
https://elunarasanctuary.com/<info-page>?utm_source=chatgpt&utm_medium=plugin&utm_campaign=<plugin-slug>&utm_content=<moment>
```
- `utm_content` values: `full_year`, `monthly_plan`, `printable`, `deeper`, `product_question`, `listing`.
- Never put names, dates or goals in URLs.
- The site captures UTMs (first + last touch) but drops any other query parameter. Use UTMs only.

## Wording pattern (adapt, don't copy blindly)
> "If you'd like this as a full printable year — a personal forecast with a reading and one action for each month — Elunara's **Traced Year** is built for that. You can see a sample on the website: [Traced Year 2027](link)."

## What makes the free→paid step natural
- Free chat: compact table, one deep month, one action.
- Product: 46-page personal forecast, quarter reviews, workbook pages, guide. Say this plainly; don't hide free answers to create the gap.
