# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-29 | `name` = `elunara-destiny-matrix`, display name "Elunara Destiny Matrix", subtitle "Your matrix, step by step" | Matches the largest search cluster; subtitle fits the 30-character limit. |
| 2026-11-29 | Category Entertainment | No spiritual/wellbeing category; matches Elunara Terms ("entertainment and self-discovery"). |
| 2026-11-29 | Method = site's `services/matrixCalculator.ts`, not the popular 22-point octagram | Numbers must match elunarasanctuary.com's calculator and free report. Skill explains why other calculators differ. |
| 2026-11-29 | Verified the Python port by running the TS file with `node --experimental-strip-types` on 47,847 dates (1900–2030): 0 mismatches | Code wins over docs; this proves the port is exact. 17 golden values from that run are frozen in the tests. |
| 2026-11-29 | Arcana names from `MATRIX_NUMBER_RULES` (Marseille order) | That is what the site's calculator and report display. The granular database uses some different names (e.g. 12 "innovator", 15 "Seer"); its role angles were used only where consistent with the site's names. |
| 2026-11-29 | Database text paraphrased, not copied; "luck", "manifest abundance", "karmic debt", "attracts followers" style claims dropped | No unverifiable claims, no predictions; keep paid-product depth out. |
| 2026-11-29 | Full 8-position chart given free in chat | Demo plugins are rejected. The site's free report decodes 1 position, but the site's own free calculator shows all 8 numbers; meanings here stay short. |
| 2026-11-29 | Birth year asked only for the full chart, with the reason; 5 positions work from day + month | Data minimisation (4.2a). |
| 2026-11-29 | Ask-first leads only to the free quiz `/quiz-v2`; the paid offer is never mentioned | Lowest indirect-upsell risk; the site's funnel handles any offer. Listing names the free quiz as the one factual clause. |
| 2026-11-29 | Two-person compatibility out of scope; another person's own chart only with their consent, no verdict | Data about third parties; compatibility verdicts drift into relationship decisions. |
| 2026-11-29 | Karmic / Past Life framed as symbolism; Money Line never financial advice | Avoid unverifiable claims and licensed-advice territory. |
| 2026-11-29 | "Energy zones", "karmic tail", centre and ancestral lines mapped to nearest position, never invented | These belong to other methods; inventing formulas would break "matches the site". |
