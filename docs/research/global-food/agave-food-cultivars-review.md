# Agave Food Cultivars Knowledge Collection Review (`agave-food-cultivars`)

Reviewed OKF v0.2 bundle files:

- [Agave food cultivars profile](../../../skills/steelthumb-almanac/references/crops/agave-food-cultivars.md)
- [Establish agave food cultivars](../../../skills/steelthumb-almanac/references/procedures/establish-agave-food-cultivars.md)
- [Harvest agave food cultivars](../../../skills/steelthumb-almanac/references/procedures/harvest-agave-food-cultivars.md)
- [Agave food cultivars research notes](../../../skills/steelthumb-almanac/references/sources/agave-food-cultivars-research.md)

## Evidence-Reading Walk

Taxonomy, frost physiology, and cultivation rest on USDA-ARS GRIN, UC Davis / UC ANR's August 2023 California Agave Guidelines, and RHS sharp-drainage guidance, paired with peer-reviewed biochemical and toxicological papers on food processing (*Frontiers in Nutrition*, *Foods*/PMC9222424) and occupational dermatology (PMC8143809).

Two sharp biological/safety boundaries define this crop collection: first, **caustic sap toxicology**—raw sap contains both steroidal saponins and sharp calcium oxalate raphide crystals that produce vesiculopapular/purpuric dermatitis ("agave burn"), worsened catastrophically by string trimmers or saws that aerosolize droplets alongside penetrating spine hazards near joints; second, **two distinct sweetener biochemistries**—*piña*-harvested fructan crops requiring *quiote* removal (4-7 mo pre-*jima*) plus thermal/acid hydrolysis (~4.4 kg head -> 1 kg 70% TRS fructose syrup) versus *aguamiel* sap carving (12-14 h *cajete*/*raspado* yields of 54-147 g/L sucrose rapidly acidifying from pH 7-9 to 3.5-5 unless boiled immediately).

## Reader-Task Walk

- **Site & species pairing:** Readers immediately filter frost-sensitive *A. tequilana* (<32-36 F injury) away from freeze-prone cold pockets while using sharp gravel slopes and 10-30 day open-air pup wound curing to avoid planting-time rot.
- **PPE safety:** Every propagation and harvest step leads cleanly with spine clipping, waterproof gloves, sleeves, and goggles so first-time trimmers do not incur painful dermatitis.
- **Sweetener choice:** Growers understand why eating raw *piña* fails (inedible saponins + unhydrolyzed fructan polymers) and why *aguamiel* requires strict 12-hour covered collection and immediate boiling for unfermented *miel de maguey*.

## Rubric

Compact 10-dimension summary (`I/S/F/C/Q/T/D/G/O/N`): `8.5/8.5/2.0/8.5/8.0/8.5/8.0/8.0/8.5/8.0` -> Core agronomic foundation **27.5/40** (`I+S+F+C`), Precision & operational safety **32.5/40** (`Q+T+D+G`), Provenance & synthesis **16.5/20** (`O+N`), Total **76.5/100**; Release blocker status: `passed` (structured OKF v0.2 corpus; low `F` awaits real grower logs and small-batch hydrolysis data).

| Dim | Criterion | Score | Notes |
| --- | --- | --- | --- |
| I | Intent & scope clarity | 8.5/10 | Separates fructan *piña* crops cleanly from *aguamiel* sap cultivars and legal DO rules |
| S | Source rigor & traceability | 8.5/10 | 7 verified HTTP 200 institutional and peer-reviewed sources; zero fabricated or blocked URLs |
| F | Field/firsthand observations | 2.0/10 | Contains zero synthetic grower logs (`status: draft`); awaits real semi-arid garden trials |
| C | Context & applicability | 8.5/10 | Frost tolerance bands, winter drainage slopes, and species roles cleanly specified |
| Q | Quantitative clarity | 8.0/10 | Exact 10-30 d cure, 12-14 h scrape interval, 54-147 g/L sucrose, 4.4 kg/kg syrup ratio, and pH drift |
| T | Temporal & phenological rigor | 8.5/10 | Multi-year year 6-8 vs 7-10 horizon, 4-7 mo *quiote* window, and rapid hour-scale acidification |
| D | Diagnostics & triage | 8.0/10 | Flags agave burn mechanism, joint-puncture hazard, winter wet crown rot, and unwanted flowering |
| G | Gaps & conflict honesty | 8.0/10 | Preserves small-batch home hydrolysis gaps and missing formal soil-pH orchard brackets |
| O | OKF structural conformance | 8.5/10 | Compliant Crop, 2 Procedures, and Source documents with exact anchors and footnotes |
| N | Reader navigability | 8.0/10 | Distinct Pathway A and Pathway B harvest workflows reduce beginner confusion |

## Validation

- Passed `python3 .../audit_crop.py sugarcane sugar-beet agave-food-cultivars monk-fruit sugar-maple` (exit code 0) with zero `agave-food-cultivars` errors reported by `check_bundle.py skills/steelthumb-almanac/references`.
- Priority gaps: verified kitchen pressure-cooker fructan hydrolysis schedules and field pH/spacing trials.
