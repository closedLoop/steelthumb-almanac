# Cabbage microgreens — Evidence & Rubric Review

Crop slug: `cabbage-microgreens` (`microgreen-stage` entity role)
Cluster: `w5-c1-brassica-microgreens-core`

## Bundle coverage walk

- **Crop profile (`skills/steelthumb-almanac/references/crops/cabbage-microgreens.md`)**: Establishes *Brassica oleracea* var. *capitata* (`f. rubra` red/purple cabbage), cross-links mature [cabbage](../../../skills/steelthumb-almanac/references/crops/cabbage.md) plus sibling Brassica microgreens, contrasts slightly denser compact seeding (`10.5–15 g/1020` vs. `8 g` broad mustard) and higher phytonutrient density vs. mature heads (`2x` total GSLs, high anthocyanins/β-carotene), separates cut microgreens from Subpart M sprouts and nursery fungicide practices, and enforces bright light + damping-off airflow rules.
- **Procedures**:
  - `procedures/establish-cabbage-microgreens.md`: Two-step tray sanitation, sterile media + potable water (zero manure), dry slightly denser sow (`10.5–15 g` 1st-true-leaf up to `18–28 g` fan-cooled cotyledon cuts), `2–3 d` weighted dark germination, prompt dome removal (`<=1–2 d` post-germ), immediate bright Red+Blue LED light for crimson-purple stems, `65–75°F` ceiling (`<77°F`), horizontal airflow, and bottom watering.
  - `procedures/harvest-cabbage-microgreens.md`: Dry lower-canopy pause (`8–12 h`), damping-off pinched-collar & ascending mold discard gate, `10–15 d` crimson-stem cut (`0.5–1.5 cm` above substrate), and unwashed `~4°C` cold storage.
- **Source registry (`sources/cabbage-microgreens-research.md`)**: Indexes 23 inspected HTTP 200 sources (`USDA GRIN`, `Johnny's`, `PSU`, `SDSU`, `LSU`, `UMD`, `USU`, `UF/IFAS`, `UNH`, `FDA`, and 6 `Europe PMC` papers), highlights the raw-microgreen vs. nursery-fungicide conflict explicitly, and documents home-rack anthocyanin PPFD calibration gaps.

## 10-Dimension Rubric Score

Applying the `microgreen-stage` rubric from `RUBRIC.md`:

| Dim | Concept | Max | Rating | Earned | Notes |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **I** | Identification & taxonomy | 10 | a (Exemplary) | 10.0 | Exact GRIN taxon (`Brassica oleracea` var. `capitata`, `id=7672`), red/purple `f. rubra` culinary cultivars (`2230M`, `'Krishna'`), and clean parent/sibling cross-links. |
| **S** | Stage & food-safety separation | 10 | a (Exemplary) | 10.0 | Explicitly separates cut microgreens from FSMA Subpart M sprouts (`FDA`/`UNH`) and nursery fungicide-treated cabbage seed (`psu-damping` contradiction resolved). |
| **F** | Formulation / establish & harvest procedures | 15 | b (Strong) | 14.0 | Tight tray prep, slightly denser sow rates, weighted blackout (`2–3 d`), bright anthocyanin lighting, `<77°F` airflow damping-off rules, and clean `0.5–1.5 cm` above-substrate harvest. |
| **C** | Cultivar & regional/method contrast | 5 | a (Exemplary) | 5.0 | Contrasts Johnny's (`10.5 g / 8.5 oz / 13.5 d`) vs. PSU (`10–15 g / 106.1 g / 2 wk`) vs. USU intensive density (`28 g`), and compares compact cabbage sow density against mustard (`8 g`) and kale (`10 g`). |
| **Q** | Quantitative parameters & units | 10 | b (Strong) | 9.0 | Valid `quantity` ranges for sow mass (`10.5–28 g`), blackout (`2–3 d`), air temperature (`65–75°F`), and harvest (`10–15 d`), alongside anthocyanin (`240–300 mg/100 g DW`), GSL (`17.2 vs. 8.3`), and PPFD dry-weight gains (`+69%`). |
| **T** | Traceability & verified citations | 15 | a (Exemplary) | 15.0 | Full claim-level provenance across 23 verified HTTP 200 sources with matching locators and footnotes. |
| **D** | Diagnostics & failure modes | 10 | a (Exemplary) | 10.0 | Distinguishes dim-light pale washed-out legginess from vibrant crimson stems, white surface root hairs from stem-climbing mold, and pinched dark damping-off collars (`>75–77°F` + stagnant damp mats) with strict discard guidance. |
| **G** | Genuine gaps & non-fabrication | 5 | a (Exemplary) | 5.0 | Preserves PSU/Johnny's vs. nursery fungicide conflict and flags missing rack-level PPFD-vs-anthocyanin threshold curves honestly. |
| **O** | OKF v0.2 structure & schema | 10 | a (Exemplary) | 10.0 | Valid OKF v0.2 metadata (`status: draft`, `'0.2'`, `MIT`), unique claim anchors, linked `applies_to` relations, and zero links escaping the bundle. |
| **N** | Narrative quality & crop specificity | 10 | a (Exemplary) | 10.0 | Focused sharply on anthocyanin stem coloration under blue-rich high light, compact `~4.8 cm` canopy density, and elevated damping-off discipline. |

**Total: 98/100** (`I/S/F/C/Q/T/D/G/O/N`: `10/10/14/5/9/15/10/5/10/10`)

## Actionable Gaps (Next Research Targets)

1. **Missing fact**: Side-by-side home shop-light vs. calibrated LED (`100` vs. `250` vs. `400 µmol/m²/s`) PPFD dose-response measurements specifically tracking red cabbage hypocotyl anthocyanin saturation and compactness without tip scorch -> **Affected decision**: fixture hanging height and blue-LED spectrum choice for vibrant purple-crimson stems -> **Next evidence**: controlled microgreen lighting trial reporting anthocyanin concentration and fresh yield per `1020` tray across PPFD steps.
2. **Missing fact**: Direct trial quantifying damping-off incidence across `10.5 g`, `15 g`, and `22 g` red cabbage `1020` sow rates under varying fan speeds at `72°F` vs. `78°F` -> **Affected decision**: safe maximum density ceiling in uncooled summer propagation spaces -> **Next evidence**: replicated university extension pathology or grower tray-loss trial.

## Validation Check Record

- Passed `audit_crop.py` and full bundle validation (`check_bundle.py`) with exit code 0 on the final edited OKF v0.2 files.
