# Sugar Maple Knowledge Collection Review (`sugar-maple`)

Reviewed OKF v0.2 bundle files:

- [Sugar maple profile](../../../skills/steelthumb-almanac/references/crops/sugar-maple.md)
- [Establish and tap sugar maple](../../../skills/steelthumb-almanac/references/procedures/establish-sugar-maple.md)
- [Harvest and boil sugar maple sap](../../../skills/steelthumb-almanac/references/procedures/harvest-sugar-maple.md)
- [Sugar maple research notes](../../../skills/steelthumb-almanac/references/sources/sugar-maple-research.md)

## Evidence-Reading Walk

The collection integrates North American university extension manuals spanning humid northern hardwood sugarbushes and arid Intermountain landscape maples alongside USDA-ARS GRIN taxonomy: UMaine Bulletins #7036 (tapping specs, boiling elevation, 66-67% density, 185 F hot-pack), #7038 (1:20 bleach rinse, shaded tanks, coarse-to-fine filtering, dairy-sanitizer ban), and #7040 (galvanized bucket lead warning, food-grade pails/liners); Ohio State Extension synthesizing UVM Proctor functional sapwood data (12 in DBH / 38 in girth, 5/16 x 1.5 in depth, 30 in drops); Cornell Beginner Notebook (stainless steel welded/lead-free solder pans, 7.25 F rise, 10-17 in single tap, spile removal); UW Climatology (freeze-thaw pressure physics, ~40:1 ratio); and Utah State Forestry #045 (<=38 F cold sap holding, buddy-sap termination, 1-tap dry-climate cap).

Every quantitative rule stays tagged by context rather than collapsed artificially: 10 in vs 12 in DBH thresholds cleanly distinguish traditional gravity buckets from modern high-vacuum tubing and dry-region 1-tap caps, while 7.1 F vs 7.25 F boiling rises both anchor on calibrated 66-67% Brix verification.

## Reader-Task Walk

- **Tree & diameter screening:** Growers check crown vigor and use the exact 38-in rope test (~12 in DBH) or 10-12 in DBH caps before drilling a single hole.
- **Lead-free & sanitized setup:** Hobbyists avoid hazardous galvanized buckets, legacy lead solder, box-store plastic pails, and soap/dairy residues while following clear 1:20 bleach-plus-clean-water sanitization and gentle rubber-mallet seating of 5/16 x 1.5 in spiles.
- **Cold storage & clean syrup finishing:** Producers chill sap <=38 F, filter cold, boil promptly to 66-67% Brix (between 66% spoilage and 68.9% crystallization), hot-filter sugar sand, hot-pack at 185 F, and stop instantly at >=45 F / bud swell before pulling all spiles cleanly.

## Rubric

Compact 10-dimension summary (`I/S/F/C/Q/T/D/G/O/N`): `8.5/9.0/2.0/9.0/9.0/8.5/8.5/8.5/8.5/8.5` -> Core agronomic foundation **28.5/40** (`I+S+F+C`), Precision & operational safety **34.5/40** (`Q+T+D+G`), Provenance & synthesis **17.0/20** (`O+N`), Total **80.0/100**; Release blocker status: `passed` (draft agronomic/food-safety corpus complete; low `F` awaits real SteelThumb grower tap/sap-Brix logs).

| Dim | Criterion | Score | Notes |
| --- | --- | --- | --- |
| I | Intent & scope clarity | 8.5/10 | Covers sustainable sapwood silviculture, lead/sanitation safety, freeze-thaw harvest, and boiling |
| S | Source rigor & traceability | 9.0/10 | 8 verified HTTP 200 GRIN and land-grant maple extension manuals (UMaine, OSU, USU, UW, Cornell) |
| F | Field/firsthand observations | 2.0/10 | Correctly avoids synthetic logs (`status: draft`); awaits backyard tapper reports |
| C | Context & applicability | 9.0/10 | Preserves East vs Intermountain dry West and gravity vs >20 in Hg vacuum DBH distinctions |
| Q | Quantitative clarity | 9.0/10 | Exact 10-12 in DBH, 5/16 x 1.5 in, 1:20 bleach, 20-25 F / 40 F, <=38 F, 7.1-7.25 F, 66-67% Brix, 185 F |
| T | Temporal & phenological rigor | 8.5/10 | Freeze-thaw cycle mechanics, prompt <=38 F boil timing, and >=45 F bud-swell cutoff |
| D | Diagnostics & triage | 8.5/10 | Identifies yellow cloudy buddy sap, dark wood shavings during drilling, >68.9% crystallization, and lead/galvanized hazards |
| G | Gaps & conflict honesty | 8.5/10 | Explicitly contrasts 10 in vs 12 in DBH and 7.1 F vs 7.25 F rise; notes urban yard-tree sapwood gaps |
| O | OKF structural conformance | 8.5/10 | Valid OKF v0.2 Crop, 2 Procedures, and Source documents with exact anchors and footnotes |
| N | Reader navigability | 8.5/10 | Clean field checklist flow from girth rope check to 185 F jar sealing |

## Validation

- Passed `python3 .../audit_crop.py sugarcane sugar-beet agave-food-cultivars monk-fruit sugar-maple` (exit code 0) with zero `sugar-maple` errors reported by `check_bundle.py skills/steelthumb-almanac/references`.
- Priority gap: firsthand backyard urban/suburban sugar maple tap-yield and sap-Brix logs.
