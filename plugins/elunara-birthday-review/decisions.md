# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-29 | `name` = `elunara-birthday-review` | Permanent slug; display name can change later. |
| 2026-11-29 | Category Productivity | Core value is reflection and planning (questions, goal, dated check-ins); numerology is optional. |
| 2026-11-29 | Ask only birth month + day | Data minimization. Dates and Personal Year need nothing more; age is never needed. |
| 2026-11-29 | Plan starts at last birthday if ≤90 days ago, else next birthday | The first 3-month check-in is then always today or later; user can override. |
| 2026-11-29 | Check-ins counted from the real birth day, clamped to month end | 31 Jan → 30 Apr, 31 Jul; avoids drift. 29 Feb → 28 Feb in non-leap years, stated to the user. |
| 2026-11-29 | Numerology layer is opt-in, offered once after the plan | Keeps the plugin useful for people who don't use numerology; avoids "advertising vehicle" reading. |
| 2026-11-29 | Calendar-year Personal Year for all numbers; birthday-to-birthday school explained, not computed as a second set | Matches Elunara's method and site; one honest note on the disagreement (site repo provenance "cusp-convention"). |
| 2026-11-29 | Cusp idea as one sentence only; no cusp readings copied | Cusp readings are Traced Year paid content (site repo `cusp.ts`); plugin uses only the rule and a paraphrase. |
| 2026-11-29 | Ask-first only after a full birthday plan that overlaps 2027 | Product is a 2027 forecast; asking otherwise is irrelevant. Not after quarterly review alone. |
| 2026-11-29 | No permission question in grief, crisis or hard-milestone conversations | Usage policy: don't exploit vulnerability. |
| 2026-11-29 | Never point under-18s to the product, including on direct questions (no link) | Traced Year is 18+; teens are a large share of birthday-prompt users. |
| 2026-11-29 | websiteURL and homepage = /2027-planner | Brief's info page; no checkout. Revisit (T-008) when 2027 no longer overlaps users' years. |
