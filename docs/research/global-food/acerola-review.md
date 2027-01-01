# Acerola Initial Research Review

Historical assessment; its rating notation does not conform to the current rubric. See the [harvest repair review](acerola-harvest-repair-review.md) for the replacement harvest assessment and unresolved collection review. The [identity and establishment repair](acerola-establishment-repair-review.md) provides the later cultivation assessment. The original record below is retained, not re-certified.

Author review (`w3-c8-myrtaceae-averrhoa-acerola`), 2026-11-14. OKF v0.2 collection for `acerola` (*Malpighia emarginata* DC.), integrating USDA GRIN taxonomy, Julia Morton's cultivation/postharvest monograph, UF/IFAS FPS-390, Singapore NParks, World Agroforestry 4.0, UH-CTAHR F_N-36/F_N-49, and PMC9902769 root-knot nematology.

## Narrative Walk and Synthesis

- **Botanical Synonym Reconciliation**: Clarifies why UF/IFAS FPS-390, NParks, and World Agroforestry index Barbados cherry under *M. glabra* / *M. punicifolia* while GRIN and UH-CTAHR assign cultivated acerola to *Malpighia emarginata*.
- **Root Health & Liming**: Separates root-knot (*Meloidogyne incognita*, *M. enterolobii*) and burrowing (*Radopholus similis*) nematode decline on sandy sites from acid-soil root suppression below pH 5.5 (improved to 6.5 by deep liming >=20 cm) and calcareous micronutrient deficiencies (foliar Cu/Zn/Mn).
- **Operational Ergonomics & Postharvest Safety**: Highlights protective gloves and long sleeves for fine irritating shoot hairs, stage-split harvesting (orange-red processing for peak vitamin C and handling vs. almost-red fresh dessert), <=2-layer clamshells cooled within 3 hours without water tanks, and the Curaçao pediatric stone-obstruction warning.

## Entity Rubric (`I/S/F/C/Q/T/D/G/O/N`)

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Crop (`acerola.md`)](../../../skills/steelthumb-almanac/references/crops/acerola.md) | 5/13/10/10/9/9/9/10/10/10 | 38.0 | 37.0 | 20.0 | 95.0 | (-2 S, -3 Usefulness) Clarifies `M. emarginata` vs `M. glabra` usage; need commercial nematode-resistant rootstock clone data. |
| [Establish (`establish-acerola.md`)](../../../skills/steelthumb-almanac/references/procedures/establish-acerola.md) | 5/13/10/9/9/9/10/10/10/10 | 37.0 | 38.0 | 20.0 | 95.0 | (-2 S, -1 C, -2 Usefulness) Reconcile Florida limestone micronutrient spray rates and confirm modern Brazilian `BRS` nematode trials. |
| [Harvest (`harvest-acerola.md`)](../../../skills/steelthumb-almanac/references/procedures/harvest-acerola.md) | 5/14/10/10/9/9/9/10/10/10 | 39.0 | 37.0 | 20.0 | 96.0 | (-1 S, -3 Usefulness) Add target post-cool °C range (beyond legacy 7.2 °C / -12.2 °C benchmarks) and cultivar Brix windows. |
| [Sources (`acerola-research.md`)](../../../skills/steelthumb-almanac/references/sources/acerola-research.md) | 5/14/10/10/9/9/9/10/10/10 | 39.0 | 37.0 | 20.0 | 96.0 | (-1 S, -3 Usefulness) Eight HTTP 200 sources verified; modern open-access cultivar rootstock screening trials remain open. |

## Validation

Passed `audit_crop.py surinam-cherry jaboticaba acerola starfruit bilimbi` (exit 0) alongside `check_bundle.py` structural checks in both the canonical bundle and an isolated standalone copy. No field reports or `verified` status invented.
