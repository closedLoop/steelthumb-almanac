# Durian — Wave 3 Quality Review

- **Crop:** Durian (*Durio zibethinus* L.)
- **Cluster:** `w3-c4-artocarpus-durian-enset`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/durian.md`
  - `skills/steelthumb-almanac/references/procedures/establish-durian.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-durian.md`
  - `skills/steelthumb-almanac/references/sources/durian-research.md`

## Task Walk & Authoring Decisions

1. **Ultra-tropical grafted ecology & propagation discipline:** Grounded *Durio zibethinus* (Malvaceae, `2n = 56`) in USDA-ARS GRIN, NParks, and UH-CTAHR `F_N-53` (`<914 m`, `~29 °C`, `70–85% RH`, `2,540–3,810 mm` rain with `7–14 d` to `2–3 mo` floral dry stress). Explicitly contrasted grafted clonal trees (`4.5–6 m` intensive pruned vs `7.6–10.7 m` wide traditional vs `3.7 m` Open Tatura Trellis) against long-juvenile outcrossing seed and windthrow-prone marcotts, preserving CTAHR's strict zero-root-pruning rule.
2. **Integrated *Phytophthora palmivora* defense:** Anchored in ACIAR Monograph 114 (O'Gara et al. 2004) and Phetkhajone et al. (2021), pairing hillside drainage, tolerant rootstock/cultivar choices (`MDUR 78`, `MDUR 88`, `Sunan` vs susceptible `D24`/`Chanee`/`Monthong`), shallow-root (`72–87%` top `45 cm`) organic mulch/composted poultry manure kept away from the trunk collar, skirt-branch removal, bark-scraping patch-canker diagnostics, and potassium phosphonate stewardship vs metalaxyl resistance.
3. **Nocturnal pollination, fruit tying & dual harvest routes:** Reconciled Sarawak (`14:30`/`16:30`) vs southern Thailand (`16:00`/`19:30–20:00`) anthesis timings and self-incompatibility vs partial `'Monthong'` self-compatibility (Ng et al. 2020; Bumrungsri et al. 2009; Baqi et al. 2022). Incorporated `5–8 wk` thinning (`1` fruit/panicle), overhead fruit tying/limb propping (ITFNet), natural abscission (`2–3 d` shelf) vs Thai pre-drop peduncle-cut (`3–4 cm`, `>=32%` dry matter, `7–8 d` transit), `15 °C` chilling-injury floor (`F_N-27`), and Maninang et al. (2009) ALDH inhibition caution against co-consuming durian with alcohol.

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Accurate *D. zibethinus* Malvaceae scope, separating cultivar groups and grafted vs seedling/marcotted habit. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 13 verified primary HTTP-200 extension, monograph, USDA/NParks, and peer-reviewed ecology/pathology sources with claim-level locators. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Preserves cultivar- and region-specific nuances (Sarawak vs Thailand anthesis, partial self-compatibility, natural drop vs tree-cut logistics, `15 °C` chilling floor). |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Covers propagation, siting, shallow root care, pollination, tying, *Phytophthora* IPM, harvest, and safety; lacks multi-site NPK fertigation schedules by tree age. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Clear zero-root-pruning rule, collar clearance, dusk hand-pollination window, `5–8 wk` thinning, peduncle-cut specs, and storage temperature floor. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Covers reddish-gum patch-canker bark check, metalaxyl resistance, sharp pyramidal spine falling/opening protection, US ethephon restriction, and alcohol ALDH warning. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Logs non-monsoon floral-induction dry-stress trials, age-based fertigation tables, and phosphonate preharvest residue timelines as open gaps. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Valid `Crop`/`Procedure`/`Source` frontmatter, quoted `'0.2'` ontology, finite `quantity` ranges, matching `<a id>` anchors and `[^source_id]` footnotes. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Seed-packet Quick Reference table in `crops/durian.md` linking strictly within `skills/steelthumb-almanac/references/`. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | Tight, domain-accurate tropical orchard guidance free of filler or cross-crop template repetition. |

- **Weighted subtotal:** `98.75 / 100`
- **Release blockers:** None observed.

## Remaining Gaps & Next Evidence Target

- Multi-region NPK fertigation curves scaled by canopy age and bearing load.
- Cultivar-specific soil moisture deficit thresholds for reliable off-season floral induction outside Thailand/Malaysia.
- Validated preharvest intervals for trunk-injected potassium phosphonate residues across tropical jurisdictions.

## Validation Note

- Inspected full text/PDF content and verified HTTP 200 status for all 13 cited sources prior to authoring.
- Passed `audit_crop.py durian jackfruit breadfruit enset` (exit code `0`; `16` cached concepts checked) and passed `check_bundle.py` on an isolated temporary bundle containing all `16` Wave 3 cluster concepts (`durian`, `jackfruit`, `breadfruit`, `enset`; `73` claims, `72` local references). Note: running `check_bundle.py` against the full shared workspace halted earlier on an unrelated crop (`procedures/harvest-guava.md`).
