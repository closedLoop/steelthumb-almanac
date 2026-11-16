# Sugar Beet Knowledge Collection Review (`sugar-beet`)

Reviewed OKF v0.2 bundle files:

- [Sugar beet profile](../../../skills/steelthumb-almanac/references/crops/sugar-beet.md)
- [Establish sugar beet](../../../skills/steelthumb-almanac/references/procedures/establish-sugar-beet.md)
- [Harvest sugar beet](../../../skills/steelthumb-almanac/references/procedures/harvest-sugar-beet.md)
- [Sugar beet research notes](../../../skills/steelthumb-almanac/references/sources/sugar-beet-research.md)

## Evidence-Reading Walk

Every claim rests on Upper Midwest cooperative extension manuals and taxonomy records (USDA-ARS GRIN, UW/NDSU/UMN Alternative Field Crops Manual, NDSU Pub. A1698, UMN Boron and Nitrogen guides, and SMBSC 2024 Quick-Sheets). First, taxonomy and agronomic purpose cleanly distinguish high-sucrose *Beta vulgaris* subsp. *vulgaris* cultivars (13-22% fresh sucrose, 5-8 ft fibrous feeder taproot) from garden [Beet](../../../skills/steelthumb-almanac/references/crops/beet.md).

Soil chemistry and stand-establishment margins are unusually well specified: lime tolerance spanning pH 6.0-8.0 with explicit warning never to plant below pH 6.0 unless limed to >=7.0 (plus >3 ton/ac PCC lime under pH 6.5 to blunt *Aphanomyces cochlioides*), Olsen P testing above pH 7.0, firm shallow 1-2 in spring tillage, 0.75-1.5 in seeding depth, 22 in rows thinned to 4.5-5 in, and <=5 lb/ac in-furrow N+K2O salt safety ceiling. Nutritional triage integrates UMN's strict boron window (heart rot vs >3 lb/ac toxicity) with late-season N exhaustion and crown-clean cultivation against *Rhizoctonia*.

## Reader-Task Walk

- **Distinguishing sugar beet from table beet:** Growers immediately see that sucrose beets need deeper stone-free beds, stricter lime targets, and nitrogen exhaustion rather than lush salad-leaf feeding.
- **Preventing stand loss & heart rot:** Exact salt caps, Olsen vs Bray-1 soil test notes, 50-80 DAP center-leaf checks, and clean weed scraping protect both emergence and root quality.
- **Lifting & storage prep:** Cool-night temperature cues (65-80 F days / 40-50 F nights after 90 DAE) and clean crown defoliation maximize root sucrose and cellar stability.

## Rubric

Compact 10-dimension summary (`I/S/F/C/Q/T/D/G/O/N`): `8.5/8.5/2.0/8.5/9.0/8.5/8.5/8.0/8.5/8.0` -> Core agronomic foundation **27.5/40** (`I+S+F+C`), Precision & operational safety **34.0/40** (`Q+T+D+G`), Provenance & synthesis **16.5/20** (`O+N`), Total **78.0/100**; Release blocker status: `passed` (draft agronomic corpus complete; `F` awaits real field reports and small-batch syrup yield metrics).

| Dim | Criterion | Score | Notes |
| --- | --- | --- | --- |
| I | Intent & scope clarity | 8.5/10 | Crisp separation between sucrose beet cultivars and culinary table beet |
| S | Source rigor & traceability | 8.5/10 | 6 verified HTTP 200 GRIN and land-grant/coop extension manuals; zero blocked sources |
| F | Field/firsthand observations | 2.0/10 | Zero fabricated grower logs (`status: draft`); awaits firsthand small-plot logs |
| C | Context & applicability | 8.5/10 | Calcareous vs acid soil liming, Olsen P transition, and crop-rotation N carryovers clear |
| Q | Quantitative clarity | 9.0/10 | Tight metrics for pH, depth, spacing, N+K2O salt limit, foliar B ppm, and ripening temps |
| T | Temporal & phenological rigor | 8.5/10 | Covers spring planting firmness, 50-80 DAP B window, >90 DAE cool autumn ripening, pre-freeze lift |
| D | Diagnostics & triage | 8.5/10 | Separates boron heart rot from *Rhizoctonia* crown rot, *Aphanomyces*, and *Cercospora* spots |
| G | Gaps & conflict honesty | 8.0/10 | Preserves boron narrow safety margin and admits scarcity of kitchen-scale syrup yield data |
| O | OKF structural conformance | 8.5/10 | Valid OKF v0.2 Crop, 2 Procedures, and Source files with matching claims and footnotes |
| N | Reader navigability | 8.0/10 | Cohesive tables and step-by-step protocols linked inside the bundle |

## Validation

- Passed `python3 .../audit_crop.py sugarcane sugar-beet agave-food-cultivars monk-fruit sugar-maple` (exit code 0) with zero `sugar-beet` errors reported by `check_bundle.py skills/steelthumb-almanac/references`.
- Priority gap: small-scale kitchen hot-water diffuser extraction efficiency and flavor clarification notes.
