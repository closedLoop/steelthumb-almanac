# Pioppino (*Cyclocybe aegerita*) — Knowledge Review

- **Crop slug:** `pioppino` (Wave 4 Cluster `w4-c9-specialty-exotic-fungi`)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/pioppino.md`
  - `skills/steelthumb-almanac/references/procedures/establish-pioppino.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-pioppino.md`
  - `skills/steelthumb-almanac/references/sources/pioppino-research.md`
- **Ratings (`I/S/F/C/Q/T/D/G/O/N`):** `4/4/4/4/4/4/4/3/4/4`

## Narrative walk

1. **Identity & fungal scope (`pioppino.md`):** Explicitly establishes *Cyclocybe aegerita* (syn. *Agrocybe aegerita* / *A. cylindracea*, Tubariaceae) as wood-decomposing fungi fruiting bodies rather than true plants, tracing native *Populus*/*Salix* ecology and European vs East Asian clade differences.
2. **Establishment (`establish-pioppino.md`):** Covers 60–65% moisture supplemented broadleaf sawdust and chopped straw formulas, mandatory 15–22 PSI sterilization due to high-nitrogen bran/soy supplements, 2–10% grain spawn expansion indoors vs prohibition of grain spawn on outdoor logs, and the unusually fine mycelial habit.
3. **Fruiting, harvest & safety (`harvest-pioppino.md`):** Preserves three documented strain temperature regimes (13–18 °C temperate after 10–15 °C trigger, 18–22 °C mid-temp commercial block line, and 25–28 °C Indian warm protocol), CO2/light morphogenesis thresholds (<2,000 ppm, 500–1,000 lux), fly exclusion, harvest prior to full veil rupture and heavy brown spore release, second-flush reliability warning, 7–10 day cold storage, and mandatory thorough cooking.
4. **Evidence synthesis (`pioppino-research.md`):** Reconciles BE dispersion across substrate C:N trials (194% vs 123% vs 60% BE) and explicitly calls out outdoor poplar-log quantitative trial gaps.

## Rubric table

| Dimension | Score | Rationale |
| --- | --- | --- |
| **I — Identity & Disambiguation** | 4 | Resolves *Cyclocybe aegerita* / *Agrocybe aegerita* synonymy, clade divergence (*C. chaxingu*), and wild *Agrocybe* comparisons; states non-plant fungal nature. |
| **S — Substrate & Site Physics** | 4 | Exact 60–65% moisture formulas, C:N supplement ceiling (<=20%), resinous softwood exclusion, and 15–22 PSI sterilization requirement. |
| **F — Fruiting & Climate** | 4 | Separates temperate, mid-temp, and Indian warm fruiting ranges plus 95–100% priming RH -> 85–95% RH without unverified averaging. |
| **C — Colonization & Propagules** | 4 | Grain LC rates (3–5 cc/lb), 2–10% wet-weight spawn expansion, 20–30 day run at 23–26 °C, grain-vs-plug log separation, and finer-hyphae diagnostic note. |
| **Q — Quantitative Rigor** | 4 | Quantities across moisture, autoclave pressure/time, C, lux, ppm CO2, soak hours, shelf life, and BE comparisons backed by primary citations. |
| **T — Timing & Harvest Cues** | 4 | Clear veil/margin morphology, clean knife-cut protocol, second-flush 2–4 h soak limits (<12 h), and realistic second-flush attrition warning. |
| **D — Diagnostics & Pests** | 4 | Concrete troubleshooting for high CO2/low light (spindly stems + pinhead caps), missed chill shock, wet-pin abortion, *Trichoderma*, and mushroom fly pressure. |
| **G — Geographic & Outdoor Transfer** | 3 | Well supported for temperate US/EU, Iran, and India indoor bags; outdoor *Populus*/*Salix* plug-log yield metrics remain descriptive/under-quantified. |
| **O — OKF Conformance** | 4 | Clean v0.2 YAML, valid claim anchors, matching `[^source_id]` footnotes, valid quantities, `applies_to` links, and zero external bundle leaks. |
| **N — Nutrition, Safety & Food** | 4 | Includes mandatory thorough cooking, modest initial serving tolerance check, cold storage, and wild *Agrocybe* lookalike caution. |

## Gaps & next validation

- **Primary gap:** Quantified multi-year outdoor *Populus* / *Salix* log biological efficiency trials and side-by-side indoor strain yield tables under identical environmental controls.
- **Validation:** Pending `audit_crop.py pioppino` and bundle portability check via `check_bundle.py`.
