# Cashew

Wave 3 OKF v0.2 crop knowledge collection (`status: draft`) built from USDA ARS GRIN-Global taxonomy (`id=3060`), FAO *Integrated Production Practices of Cashew in India*, FAO *Minor Oil Crops* thermal shelling specs, FAO *Nandi* nutritional/CNSL baselines, Embrapa Tropical Agroindustry anacardic-acid research, clinical/occupational CNSL burn and fume toxicology (`PMC4759998`, `PMC11606556`), Gutiérrez-Paz et al. (2024, `PMC11311269`) cashew apple postharvest physiology, and Mattison (2017, USDA ARS) allergen persistence studies.

## Coverage Walkthrough

- **Crop overview (`crops/cashew.md`)**: Profiles drought-hardy *Anacardium occidentale* establishment via clonal softwood grafting (`70%` take vs wind-prone air-layers) on deep poor/sloping well-drained soils (`60 × 60 × 60 cm` pits, `>=5 cm` graft union clearance, `7.5 × 7.5 m` to `8 × 8 m` or `10 × 5 m` spacing), canopy shaping (`0.75–1.0 m` clean trunk, `4–5 m` top, `10%` Bordeaux paste, `500:125:125 g NPK`), dual opposite harvest organs (non-climacteric cashew apple `~90%` weight/`>80%` water vs dry `<=8–9%` raw nut), and a prominent **CRITICAL SAFETY** warning forbidding biting/cracking raw shells or indoor roasting due to caustic urushiol-related CNSL (`~60%+` anacardic acids + cardol).
- **Establishment (`procedures/establish-cashew.md`)**: Details softwood-graft stock verification, drainage selection, spacing layouts, `>=5 cm` graft height, single-trunk `0.75–1.0 m` shaping, `4–5 m` height cap, Bordeaux wound sealant, and NPK ramp.
- **Dual Harvest & Pest Triage (`procedures/harvest-cashew.md`)**: Separates **daily tree-picking and `0–5 °C` (`15–20 d`) cooling** of CNSL-free cashew apples from **weekly ground pickup, water-float density grading, and `<=8–9%` drying** of mature nuts, plus diagnostic separation of *Helopeltis antonii* shoot blight from lethal *Plocaederus ferrugineus* collar borers.
- **Safe Outdoor CNSL Processing & Allergen Control (`procedures/process-cashew-cnsl.md`)**: Codifies absolute prohibitions against bare-hand/mouth shelling or indoor shell burning/roasting, sets outdoor ventilated **180–185 °C** thermal/steam CNSL neutralization and chemical-resistant PPE steps, and cleanly distinguishes safe fresh cashew apples vs safely roasted kernels retaining heat-stable IgE tree-nut allergens.

## 10-Dimension Task-Completion Review

| Crop | Ratings (`I/S/F/C/Q/T/D/G/O/N`) | Research `/40` | Usefulness `/40` | Structure `/20` | Total `/100` | Notes / Primary Gaps |
| --- | --- | --- | --- | --- | --- | --- |
| `cashew` | `4/4/4/4/4/4/4/3/4/4` | 40.0 | 38.75 | 20.0 | 98.75 | Anchors softwood grafting, dual apple (`0–5 °C`) vs nut (`<=8–9%`) handling, FAO `180–185 °C` thermal CNSL processing, severe dermal/fume toxicology (`PMC4759998`, `PMC11606556`), and USDA ARS IgE allergen persistence; Brazilian dwarf-clone (`CCP 76`, `BRS 226`) and steam-kettle pressure curves (`G=3`) remain light. |

## Validation & Remaining Gaps

- All cited HTTP 200 sources were fetched and inspected directly via `fetch_source.py` prior to authoring.
- Remaining enrichment actions: add Brazilian Embrapa precocious dwarf clone fertility/yield curves (`G=4`) and pressurized steam-kettle cooking duration/pressure tables alongside oil-bath roasting.
