# Bilimbi Initial Research Review

Author review (`w3-c8-myrtaceae-averrhoa-acerola`), 2026-11-14. OKF v0.2 collection for `bilimbi` (*Averrhoa bilimbi* L.), pairing classical botanical/postharvest sources with BMJ Case Reports (PMC8728385) nephrotoxicity and neurotoxicity clinical evidence.

## Narrative Walk and Synthesis

- **Clinical Renal & Oxalate Safeguards**: Highlights that *A. bilimbi* carries **even higher oxalic acid (`0.8–7.3 mg/g`)** than *A. carambola* and induces **both acute calcium-oxalate nephropathy (AKI) in healthy kidneys** (after concentrated juice, ~1 kg fruit loads, or empty-stomach ingestion lacking gut Ca/Mg) **and fatal caramboxin-class neurotoxicity in CKD/dialysis patients** (intractable hiccups, confusion, status epilepticus, where peritoneal dialysis fails). Frames culinary preparation strictly around diluted/soaked condiment, curry, chutney, and brine-pickle use rather than folk juice tonics.
- **Propagation Source Disagreement Preserved**: Explicitly contrasts Julia Morton's report (poor budding/grafting success aside from Wester's shield-budding, making seed and Indonesian air-layering standard) against UH-CTAHR `F_N-49` Table 1 rating grafting as common (`XX`) alongside seed (`X`) and air-layering (`X`).
- **Fragile Harvest & Dehydration Pathway**: Captures `F_N-36` dark-green pick, <=2–3 layer vented clamshells in field coolers (~1 wk), and slicing/dehydrating for soup/curry reconstitution.

## Entity Rubric (`I/S/F/C/Q/T/D/G/O/N`)

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Crop (`bilimbi.md`)](../../../skills/steelthumb-almanac/references/crops/bilimbi.md) | 5/13/10/10/9/9/9/10/10/10 | 38.0 | 37.0 | 20.0 | 95.0 | (-2 S, -3 Usefulness) Clarifies sour culinary role vs toxic juicing; formal field fertilizer/yield curves and sweet-clone sources lacking. |
| [Establish (`establish-bilimbi.md`)](../../../skills/steelthumb-almanac/references/procedures/establish-bilimbi.md) | 5/12/9/10/9/9/9/9/10/10 | 36.0 | 36.0 | 20.0 | 92.0 | (-3 S, -1 F, -4 Usefulness) Quantify tree spacing, NPK schedules, and Hawaii grafting scion/rootstock protocol resolving Morton vs CTAHR disagreement. |
| [Harvest (`harvest-bilimbi.md`)](../../../skills/steelthumb-almanac/references/procedures/harvest-bilimbi.md) | 5/14/10/10/9/10/9/10/10/10 | 39.0 | 38.0 | 20.0 | 97.0 | (-1 S, -2 Usefulness) Quantify oxalate/CBX reduction during overnight soak, boiling, or 3-month brine pickling. |
| [Sources (`bilimbi-research.md`)](../../../skills/steelthumb-almanac/references/sources/bilimbi-research.md) | 5/14/10/10/9/9/9/10/10/10 | 39.0 | 37.0 | 20.0 | 96.0 | (-1 S, -3 Usefulness) Seven HTTP 200 sources verified; horticultural cultivation trials remain markedly thinner than carambola. |

## Validation

Passed `audit_crop.py surinam-cherry jaboticaba acerola starfruit bilimbi` (exit 0) alongside `check_bundle.py` structural checks in both the canonical bundle and an isolated standalone copy. No field reports or `verified` status invented.
