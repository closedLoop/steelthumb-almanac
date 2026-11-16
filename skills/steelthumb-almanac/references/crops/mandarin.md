---
type: Crop
title: Mandarin
description: 'Loose-skinned easy-peel citrus group (Citrus reticulata and hybrids) noted for superior satsuma and Changsha cold tolerance, mandatory stem clipping, hand thinning for alternate bearing, and rootstock graft-compatibility checks.'
status: draft
sources:
- id: grin-mandarin
  title: 'USDA GRIN-Global — Citrus reticulata Blanco Taxon Detail'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10778
- id: luro-pmc12196667
  title: 'Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/
- id: uf-ch116
  title: 'UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin'
  resource: https://ask.ifas.ufl.edu/publication/CH116/pdf
- id: uf-hs1308
  title: 'UF/IFAS Extension (HS1308 / HS1334) — Backyard Citrus Rootstocks and Nursery Propagation'
  resource: https://ask.ifas.ufl.edu/publication/HS1308/pdf
- id: uf-ch082
  title: 'UF/IFAS Extension (CH082 / HS182) — Pollination of Citrus Hybrids'
  resource: https://ask.ifas.ufl.edu/publication/CH082/pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: nsw-thinning
  title: 'NSW DPI (Primefact 789) — Hand Thinning Citrus'
  resource: https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf
- id: uc-placer-mandarin
  title: 'UC Cooperative Extension Placer-Nevada — Mandarin Fruit Quality and Rind Breakdown'
  resource: https://ucanr.edu/sites/default/files/2010-12/63818.pdf
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: morton-mandarin
  title: 'Purdue NewCROP / Morton (1987) — Mandarin Orange (Citrus reticulata)'
  resource: https://hort.purdue.edu/newcrop/morton/mandarin_orange.html
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taxonomy-and-groups
    kind: descriptive
    statement: 'Horticultural mandarins center on Citrus reticulata (including Clementine, Dancy, Ponkan, satsuma / Citrus unshiu, and mandarin hybrids); wild ancestral mandarins were sexual and monoembryonic, whereas domesticated selections evolved nucellar polyembryony (except clones such as Clementine) and many commercial hybrids require cross-pollination.'
    applicability:
      conditions: Self-incompatible hybrids such as Clementine, Orlando, Sunburst, Page, and Robinson require a compatible pollenizer within three tree rows and bee activity, whereas satsuma and Changsha set parthenocarpically or self-fruitfully.
    evidence:
    - source_id: grin-mandarin
      relation: supports
      locator: Taxon Detail
    - source_id: luro-pmc12196667
      relation: supports
      locator: Polyembryony Evolution in Citrus
    - source_id: morton-mandarin
      relation: supports
      locator: 'Varieties / Pollination'
    - source_id: uf-ch082
      relation: supports
      locator: 'Text / Table 1'
  - id: cold-tolerance-vs-sweet-orange
    kind: descriptive
    statement: 'Acclimated satsuma mandarins withstand winter freezes down to 14 to 15 °F (with Owari surviving 12 °F and seedy Changsha down to 4 °F in dormant trials), giving substantially greater freeze tolerance than sweet orange (20 to 24 °F wood thresholds), though unacclimated autumn trees still suffer dieback at 22 °F.'
    quantity:
      property: acclimated_satsuma_freeze_threshold_f
      min: 14
      max: 15
      unit: °F
    applicability:
      conditions: Cold hardiness drops sharply if warm midwinter spells break dormancy or if tender citrus rootstocks like rough lemon are used instead of trifoliate rootstocks; ripe fruit on the tree still freezes below 25 °F.
    evidence:
    - source_id: uf-ch116
      relation: supports
      locator: 'Cold Hardiness / Results'
    - source_id: uga-b804
      relation: supports
      locator: Cold Hardiness and Factors Affecting Freeze Damage
    - source_id: morton-mandarin
      relation: supports
      locator: Varieties (Changsha / Owari)
  - id: alternate-bearing-and-clipping
    kind: recommendation
    statement: 'Manage heavy on-year crop loads in alternate-bearing mandarins (such as Murcott, Imperial, and Dancy) by hand thinning 20 to 30 percent of fruitlets at 25 to 40 mm diameter, and always harvest mandarins dry by clipping stems flush rather than pulling so the loose rind does not plug or tear.'
    quantity:
      property: thinning_fruitlet_diameter_mm
      min: 25
      max: 40
      unit: mm
    applicability:
      conditions: Citrus yields vary widely by cultivar, tree age, and rootstock — Quincy, Florida trials averaged 218 to 264 lb/tree on Rubidoux trifoliate vs 107 to 143 lb/tree on Flying Dragon dwarfing rootstock at 15 x 20 ft.
    evidence:
    - source_id: nsw-thinning
      relation: supports
      locator: 'Timing / Method / Imperial and Murcott Targets'
    - source_id: lsu-pub1234
      relation: supports
      locator: 'Harvesting and Marketing'
    - source_id: uc-placer-mandarin
      relation: supports
      locator: Harvesting Precautions
    - source_id: uf-ch116
      relation: supports
      locator: 'Table 2 (Quincy Trial Yields)'
  - id: hlb-quarantine-and-safety
    kind: recommendation
    statement: 'Plant only certified pathogen-tested nursery stock produced inside exclusionary screenhouses and never move citrus trees, budwood, or stem-attached foliage across Asian citrus psyllid or Huanglongbing quarantine boundaries; edible mandarin fruit lacks the clinically problematic furanocoumarin concentrations of grapefruit and pomelo.'
    applicability:
      conditions: Mandarin hybrids also exhibit selective graft incompatibilities on trifoliate and citrange rootstocks that must be verified before propagation or purchase.
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: 'Site Selection / Varieties and Rootstocks'
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Quarantine and Certified Budwood
    - source_id: uf-hs1308
      relation: supports
      locator: Rootstock Compatibility
    - source_id: az-1925
      relation: supports
      locator: 'Furanocoumarins / Drug Interactions'
