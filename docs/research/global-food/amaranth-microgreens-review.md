# Amaranth Microgreens Knowledge Review

**Crop slug**: `amaranth-microgreens` (`microgreen-stage`)  
**Botanical taxa**: *Amaranthus tricolor* L. ('Garnet Red', 'Red Aztec', 'Bicolor') and *Amaranthus cruentus* L. (e.g., cv. 'Asteca')  
**Parent crop links**: `leaf-amaranth.md`, `grain-amaranth.md`  
**Bundle files covered**:
- `skills/steelthumb-almanac/references/crops/amaranth-microgreens.md`
- `skills/steelthumb-almanac/references/procedures/establish-amaranth-microgreens.md`
- `skills/steelthumb-almanac/references/procedures/harvest-amaranth-microgreens.md`
- `skills/steelthumb-almanac/references/sources/amaranth-microgreens-research.md`

## Coverage Walk

The OKF v0.2 collection documents culinary *Amaranthus* microgreens with clear separation from mature outdoor [leaf amaranth](../../../skills/steelthumb-almanac/references/crops/leaf-amaranth.md) and [grain amaranth](../../../skills/steelthumb-almanac/references/crops/grain-amaranth.md). The crop profile anchors ultra-fine dry-only seeding (0.75 to 0.78 g/1,000 seeds; ~670,200 seeds/lb in 'Bicolor'), warm 70 to 75 °F root-zone targets to outpace *Pythium* below 68 °F, prompt 1 to 2 day post-emergence dome removal paired with early bottom watering and high horizontal airflow, and the genuine system-level split between 9 to 12 DAS vertical-farm cotyledon harvests and 16 to 25 d soil-tray harvests targeting second-true-leaf recovery of lagging understory stems. Establishing and harvest procedures convert those claims into bench workflows, including plain-water biomass penalties (~62% loss at 0.3 dS/m in inert foam) balanced against high-nitrate (>2,500 mg/kg FW) moderation, fragile dry-clean cutting ~5 mm above foam/media, and US FDA Produce Safety Rule separation from sprouts.

## 10-Dimension Microgreen Rubric

Rating tuple: **9/9/13/4/9/13/9/5/9/8** (**88/100**)

| Dim | Criterion | Score | Max | Assessment |
| :--- | :--- | ---: | ---: | :--- |
| **I** | Identity & Stage Separation | 9 | 10 | USDA GRIN *A. tricolor* + *A. cruentus* verified; parent crop links and cultivar examples well separated (-1 for commercial seed-lot taxonomic mixing on some retail 'Garnet' bags). |
| **S** | Substrate, Thermal & Airflow Fit | 9 | 10 | Covers 75:25 coir:vermiculite, peat/compost trays, phenolic foam, 70–75 °F / 25 °C targets, blue LED response, and stem-collar drying airflow. |
| **F** | Food Safety & Pathology Rigor | 13 | 15 | Strong *Pythium* threshold coverage, untreated-seed hygiene, dry-harvest fragility, and FSMA context (-2 for thin amaranth-specific chilled shelf-life decay data). |
| **C** | Cultivar Contrast | 4 | 5 | Compares 'Garnet Red', 'Red Aztec', 'Bicolor', and *A. cruentus* 'Asteca' across seed size, pace, pigment, and vigor. |
| **Q** | Quantitative Anchor Precision | 9 | 10 | Exact 0.75–0.78 g/1,000, 7.5 g/1020, 7.5–8 seeds/cm2, 67–70 g/m2, 0.70–1.36 kg/m2, EC 1.0–2.0 dS/m, Mg 20.17 g/kg DW, and NO3- >2,500 mg/kg FW values. |
| **T** | Procedural Actionability | 13 | 15 | Clear dry-broadcast seeding, light-only pre-emergence misting, early dome lift, bottom/sub-root watering, and 5 mm dry shear (-2 for grower variance in light lid weighting). |
| **D** | Diagnostics & Triage | 9 | 10 | Distinguishes white taproot root hairs from *Pythium* webbing/pinched collars, dormant low-germ lots (`G75 > 14 d`) from rot, and understory emergence lag. |
| **G** | Gap & Conflict Honesty | 5 | 5 | Preserves 9–12 d VF vs 16–25 d soil-tray conflict, plain water vs fertigation nitrate tradeoff, and dormant seed-lot outlier cleanly. |
| **O** | Observation & Citation Traceability | 9 | 10 | All claims cross-linked 1:1 to HTTP 200 primary extension, seed-trial, or peer-reviewed sources with locators. |
| **N** | Nutrition, Quality & Cautions | 8 | 10 | Quantifies betalains, high Mg, and >2,500 mg/kg FW nitrate caution (-2 for missing cotyledon-stage soluble oxalate curves). |

## Actionable Gaps (Next Research Targets)

- Quantify postharvest chilled storage curves (respiration, betalain loss, mushing incidence over days 1 to 10 at 4–5 °C) specifically for *A. tricolor* microgreens.
- Add peer-reviewed cotyledon-stage soluble vs. total oxalate assays across *A. tricolor* and *A. cruentus* cultivars to calibrate raw juice moderation alongside nitrate levels.
- Evaluate biological seed/drench suppressants vs. airflow-only *Pythium* control under suboptimal (`65–68 °F`) home propagation temperatures.

## Validation Check Record

- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py mizuna-microgreens komatsuna-microgreens amaranth-microgreens buckwheat-microgreens` — PASS (exit code 0).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — PASS (exit code 0; structural checks only).
