# Starfruit Initial Research Review

Author review (`w3-c8-myrtaceae-averrhoa-acerola`), 2026-11-14. High-depth OKF v0.2 collection for `starfruit` (*Averrhoa carambola* L.) combining 11 HTTP 200 horticultural, extension, postharvest, and peer-reviewed renal toxicology sources.

## Narrative Walk and Synthesis

- **Clinical Safety Foregrounded**: Separates the two distinct toxicological hazards—soluble oxalic acid causing acute calcium-oxalate nephropathy even in normal kidneys after fasting/large/juice loads, and **caramboxin (CBX)** causing fatal encephalopathy in CKD/ESRD patients even in small doses (including cases where a prior single serving caused no recognized symptoms and peritoneal dialysis failed).
- **Rootstock, Chlorosis, and Wind Management**: Encodes UF/IFAS MG269 calcareous soil guidance (`'Golden Star'` rootstocks outperforming `'Arkin'` at pH > 7, calcareous-grade chelated iron soil drenches, 4–6× foliar Zn/Mn), windbreak and <=12 ft annual storm-pruning targets, and the flood-tolerance regional disagreement (`NParks`/`Morton` no-flooding warning vs. `UF/IFAS` 2–10 d mature survival).
- **Crisp Harvest & Stem-Down Logistics**: Captures Hawaii CTAHR `F_N-36` golden-with-10–20%-green-rib harvest, `'Kary'` cluster thinning, single-layer stem-down foam packing, and Morton's 10 °C (4 wk) to 21.1 °C (2 wk) storage curve.

## Entity Rubric (`I/S/F/C/Q/T/D/G/O/N`)

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Crop (`starfruit.md`)](../../../skills/steelthumb-almanac/references/crops/starfruit.md) | 5/15/10/10/10/9/10/9/10/10 | 40.0 | 38.0 | 20.0 | 98.0 | (-2 Usefulness) Quantified CBX content across named sweet vs sour cultivars and safe dose ceilings remain unknown clinically. |
| [Establish (`establish-starfruit.md`)](../../../skills/steelthumb-almanac/references/procedures/establish-starfruit.md) | 5/14/10/10/10/10/10/9/10/10 | 39.0 | 39.0 | 20.0 | 98.0 | (-1 S, -1 Usefulness) Specific chelated Fe chemical species ratios (e.g. Fe-EDDHA formulations) and greenhouse container volumes stay open. |
| [Harvest (`harvest-starfruit.md`)](../../../skills/steelthumb-almanac/references/procedures/harvest-starfruit.md) | 5/15/10/9/10/10/9/10/10/10 | 39.0 | 39.0 | 20.0 | 98.0 | (-1 C, -1 Usefulness) Separate early shipping green-yellow pick (`Morton`) vs 10–20% green-rib local market pick (`CTAHR`); Brix targets per clone incomplete. |
| [Sources (`starfruit-research.md`)](../../../skills/steelthumb-almanac/references/sources/starfruit-research.md) | 5/15/10/10/9/10/9/10/10/10 | 40.0 | 38.0 | 20.0 | 98.0 | (-2 Usefulness) Eleven HTTP 200 primary sources verified; cultivar-level CBX assay gap explicitly logged. |

## Validation

Passed `audit_crop.py surinam-cherry jaboticaba acerola starfruit bilimbi` (exit 0) alongside `check_bundle.py` structural checks in both the canonical bundle and an isolated standalone copy. No field reports or `verified` status invented.
