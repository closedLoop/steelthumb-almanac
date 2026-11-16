# Jaboticaba Initial Research Review

Author review (`w3-c8-myrtaceae-averrhoa-acerola`), 2026-11-14. OKF v0.2 collection for `jaboticaba` (*Plinia cauliflora* complex), combining current UF/IFAS HS1519 (2026), UF Gardening Solutions, Morton (1987), Singapore NParks, USDA GRIN, UH-CTAHR postharvest/propagation guides, and PMC7582703.

## Narrative Walk and Synthesis

- **Taxonomic & Cultivar Alignment**: Reconciles North American extension grouping (*Plinia cauliflora* / *Myrciaria cauliflora*) with modern Brazilian *Plinia* cultivar taxonomy (`'Sabará'` *P. jaboticaba*, `'Paulista'` *P. cauliflora*, `'ESALQ'` *P. phitrantha*, `'Red Hybrid'` *P. cauliflora × aureana*), directly linking the 8–15 year seed juvenile delay against 3–5 year precocious hybrids and grafted/layered stock.
- **Acidic Soil & Irrigation Physiology**: Captures the tight ecological link between shallow surface feeder roots, acidic target pH (**5.0–6.0** per HS1519; stunting on unamended calcareous limestone), non-saline steady drip moisture triggering dry-season trunk bloom flushes, and rust breakout when flowering coincides with heavy rains. Also preserves Ackerman's warning against excess chelated Zn/Mn in container media.
- **1–3 Day Fermentation Bottleneck**: Integrates UF/IFAS (1–2 d room, 3–4 d refrigerated) and UH-CTAHR F_N-36 guidelines (2–3 layer vented clamshells, cold-water wash, field pre-chill adding >1 week) alongside Morton's peeling advice for high-tannin skins in wine/jam/juice.

## Entity Rubric (`I/S/F/C/Q/T/D/G/O/N`)

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Crop (`jaboticaba.md`)](../../../skills/steelthumb-almanac/references/crops/jaboticaba.md) | 5/14/10/9/9/9/9/10/10/10 | 38.0 | 37.0 | 20.0 | 95.0 | (-1 S, -1 C, -3 Usefulness) Reconciled FL vs Brazil *Plinia* naming; need multi-cultivar nematode susceptibility beyond `'Sabará'`. |
| [Establish (`establish-jaboticaba.md`)](../../../skills/steelthumb-almanac/references/procedures/establish-jaboticaba.md) | 5/14/9/10/9/10/9/10/10/10 | 38.0 | 38.0 | 20.0 | 96.0 | (-1 S, -1 F, -2 Usefulness) Quantify container acidification buffer schedules for alkaline well water and adult tree fertilization rates. |
| [Harvest (`harvest-jaboticaba.md`)](../../../skills/steelthumb-almanac/references/procedures/harvest-jaboticaba.md) | 5/14/10/9/10/9/9/10/10/10 | 38.0 | 38.0 | 20.0 | 96.0 | (-1 S, -1 C, -2 Usefulness) Add target cold-chain storage °C and Brix harvest index across dark vs scarlet/white cultivars. |
| [Sources (`jaboticaba-research.md`)](../../../skills/steelthumb-almanac/references/sources/jaboticaba-research.md) | 5/14/10/10/9/9/9/10/10/10 | 39.0 | 37.0 | 20.0 | 96.0 | (-1 S, -3 Usefulness) Eight HTTP 200 sources verified; long-term container substrate pH trials remain open. |

## Validation

Passed `audit_crop.py surinam-cherry jaboticaba acerola starfruit bilimbi` (exit 0) alongside `check_bundle.py` structural checks in both the canonical bundle and an isolated standalone copy. No field reports or `verified` status invented.
