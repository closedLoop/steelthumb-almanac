# Kale microgreens — Evidence & Rubric Review

Crop slug: `kale-microgreens` (`microgreen-stage` entity role)
Cluster: `w5-c1-brassica-microgreens-core`

## Bundle coverage walk

- **Crop profile (`skills/steelthumb-almanac/references/crops/kale-microgreens.md`)**: Separates *Brassica napus* (`'Red Russian'`) from *Brassica oleracea* (`'Toscano'`/`'Lacinato'`), cross-links mature [kale](../../../skills/steelthumb-almanac/references/crops/kale.md) plus sibling Brassica microgreens, distinguishes cut microgreens from whole-consumed Subpart M sprouts and field kale, and synthesizes bottom-watering, airflow, and root-hair/mold controls.
- **Procedures**:
  - `procedures/establish-kale-microgreens.md`: Two-step tray sanitation, potable water without raw manure, un-soaked broadcasting (`10–15 g` 1st-true-leaf vs. `28 g` USU fast cut), `1–3 d` cover with initial `2–5 lb` contact weight, strict post-emergence bottom-watering to keep hypocotyls dry, `65–75°F` airflow, and `150–250 µmol/m²/s` Red+Blue LEDs.
  - `procedures/harvest-kale-microgreens.md`: Pre-cut dry-collar & mold screen, expanded-cotyledon to emerging 1st-true-leaf cut (`8–15 d`), sanitized `0.5–1.5 cm` above-substrate shear, and `~4°C` unwashed cold storage (with optional low-level lit display storage findings).
- **Source registry (`sources/kale-microgreens-research.md`)**: Documents 22 inspected HTTP 200 sources (`USDA-ARS GRIN-Global`, `USU`, `PSU`, `SDSU`, `UMD`, `LSU`, `UF/IFAS`, `UNH`, `FDA`, `Johnny's`, and 4 open-access `Europe PMC` studies) and flags cultivar nomenclature and trial-density gaps.

## 10-Dimension Rubric Score

Applying the `microgreen-stage` rubric from `RUBRIC.md`:

| Dim | Concept | Max | Rating | Earned | Notes |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **I** | Identification & taxonomy | 10 | a (Exemplary) | 10.0 | Correctly separates *B. napus* (`id=7661`, Red Russian) and *B. oleracea* var. *viridis*/`acephala` (`id=7679`, Toscano/Lacinato) while noting EPMC taxonomic labeling variation. |
| **S** | Stage & food-safety separation | 10 | a (Exemplary) | 10.0 | Untreated food-grade seed, FSMA Subpart M vs. covered produce cut boundary, potable water, manure exclusion, and above-substrate harvest clearly enforced. |
| **F** | Formulation / establish & harvest procedures | 15 | b (Strong) | 13.5 | Complete dry-hypocotyl subirrigation, weighted cover (`1–3 d`), airflow, and harvest stage windows (`8–15 d`); cultivar-level oz/tray missing for standalone Toscano in Johnny's trial sheet. |
| **C** | Cultivar & regional/method contrast | 5 | a (Exemplary) | 5.0 | Compares `'Red Russian'` (`10 g / 11 oz`, PSU `154.6 g`) vs. `'Toscano'` (`10.5 g / 13 d`, PSU `117.9 g`) and Johnny's/PSU spacing vs. USU intensive `28 g` protocol. |
| **Q** | Quantitative parameters & units | 10 | b (Strong) | 9.0 | Valid `quantity` specs for sow mass (`10–28 g/flat`), cover days (`1–3 d`), ambient temperature (`65–75°F`), and harvest days (`8–15 d`), plus LED PPFD and cultivar yield data. |
| **T** | Traceability & verified citations | 15 | a (Exemplary) | 15.0 | Full claim-to-locator traceability across 22 verified HTTP 200 sources with matching footnotes and zero unverified claims. |
| **D** | Diagnostics & failure modes | 10 | a (Exemplary) | 10.0 | Dry-collar check against overhead splash, *Pythium*/*Rhizoctonia* damping-off limits (`>75–77°F`), and white root hairs vs. ascending fungal mold with mandatory tray discard. |
| **G** | Genuine gaps & non-fabrication | 5 | a (Exemplary) | 5.0 | Honest separation of cultivar-specific unknowns and EPMC stage transferability (note `PMC13529345` ran to `35 dpi` leafy kale). |
| **O** | OKF v0.2 structure & schema | 10 | a (Exemplary) | 10.0 | Valid OKF v0.2 YAML (`status: draft`, `'0.2'`, `MIT`), unique anchors, matched `applies_to` links, zero escaping bundle links. |
| **N** | Narrative quality & crop specificity | 10 | a (Exemplary) | 10.0 | Tailored to mild-sweet glaucous kale hypocotyl care, peak microgreen-stage glucosinolates, and Red Russian vs. Toscano vigor contrast. |

**Total: 97.5/100** (`I/S/F/C/Q/T/D/G/O/N`: `10/10/13.5/5/9/15/10/5/10/10`)

## Actionable Gaps (Next Research Targets)

1. **Missing fact**: Standardized 1020 fresh-weight yield distributions comparing *B. napus* `'Red Russian'` vs. *B. oleracea* `'Toscano'`/`'Lacinato'` across equal `10 g`, `18 g`, and `28 g` dry-seed densities -> **Affected decision**: balancing tray counts when planning mild Brassica salad blends -> **Next evidence**: controlled extension or farm-trial log holding substrate, watering, and PPFD equal across both species.
2. **Missing fact**: Exact PPFD threshold (`µmol/m²/s`) and blue-light fraction required to maintain rose-violet stem color in `'Red Russian'` without triggering toughened fibrous stems after Day `12` -> **Affected decision**: shelf spacing on low-wattage home LED racks vs. high-output racks -> **Next evidence**: factorial microgreen-only LED trial measuring hypocotyl anthocyanins and sensory tenderness at Days `8–14`.

## Validation Check Record

- Passed `audit_crop.py` and full bundle validation (`check_bundle.py`) with exit code 0 on the final edited OKF v0.2 files.
