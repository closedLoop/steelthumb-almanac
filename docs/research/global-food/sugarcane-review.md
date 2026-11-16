# Sugarcane Knowledge Collection Review (`sugarcane`)

Reviewed OKF v0.2 bundle files:

- [Sugarcane profile](../../../skills/steelthumb-almanac/references/crops/sugarcane.md)
- [Establish sugarcane](../../../skills/steelthumb-almanac/references/procedures/establish-sugarcane.md)
- [Harvest sugarcane](../../../skills/steelthumb-almanac/references/procedures/harvest-sugarcane.md)
- [Sugarcane research notes](../../../skills/steelthumb-almanac/references/sources/sugarcane-research.md)

## Evidence-Reading Walk

The collection reconciles two primary U.S. subtropical extension traditions without erasing genuine ecological differences: Florida home-garden sand culture (UF/IFAS Gardening Solutions: pH 6.0-6.5 target with liming below 5.5, 4-10 ft row spacing, 5-6 bud stalk segments covered 4-6 in, mid-July nitrogen cutoff) and Louisiana commercial alluvial-soil sugarcane production (LSU AgCenter Pub. 2859, billet planting guidelines, and pathology manuals: 3-4 in raised furrow floor height above water furrows, shallow <=3 in soil cover on billets/low-vigor cultivars, two-stage 2 in + 2 in cover on hot-water-treated cane).

Pathology and maturity quantification are tightly anchored to verified extension diagnostics: LSU disease guides specify 50 C (122 F) for 2 hours against *Leifsonia xyli* subsp. *xyli* (ratoon stunting disease) while explicitly noting failure against leaf scald (*Xanthomonas albilineans*) and requiring meristem tissue-culture clean seedcane plus knife sanitation. Texas A&M provides internal basal-node slicing diagnostics (salmon-to-orange vascular bundles vs foliar mosaic, leaf scald, and cold banded chlorosis). Harvest timing integrates LSU Pub. 2888 bottom-to-top Brix profiling via field punch + handheld refractometer with Pub. 2859 post-freeze spoilage limits (<=25 F / -4 C for 6-10 hours leaving 2-4 weeks before souring).

## Reader-Task Walk

- **Establishing clean stock:** A grower chooses between whole-stalk 5-6 bud setts and 20-24 in billets, applies shallow or sandy soil cover matching soil drainage, raises rows above standing water, and inspects/treats seedcane with 50 C hot water or buys clean tissue-culture stock.
- **Triage & nitrogen cutoff:** Yellowed or stunted stools are diagnosed cleanly via internal basal nodal slices rather than blind fertilizing; nitrogen ends mid-July to shift partitioning to sucrose.
- **Harvest & freeze salvage:** Refractometer Brix tracking across middle/upper internodes prevents premature cutting based only on sweet bottom joints, and a clear 25 F duration rule alerts growers to press cane immediately if frost hits.

## Rubric

Compact 10-dimension summary (`I/S/F/C/Q/T/D/G/O/N`): `8.5/8.5/2.0/8.5/8.5/8.0/8.5/8.0/8.5/8.0` -> Core agronomic foundation **27.5/40** (`I+S+F+C`), Precision & operational safety **33.0/40** (`Q+T+D+G`), Provenance & synthesis **16.5/20** (`O+N`), Total **77.0/100**; Release blocker status: `passed` (structured OKF v0.2 corpus; low `F` score reflects absence of verified first-hand SteelThumb grower field reports).

| Dim | Criterion | Score | Notes |
| --- | --- | --- | --- |
| I | Intent & scope clarity | 8.5/10 | Clearly defines noble cane and commercial hybrid propagation and garden vs field contexts |
| S | Source rigor & traceability | 8.5/10 | 8 verified HTTP 200 primary institutional sources (GRIN, UF/IFAS, LSU, TAMU); direct claim anchors and footnotes |
| F | Field/firsthand observations | 2.0/10 | Correctly contains zero fabricated field logs (`status: draft`); awaits real grower reports |
| C | Context & applicability | 8.5/10 | Explicitly separates sandy-garden cover depths from mineral-soil drainage and billet vulnerability |
| Q | Quantitative clarity | 8.5/10 | Exact row spacings, cover depths, 50 C / 2 h HWT, 25 F freeze window, and pH bounds with units |
| T | Temporal & phenological rigor | 8.0/10 | Captures fall vs late-winter planting, mid-July N cutoff, basal-up Brix progression, and 2-4 wk freeze decay |
| D | Diagnostics & triage | 8.5/10 | Distinguishes internal nodal RSD streaks from leaf scald, mosaic, and cold banded chlorosis |
| G | Gaps & conflict honesty | 8.0/10 | Preserves sand vs loam cover divergence, HWT leaf-scald limitation, and short-season temperate gaps |
| O | OKF structural conformance | 8.5/10 | Complete Crop, 2 Procedures, and Source files with v0.2 frontmatter, relations, and local links |
| N | Reader navigability | 8.0/10 | Quick-reference table and action-oriented procedures link smoothly without leaving the bundle |

## Validation

- Passed `python3 .../audit_crop.py sugarcane sugar-beet agave-food-cultivars monk-fruit sugar-maple` (all 5 collections, 20 concepts, exit code 0) and zero `sugarcane` errors reported by `check_bundle.py skills/steelthumb-almanac/references`.
- Key remaining gaps to fill: cool-marginal/container Zone 7-8 cultivar trials and real grower juice/Brix yields.
