# Mitsuba (`mitsuba`) Review

Narrative review of the OKF v0.2 collection (`crops/mitsuba.md`, `procedures/establish-mitsuba.md`, `procedures/harvest-mitsuba.md`, and `sources/mitsuba-research.md`).

## Walkthrough

- **Identity & Cool-Shade Adaptation (`I`, `S`):** Profiles *Cryptotaenia japonica* Hassk. (`leaf-and-stem`, USDA Zones `4–8`, `-10°C` brief freezes) distinctly from North American *C. canadensis* via USDA GRIN and bplant.org, explains Imazu & Oda's cultivar split (`Kansai Ao-mitsuba` early-bolt vs `Kanto Shirokuki-mitsuba` late-bolt) alongside Japanese market styles (*Nemitsuba*, *Itomitsuba*, *Kirimitsuba*), and emphasizes dappled/woodland shade + evenly moist organic soil to prevent heat bolting, yellowing, and bitterness.
- **Establishment & Cut-and-Come-Again Harvesting (`F`, `C`, `Q`, `T`):** Reconciles fast warm `20–25°C` (`3–10 d`) germination of non-dormant cultivated lots (`UAF Herb Book` / `PFAF`) vs `10–60 d` `5°C` cold stratification required for wild cool-climate seed (`Imazu & Oda 1964`), pairs `15–30 cm` spacing with moisture mulch and early slug protection, and covers `50–69 d` cut-and-come-again outer stem harvesting plus `<1–2 min` heat preservation and *Nemitsuba* base blanching.
- **Diagnostics, Safety & Source Sanitation (`D`, `G`, `O`, `N`):** Covers sun chlorosis/bolting diagnostics, slugs/snails outdoors, whiteflies/*Botrytis* indoors, and NC State's Apiaceae sap dermatitis / excessive raw quantity caution; cleanly isolates and rejects two seed-catalog contamination artifacts (AONSK `"Full sun"` tag and Baker Creek biennial parsley FAQ boilerplate).

## 10-Dimension Rubric Score

Ratings (`I/S/F/C/Q/T/D/G/O/N`): `4/4/4/4/4/4/4/3/4/4`

| Group | Dimension | Weight | Rating (0–4) | Weighted | Rationale |
| --- | --- | --- | --- | --- | --- |
| Coverage (40) | **I** Identity & Context | 10 | 4 | 10.0 | Crisp *C. japonica* vs *C. canadensis* distinction, ramet-based perennial biology, and shade-woodland ecology. |
| Coverage (40) | **S** Scope & Cultivated Types | 10 | 4 | 10.0 | Covers Kansai vs Kanto cultivar bolting ecology plus Nemitsuba / Itomitsuba / Kirimitsuba cultivation forms. |
| Coverage (40) | **F** Lifecycle & Procedures | 15 | 4 | 15.0 | Seed freshness, cultivar warm germ vs wild `5°C` chill, `8 wk` transplant / `15–30 cm` spacing, `50–69 d` cut-and-come-again, and `1–2 min` culinary timing. |
| Coverage (40) | **C** Companion & Troubleshooting | 5 | 4 | 5.0 | Explains sun chlorosis/bitterness/bolting, slug/snail protection, greenhouse whiteflies/gray mold, and Apiaceae contact-dermatitis caution. |
| Knowledge (40) | **Q** Quantity & Applicability | 10 | 4 | 10.0 | Quantifies freeze limit (`-10°C`), germ (`20–25°C`), spacing (`15–30 cm`), harvest (`50–69 d`), and maximum cook time (`1–2 min`). |
| Knowledge (40) | **T** Terminology & Atomicity | 15 | 4 | 15.0 | Reconciles cultivation dormancy vs wild dormancy without collapsing cultivars; non-overlapping claim ownership across crop and procedures. |
| Knowledge (40) | **D** Traceability & Evidence | 10 | 4 | 10.0 | All claims match anchors, footnotes, and verified HTTP 200 sources (`JJSHS 1964`, `NC State`, `UAF`, `GRIN`, `Nippon.com`, `RHS`, `PFAF`, `Fedco`); excluded `mobot` 302. |
| Knowledge (40) | **G** Uncertainty & Gaps | 5 | 3 | 3.75 | Explicitly documents gaps on English heat-photoperiod curves for Kanto/Kansai lines, multi-year *Cryptotaenia* aging trials, and chemical dermatitis agent identity. |
| Corpus (20) | **O** Layout & Formatting | 10 | 4 | 10.0 | Complete Quick Reference table, valid OKF v0.2 YAML frontmatter, clean relative links, zero outbound references. |
| Corpus (20) | **N** Source Grounding & Diversity | 10 | 4 | 10.0 | Synthesizes primary peer-reviewed Japanese horticultural research (`JJSHS`), US extension (NC State, UAF), UK botanical (RHS, PFAF), and cultural sources while filtering packet errors. |
| **Total** | | **100** | | **98.75** | **Coverage: 40.0/40 \| Knowledge: 38.75/40 \| Corpus: 20.0/20** |

## Deductions & Next Work

- **Deductions (-1.25 pt on `G`):** Quantitative North American heat-degree/photoperiod bolting thresholds differentiating Kansai and Kanto types remain drawn primarily from the Japanese summary/abstract of Imazu & Oda (1964), and specific *Cryptotaenia japonica* multi-year seed-storage curves rely on Apiaceae cohort surrogates.
- **Next Work:** Translate Tables 2–4 of Imazu & Oda (1964) for exact critical sowing/daylength dates and verify biochemical identity behind NC State's repeated-handling contact dermatitis flag.

## Validation

- Checked with `audit_crop.py mitsuba` and standalone `check_bundle.py`.