---

# Mandarin (*Citrus reticulata* & hybrids)

<a id="taxonomy-and-groups"></a>
Mandarins form the loose-skinned, easy-peeling group anchored by *Citrus reticulata* Blanco, spanning commercial **satsumas** (often treated horticulturally as *C. unshiu* — `'Owari'`, `'Brown Select'`, `'Seto'`), **Clementines** (monoembryonic/zygotic tendency), **tangerines** (`'Dancy'`, `'Changsha'`), and complex **mandarin hybrids** (`'Murcott'`, `'Imperial'`, `'Page'`, `'Sunburst'`, `'Orlando'` tangelo).[^grin-mandarin][^morton-mandarin] While ancestral mandarins reproduced sexually from monoembryonic seed, domesticated selections evolved nucellar polyembryony that later passed into [sweet orange](orange.md) and [grapefruit](grapefruit.md).[^luro-pmc12196667] Satsumas set seedless fruit without cross-pollination (and stay low-seeded when isolated), whereas self-incompatible hybrids (`'Clementine'`, `'Orlando'`, `'Sunburst'`, `'Page'`, `'Robinson'`) require compatible pollenizers nearby for reliable fruit set.[^uf-ch082][^uga-b804]

<a id="cold-tolerance-vs-sweet-orange"></a>
Cold-acclimated satsumas on trifoliate rootstock withstand winter freezes to **14–15 °F** (`'Owari'` survived `12 °F`, and seedy `'Changsha'` survived `4 °F` when deeply dormant), making satsuma the hardiest mainstream edible citrus vs sweet orange (`20–24 °F` wood limits), although unacclimated early-autumn trees can die back at `22 °F`.[^uf-ch116][^uga-b804][^morton-mandarin]

<a id="alternate-bearing-and-clipping"></a>
Easy-peel skin requires specialized orchard management: heavy-bearing cultivars (`'Murcott'`, `'Imperial'`, `'Dancy'`) suffer severe biennial swings unless hand-thinned after spring drop (`25–40 mm` fruitlets), drooping satsuma skirts need structural propping, and thin rinds must be **clipped dry rather than pulled** to stop decay plugs.[^nsw-thinning][^lsu-pub1234][^uc-placer-mandarin] Quincy, Florida rootstock trials demonstrate how strongly size and yield respond to stock choice (`218–264 lb/tree` on standard `'Rubidoux'` trifoliate vs `107–143 lb/tree` on dwarfing `'Flying Dragon'`).[^uf-ch116]

<a id="hlb-quarantine-and-safety"></a>
Source exclusively certified budded trees raised under exclusionary nursery screening and respect Asian citrus psyllid (ACP) and Huanglongbing (HLB) quarantines—also check cultivar-specific graft compatibility because several mandarin hybrids fail on trifoliate or citrange stocks.[^uga-b804][^uc-ipm-hlb][^uf-hs1308] Unlike [grapefruit](grapefruit.md) and [pomelo](pomelo.md), sweet orange and mandarin carry minimal CYP3A4-inhibiting furanocoumarins.[^az-1925]

## Quick Reference

