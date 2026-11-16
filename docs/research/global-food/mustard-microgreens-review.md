# Mustard microgreens — Evidence & Rubric Review

Crop slug: `mustard-microgreens` (`microgreen-stage` entity role)
Cluster: `w5-c1-brassica-microgreens-core`

## Bundle coverage walk

- **Crop profile (`skills/steelthumb-almanac/references/crops/mustard-microgreens.md`)**: Covers the dual botanical identity (*Brassica juncea* pungent allyl isothiocyanate types vs. larger-seeded *Sinapis alba* mild sinalbin types), regulatory/biological separation from whole-eaten Subpart M sprouts and mature field [mustard greens](../../../skills/steelthumb-almanac/references/crops/mustard-greens.md), un-soaked dense broadcasting (`8–28 g/1020 tray` matched to cotyledon vs. true-leaf cut), brief `2–3 d` weighted blackout, horizontal airflow at `65–75°F`, root-hair vs. ascending-mold diagnostics, and untreated food-grade seed/above-substrate harvest hygiene.
- **Procedures**:
  - `procedures/establish-mustard-microgreens.md`: Two-step tray cleaning & sanitation, potable water hydration (zero raw manure), un-soaked stage-matched broadcasting, `2–3 d` weighted blackout (`~2–5 lb`), prompt dome removal within `1–2 d` of emergence, `150–250 µmol/m²/s` LED light + continuous fan + subirrigation.
  - `procedures/harvest-mustard-microgreens.md`: Pre-harvest mold/damping-off rejection gate, spicy cotyledon cut (`7–10 d`) vs. aired first-true-leaf cut (`10–15 d`), dry-canopy cut cleanly `0.5–1.5 cm` above substrate, unwashed `~4°C` crisper cold storage vs. immediate pre-eating rinse nuance.
- **Source registry (`sources/mustard-microgreens-research.md`)**: Indexes 22 inspected HTTP 200 sources (`USDA-ARS GRIN-Global`, `Penn State Extension`, `SDSU Extension`, `LSU AgCenter`, `UMD Extension`, `USU Extension`, `UF/IFAS EDIS`, `UNH Extension`, `FDA`, `Johnny's Selected Seeds`, and 4 open-access `Europe PMC` articles) and explains density/wash-timing disagreements cleanly.

## 10-Dimension Rubric Score

Applying the `microgreen-stage` rubric from `RUBRIC.md`:

| Dim | Concept | Max | Rating | Earned | Notes |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **I** | Identification & taxonomy | 10 | b (Strong) | 9.5 | Both *Brassica juncea* and *Sinapis alba* verified via USDA GRIN-Global (`id=7654`, `id=33963`) plus culinary cultivar examples and chemical pungency separation; mature crop and indoor-system links present. |
| **S** | Stage & food-safety separation | 10 | a (Exemplary) | 10.0 | Clearly separates cut microgreens from whole-consumed Subpart M sprouts (`FDA`/`UNH`), mature mustard greens, and treated field seed (`SDSU`/`PSU`); mandates potable water, two-step sanitation, and above-substrate cutting. |
| **F** | Formulation / establish & harvest procedures | 15 | b (Strong) | 13.5 | Complete, reproducible `establish-` and `harvest-` procedures with stage-matched grams/1020 flat, weight/blackout timing (`2–3 d`), `65–75°F` limits, and bottom-watering; lacks home vs. commercial *S. alba* direct flat mass trial data. |
| **C** | Cultivar & regional/method contrast | 5 | a (Exemplary) | 5.0 | Contrasts `'Garnet Giant'` (`8 g`, `12.5 d`), `'Ruby Streaks'` (`9.5 g`, `14.5 d`), `'Red Rain'` (`10–15 g`, `201 g`), and `'White Candy'` *S. alba* vs. dense USU schedules (`28 g`). |
| **Q** | Quantitative parameters & units | 10 | b (Strong) | 9.0 | Valid `quantity` blocks for tray sowing mass (`8–28 g`), blackout (`2–3 d`), temperature (`65–75°F`), and cotyledon harvest window (`7–10 d`), plus inline seed-count/yield figures. |
| **T** | Traceability & verified citations | 15 | a (Exemplary) | 15.0 | Every claim and footnote traces cleanly to inspected HTTP 200 primary sources with matching locators and zero unverified claims. |
| **D** | Diagnostics & failure modes | 10 | a (Exemplary) | 10.0 | Specific, actionable visual/olfactory separation of symmetrical root hairs vs. stem-climbing mold and *Pythium*/*Rhizoctonia* damping-off (`>75–77°F` + stagnant wetness), paired with strict discard-and-sanitize instruction. |
| **G** | Genuine gaps & non-fabrication | 5 | a (Exemplary) | 5.0 | No invented field trials or synthetic logs; explicitly states open evidence gaps in source registry and below. |
| **O** | OKF v0.2 structure & schema | 10 | a (Exemplary) | 10.0 | Valid frontmatter (`status: draft`, quoted `'0.2'`, `MIT`), unique claim anchors, matching `applies_to` links inside bundle, zero external bundle links. |
| **N** | Narrative quality & crop specificity | 10 | a (Exemplary) | 10.0 | Tight mustard-specific biology (mucilage no-soak rule, sinalbin vs. sinigrin, spicy cotyledon vs. frilled true-leaf cut). |

**Total: 97/100** (`I/S/F/C/Q/T/D/G/O/N`: `9.5/10/13.5/5/9/15/10/5/10/10`)

## Actionable Gaps (Next Research Targets)

1. **Missing fact**: Side-by-side `1020` tray dry-seed mass calibration (`10 g` vs. `16 g` vs. `22 g`) and `2 d` vs. `3 d` contact-weight tolerance specifically for large-seeded *Sinapis alba* on coir vs. hemp/cellulose pads -> **Affected decision**: fine-tuning weight/density when blending *S. alba* with small-seeded *B. juncea* in spicy mixes -> **Next evidence**: university extension trial or repeatable grower weight/yield record comparing single-species *S. alba* trays against *B. juncea* across `7–10 d` cotyledon harvests.
2. **Missing fact**: Standardized chlorine or peroxyacetic acid food-grade tray dwell times verified for home vs. small-farm plastic flat reuse without warping -> **Affected decision**: repeatable 2-step sanitization dosing across plastic vs. stainless harvest bins -> **Next evidence**: university produce-safety SOP sheet specifying food-contact sanitizer ppm/dwell curves on HDPE/polystyrene 1020 trays.

## Validation Check Record

- Passed `audit_crop.py` and full bundle validation (`check_bundle.py`) with exit code 0 on the final edited OKF v0.2 files.
