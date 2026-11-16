# Mizuna Microgreens Knowledge Review

**Crop slug**: `mizuna-microgreens` (`microgreen-stage`)  
**Botanical taxon**: *Brassica rapa* L. subsp. *nipposinica* (L. H. Bailey) Hanelt (Mizuna Group)  
**Parent crop link**: `mizuna.md`  
**Bundle files covered**:
- `skills/steelthumb-almanac/references/crops/mizuna-microgreens.md`
- `skills/steelthumb-almanac/references/procedures/establish-mizuna-microgreens.md`
- `skills/steelthumb-almanac/references/procedures/harvest-mizuna-microgreens.md`
- `skills/steelthumb-almanac/references/sources/mizuna-microgreens-research.md`

## Coverage Walk

The OKF v0.2 bundle frames culinary mizuna microgreens distinctly from outdoor multi-cut [mizuna](../../../skills/steelthumb-almanac/references/crops/mizuna.md). The crop profile establishes dry unsoaked sowing (`1.72–2.025 g/1,000 seeds`, `236.8k–300k seeds/lb`), ultra-fast germination (`~36 h to 3 d`), a tight 2–3 day blackout limit with prompt un-doming, bottom watering, and airflow to keep dense stands free of damping-off, plus the crisp decision boundary between `7–10 d` mild high-phenolic cotyledons and `10–16 d` true-leaf yields (`+80.1%` FW increase by `12 DAS`) alongside stronger isothiocyanate spice. It also pairs compost-blend nitrate limits (`50:50` safe vs `75:25` exceeding EU caps by `30%`) with Di Gioia's `4,602 mg/kg FW` nitrate alert.

## 10-Dimension Microgreen Rubric

Rating tuple: **9/9/13/5/9/14/9/5/9/9** (**91/100**)

| Dim | Criterion | Score | Max | Assessment |
| :--- | :--- | ---: | ---: | :--- |
| **I** | Identity & Stage Separation | 9 | 10 | USDA GRIN taxon 319651 verified; clean link to mature `mizuna.md` (-1 for syn. *var. japonica* synonymy across older papers). |
| **S** | Substrate, Thermal & Airflow Fit | 9 | 10 | Covers peat/coir, 50:50 vs 75:25 agro-compost boundaries, 70–75 °F emergence, 16–24 h LED tolerance, and damp-off airflow control. |
| **F** | Food Safety & Pathology Rigor | 13 | 15 | Strong *Pythium*/damp-off humidity management, clean dry-cut hygiene, and FSMA Produce Safety Rule distinction (-2 for lacking mizuna-specific chilled clamshell decay days). |
| **C** | Cultivar Contrast | 5 | 5 | Contrasts green ('2883MG', '4546M', 'Greens', 'America') vs spicy red/F1 ('Red 5343M', 'Red Empire F1') in seed count, flavor, and yield. |
| **Q** | Quantitative Anchor Precision | 9 | 10 | Exact 1.72–2.025 g/1,000, 9.5–15 g/tray, 3–7 seeds/cm2, 176.5 g/tray / 10 oz/1020, 1.03–3.52 kg/m2, +80.1% S1-S2 gain, and 2,856–4,602 mg/kg NO3-. |
| **T** | Procedural Actionability | 14 | 15 | Unambiguous no-soak broadcast, 2–3 d short blackout, prompt dome lift/bottom water, 7–10 d vs 10–16 d cut decision, and clean above-collar shear. |
| **D** | Diagnostics & Triage | 9 | 10 | Separates crisp white root hairs from cobwebbed damp-off collapse and ties nitrate overshoots to heavy compost blends. |
| **G** | Gap & Conflict Honesty | 5 | 5 | Openly preserves mild cotyledon vs spicy true-leaf biomass conflict, compost ratio nitrate cliff, and missing postharvest storage assays. |
| **O** | Observation & Citation Traceability | 9 | 10 | Every claim and quantity directly traced to HTTP 200 primary extension, seed-house, or peer-reviewed studies. |
| **N** | Nutrition, Quality & Cautions | 9 | 10 | Quantifies ascorbate (`119.3 mg/kg FW`), phenolics (`1,933 ug/g DW`), Ca (`25.56 g/kg DW`), ITC volatiles, and species-high nitrate accumulation warning. |

## Actionable Gaps (Next Research Targets)

- Test 2-to-3-day pre-harvest plain-water leaching or low-nitrate rinse schedules specifically on high-accumulating green mizuna cultivars to verify nitrate drop before cut.
- Measure multi-day refrigerated shelf-life respiration, yellowing, and allyl/3-butenyl ITC flavor persistence between green and purple-red mizuna microgreens.

## Validation Check Record

- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py mizuna-microgreens komatsuna-microgreens amaranth-microgreens buckwheat-microgreens` — PASS (exit code 0).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — PASS (exit code 0; structural checks only).