| Topic | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Clonal budded satsuma, Clementine, tangerine, or hybrid on compatible rootstock | Certified HLB/CTV-tested budwood; verify hybrid compatibility before pairing with trifoliate/citrange stocks [`establish-mandarin`](../procedures/establish-mandarin.md) |
| **Site / Soil / pH** | Full sun (`>= 6–8 hr`), warm south/southeast slope, well-drained `pH 6.0–7.0` (up to `8.0` on non-trifoliate stocks) | Must drain within `24–36 hr`; avoid low-pH toxicity `< 5.5` and high-pH/salinity stress on trifoliate stocks [`establish-mandarin`](../procedures/establish-mandarin.md) |
| **Planting / Spacing / Propagules** | `8–15 ft` home satsuma (`15 × 20 ft` orchard; `< 7 ft` canopy on `'Flying Dragon'`), union `>= 6 in` high | Never propagate open-pollinated hybrids or monoembryonic `'Clementine'` from seed; place cross-pollenizers `<= 3` trees from self-incompatible hybrids [`establish-mandarin`](../procedures/establish-mandarin.md) |
| **Care / Pruning / Training** | Deep-soak without saturation; light post-freeze pruning; prop heavy drooping skirts; hand-thin `20–30%` fruitlets | Wait until **June 1** to prune freeze-injured wood; thin `'Murcott'`/`'Imperial'` post-drop at `25–40 mm` [`establish-mandarin`](../procedures/establish-mandarin.md) |
| **Diagnostics / Investigate** | HLB asymmetrical leaf mottle vs winter cold-soil N lockup, post-rain rind breakdown, chaff scale, root rot, puffing | Distinguish *Phytophthora* trunk gummosis and rain-cold rind breakdown (`>90%` reduced by oil + anti-transpirant sprays) [`harvest-mandarin`](../procedures/harvest-mandarin.md) |
| **Harvest & Storage** | Taste-test above sour legal `8:1` threshold; **clip dry** before puffing (`Oct–Jan` satsuma); `10–31 days` cold storage | Never pull loose skins; clear Louisiana satsumas by late Jan/early Feb to protect spring bloom; `41 °F` perforated bag up to `31 days` [`harvest-mandarin`](../procedures/harvest-mandarin.md) |
| **Safety / Quarantines** | Strict ACP / HLB nursery and transport quarantine; mild peel-oil sensitivity | Very low furanocoumarin drug interaction risk vs grapefruit/pomelo; wash hands/wear gloves during heavy clipping [`harvest-mandarin`](../procedures/harvest-mandarin.md) |
| **Sources / Gaps** | [Mandarin Research Synthesis](../sources/mandarin-research.md) | Exact postharvest rind-pitting thresholds across all California Clementine clones remain incomplete |

## Linked Procedures & Reference

- [Establish and train mandarin trees](../procedures/establish-mandarin.md) — rootstock compatibility, freeze-acclimation site selection, cross-pollination layout, limb propping, and alternate-bearing fruitlet thinning.
- [Harvest, prevent rind breakdown, diagnose, and store mandarins](../procedures/harvest-mandarin.md) — Brix-acid taste timing ahead of puffing, dry flush clipping, rain/cold rind-breakdown mitigation, and diagnostics.
- [Mandarin Research Synthesis](../sources/mandarin-research.md) — curated botanical, extension, and horticultural bibliography.

[^grin-mandarin]: [USDA GRIN-Global — Citrus reticulata Blanco Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10778).
[^luro-pmc12196667]: [Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/).
[^uf-ch116]: [UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin](https://ask.ifas.ufl.edu/publication/CH116/pdf).
[^uf-hs1308]: [UF/IFAS Extension (HS1308 / HS1334) — Backyard Citrus Rootstocks and Nursery Propagation](https://ask.ifas.ufl.edu/publication/HS1308/pdf).
[^uf-ch082]: [UF/IFAS Extension (CH082 / HS182) — Pollination of Citrus Hybrids](https://ask.ifas.ufl.edu/publication/CH082/pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^nsw-thinning]: [NSW DPI (Primefact 789) — Hand Thinning Citrus](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf).
[^uc-placer-mandarin]: [UC Cooperative Extension Placer-Nevada — Mandarin Fruit Quality and Rind Breakdown](https://ucanr.edu/sites/default/files/2010-12/63818.pdf).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^morton-mandarin]: [Purdue NewCROP / Morton (1987) — Mandarin Orange (Citrus reticulata)](https://hort.purdue.edu/newcrop/morton/mandarin_orange.html).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
