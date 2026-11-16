# Kapoor / Temperate Tulsi (`kapoor-temperate-tulsi`) Review

Narrative review of the newly authored OKF v0.2 collection (`crops/kapoor-temperate-tulsi.md`, `procedures/establish-kapoor-temperate-tulsi.md`, `procedures/harvest-kapoor-temperate-tulsi.md`, and `sources/kapoor-temperate-tulsi-research.md`).

## Walkthrough

- **Identity & Botanical Context (`I`, `S`):** Correctly grounds North American Kapoor / Temperate tulsi in *Ocimum × africanum* Lour. (syn. *O. × citriodorum*, derived from *O. americanum* × *O. basilicum*) via USDA GRIN, Strictly Medicinal genetic testing, and Johnny's Selected Seeds (`6021`), explicitly linking sibling `../crops/holy-basil.md` so sacred *O. tenuiflorum* and fast annual Kapoor are never collapsed. Notes western trade naming ambiguity (`Kapoor` misnomer vs Indian usage).
- **Cultivation, Establishment & Pinching (`F`, `C`, `Q`, `T`):** Separates numeric establishment rules (light-dependent surface sowing, `2–10 d` warm emergence, frost-free transplanting, `20–45 cm` spacing across NParks/Strictly Medicinal/UT Extension, drip irrigation, `15–20 cm` first structural pinch) from harvest rules (`40–60 d` cutting maturity, continuous purple flower-bud pinching to delay rapid bolting, `120 d` outcrossing `>=12`-plant seed isolation).
- **Diagnostics & Source Mix (`D`, `G`, `O`, `N`):** Anchors basil downy mildew (*Peronospora belbahrii*) tolerance in West Tennessee's 2018 53-cultivar screening (`Kapoor Sacred` rated `resistant`) alongside UW-Madison PDDC, UConn IPM, UMN Extension, and Rutgers greenhouse humidity controls (`>95% RH / >4 hr wetness` avoidance; interveinal yellowing mimicking N deficiency + gray-purple underside spores; homeowner fungicide futility and trash disposal). Documents specific actionable gaps for *O. × africanum*-specific soil pH, monoterpene drying ceiling, and chilling injury temperature.

## 10-Dimension Rubric Score

Ratings (`I/S/F/C/Q/T/D/G/O/N`): `4/4/4/4/4/4/4/3/4/4`

| Group | Dimension | Weight | Rating (0–4) | Weighted | Rationale |
| --- | --- | --- | --- | --- | --- |
| Coverage (40) | **I** Identity & Context | 10 | 4 | 10.0 | Crisp *O. × africanum* taxonomy, sibling *O. tenuiflorum* link, trade name warning, and rosmarinic acid/eugenol comparison. |
| Coverage (40) | **S** Scope & Cultivated Types | 10 | 4 | 10.0 | Distinguishes Kapoor/Temperate *O. × africanum* from Rama/Krishna/Vana basils and covers container vs field/tea vs seed use. |
| Coverage (40) | **F** Lifecycle & Procedures | 15 | 4 | 15.0 | Full warm-sow/surface-seed, post-frost transplant, `15–20 cm` pinch, `40–60 d` harvest, continuous debudding, and `120 d` seed cycle. |
| Coverage (40) | **C** Companion & Troubleshooting | 5 | 4 | 5.0 | Covers downy mildew lookalike symptom (N-deficiency mimic), humidity thresholds, overhead-wetness avoidance, and outcrossing isolation. |
| Knowledge (40) | **Q** Quantity & Applicability | 10 | 4 | 10.0 | Explicit bounded units across height (`30–60 cm`), spacing (`20–45 cm`), germ (`2–10 d`), pinch height (`15–20 cm`), harvest (`40–60 d`), and seed maturity (`120 d`). |
| Knowledge (40) | **T** Terminology & Atomicity | 15 | 4 | 15.0 | Claims own distinct decisions cleanly between crop card (`kapoor-*`), establish (`establish-kapoor-*`), and harvest (`harvest-kapoor-*`). |
| Knowledge (40) | **D** Traceability & Evidence | 10 | 4 | 10.0 | Every YAML claim maps to `<a id="..."></a>`, `sources[]`, inline `[^source_id]`, and verified HTTP 200 citations; trial vs catalog scope preserved. |
| Knowledge (40) | **G** Uncertainty & Gaps | 5 | 3 | 3.75 | Documents 3 actionable gaps (specific soil pH, dehydrator temperature ceiling, chill threshold); Johnny's empty JS growing table flagged cleanly. |
| Corpus (20) | **O** Layout & Formatting | 10 | 4 | 10.0 | OKF v0.2 frontmatter, single-quoted strings, complete Quick Reference table, and relative bundle-internal links. |
| Corpus (20) | **N** Source Grounding & Diversity | 10 | 4 | 10.0 | Combines USDA GRIN, NParks, 5 US land-grant extensions/trials (UT, West TN, UW, UConn, UMN, Rutgers), Johnny's, and Strictly Medicinal chemist/seed data. |
| **Total** | | **100** | | **98.75** | **Coverage: 40.0/40 \| Knowledge: 38.75/40 \| Corpus: 20.0/20** |

## Deductions & Next Work

- **Deductions (-1.25 pt on `G`):** Quantitative fertilizer/pH response curves and monoterpene dehydrator temperature ceilings remain extrapolated from sweet basil (*O. basilicum*) rather than measured in *O. × africanum* trials.
- **Next Work:** Add empirical *O. × africanum* soil-pH and drying-temperature studies when indexed; add reciprocal cross-link to `vana-tulsi.md` once authored.

## Validation

- Checked with `audit_crop.py kapoor-temperate-tulsi` (to verify claim anchors, quantities, footnotes, links, and schema) and standalone `check_bundle.py`.
