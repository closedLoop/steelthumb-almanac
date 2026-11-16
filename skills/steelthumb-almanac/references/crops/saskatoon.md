---
type: Crop
title: 'Saskatoon / Serviceberry (Amelanchier alnifolia)'
description: 'Cold-hardy Rosaceae pome shrub/small tree tolerating near-neutral and alkaline mineral soils; managed via 2-to-4-year sucker renewal pruning, bird netting, disease triage, and uniform dark purple-blue harvest.'
status: draft
sources:
- id: ncsu-saskatoon
  title: 'NCSU Extension Gardener Plant Toolbox — Amelanchier alnifolia'
  resource: https://plants.ces.ncsu.edu/plants/amelanchier-alnifolia/
- id: usda-amal2
  title: 'USDA NRCS Plant Guide — Saskatoon Serviceberry (Amelanchier alnifolia, AMAL2)'
  resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_amal2.pdf
- id: usu-serviceberry
  title: 'USU Extension — How to Grow Serviceberries in Your Garden'
  resource: https://extension.usu.edu/yardandgarden/research/serviceberry-in-the-garden
- id: psu-serviceberry
  title: 'Penn State Extension — Serviceberry in the Garden and in the Kitchen'
  resource: https://extension.psu.edu/serviceberry-in-the-garden-and-in-the-kitchen
- id: umn-serviceberry
  title: 'UMN Extension — Serviceberry'
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/lawns-and-landscapes-in-minnesota/trees-and-shrubs/serviceberry
- id: pmc-saskatoon
  title: 'Li et al. 2025/2026 (PMC13022111) — Saskatoon berry (Amelanchier alnifolia) review'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13022111/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-pome-shrub
    kind: descriptive
    statement: 'Saskatoon or serviceberry (Amelanchier alnifolia, Rosaceae, subfamily Pomoideae) is a cold-hardy deciduous multi-stemmed shrub or small tree bearing small sweet dark-purple pomes (several small membrane-enclosed seeds rather than true Vaccinium berries) in clusters of 7 to 15 fruit.'
    applicability:
      conditions: Most commercial fruiting cultivars (Honeywood, Northline, Pembina, Thiessen, Smokey, Martin, Regent, Parkhill) are self-fruitful, whereas Altaglow is self-sterile.
    evidence:
    - source_id: ncsu-saskatoon
      relation: supports
      locator: 'Description / Cultivars'
    - source_id: psu-serviceberry
      relation: supports
      locator: Serviceberry in the Garden
    - source_id: pmc-saskatoon
      relation: supports
      locator: Introduction / Nutritional composition
  - id: broadleaf-soil-tolerance
    kind: descriptive
    statement: 'Unlike acidic heath-family Ericaceae (cranberry and lingonberry at pH 4.0 to 5.5), saskatoon thrives in well-drained loamy mineral soils between pH 5.5 and 8.0 (5.5 to 7.0+ in Minnesota, 6.0 to 8.0 in North Carolina guidelines), tolerating mild salinity and drought once established while failing in stagnant wet clay.'
    quantity:
      property: soil_ph
      min: 5.5
      max: 8.0
      unit: pH
    applicability:
      conditions: Full sun maximizes yield; heavy clay requires organic incorporation or raised beds to avoid root rot.
    evidence:
    - source_id: umn-serviceberry
      relation: supports
      locator: Growing serviceberry
    - source_id: ncsu-saskatoon
      relation: supports
      locator: 'Description / Cultural Conditions'
    - source_id: usu-serviceberry
      relation: supports
      locator: Soil
  - id: sucker-renewal-wood
    kind: descriptive
    statement: 'Plants spread via shallow and deep rhizomes from the root crown depending on cultivar (Smoky and Northline sucker freely; Honeywood, Pembina, and Regent sucker lightly), initiate commercial bearing in years 3 to 5 (full yield at 6 to 8+ years, up to ~10 lb per bush or 8 to 10 t/ha), and fruit primarily on 2-to-4-year-old wood.'
    applicability:
      conditions: Biennial bearing and shading lower yields if older over-mature stems are not thinned yearly from year 3 onward.
    evidence:
    - source_id: usda-amal2
      relation: supports
      locator: Adaptation / Establishment
    - source_id: usu-serviceberry
      relation: supports
      locator: 'Recommended Serviceberry Cultivars / Pruning / Productivity'
    - source_id: psu-serviceberry
      relation: supports
      locator: Serviceberry in the Garden
  - id: cyanogenic-foliage-seeds
    kind: descriptive
    statement: 'While ripe saskatoon pomes are widely consumed fresh and processed, leaves contain cyanogenic glycosides fatal to browsing animals in large quantities, and seeds/fruit carry amygdalin and prunasin (imparting almond-like benzaldehyde flavor) that liberate trace hydrocyanic acid if crushed or processed heavily.'
    applicability:
      conditions: Livestock browsing protection and home food-mill seed removal when making sauces or purees.
    evidence:
    - source_id: ncsu-saskatoon
      relation: supports
      locator: Description
    - source_id: pmc-saskatoon
      relation: supports
      locator: Volatile compounds
    - source_id: psu-serviceberry
      relation: supports
      locator: Serviceberry in the Kitchen
---

# Saskatoon (*Amelanchier alnifolia*)

<a id="identity-pome-shrub"></a>
Saskatoon, western serviceberry, or juneberry (*Amelanchier alnifolia*, Rosaceae, subfamily Pomoideae) is a cold-hardy deciduous multi-stemmed shrub or small tree bearing small sweet dark-purple **pomes** (several membrane-enclosed seeds botanically allied to apple and aronia rather than true *Vaccinium* berries) in clusters of 7 to 15 fruit.[^ncsu-saskatoon][^psu-serviceberry][^pmc-saskatoon] Selected fruit cultivars (`'Northline'`, `'Honeywood'`, `'Thiessen'`, `'Smoky'`, `'Martin'`, `'Pembina'`, `'Regent'`, `'Parkhill'`) are self-fruitful (`'Altaglow'` is self-sterile) and outrank eastern *A. arborea* in flavor.[^usu-serviceberry][^psu-serviceberry][^ncsu-saskatoon]

<a id="broadleaf-soil-tolerance"></a>
Separated starkly from acidic heath-family Ericaceae (`cranberry`, `lingonberry`, pH 4.0–5.5), saskatoon tolerates well-drained mineral loams, sandy soils, and moderate drought across soil pH **5.5 to 8.0** (UMN: 5.5–7.0+, NCSU: 6.0–8.0), failing primarily on soggy heavy clay where root rot develops.[^umn-serviceberry][^ncsu-saskatoon][^usu-serviceberry] Full sun yields the heaviest, best-colored clusters.[^usu-serviceberry][^umn-serviceberry]

<a id="sucker-renewal-wood"></a>
Plants spread by root-crown shoots and rhizomes (suckering heavily in `'Smoky'` and `'Northline'`, lightly in `'Honeywood'`, `'Pembina'`, and `'Regent'`), start bearing in years 3 to 5, hit full production around years 6 to 8+ (~10 lb/plant or 8–10 tons/ha, though mature commercial averages sit lower around 3,000–4,000 lb/A), and bear flowers on **2-to-4-year-old wood**.[^usda-amal2][^usu-serviceberry][^pmc-saskatoon][^ncsu-saskatoon]

<a id="cyanogenic-foliage-seeds"></a>
Keep grazing livestock away from saskatoon foliage: leaves contain cyanogenic compounds that can be fatal if eaten in large quantities.[^ncsu-saskatoon] Fruit flesh and seeds also hold amygdalin and prunasin (higher in aromatic cultivars `'Smoky'` and `'Thiessen'`), providing the signature benzaldehyde flavor, and cooking followed by food milling cleanly separates bitter seeds from sauces and purees.[^pmc-saskatoon][^psu-serviceberry]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select fruiting cultivars (`'Northline'`, `'Honeywood'`, `'Thiessen'`, `'Smoky'`, `'Regent'`, `'Martin'`, `'Parkhill'`) rather than off-type seedlings; note *A. × grandiflora* `'Autumn Brilliance'` carries leaf-spot resistance as an ornamental; see [Establish and renewal-prune saskatoon](../procedures/establish-saskatoon.md) |
| Site / Soil / pH | Full sun, Zone 2–8/9; well-drained sandy loam to silt loam at pH 5.5–8.0 (use organic matter/raised beds on heavy clay; avoid planting beside *Juniperus* rust hosts) in [Establish and renewal-prune saskatoon](../procedures/establish-saskatoon.md) |
| Planting & Suckers | Dig healthy spring suckers before budbreak and prune cut shoots back to `2 inches`; plant bareroot/potted stock in wide holes settled with water and mulch cleanly in [Establish and renewal-prune saskatoon](../procedures/establish-saskatoon.md) |
| Care & Renewal Pruning | Years 1–3 trim only damaged/dead stems; from Yr 3 onward prune late-winter dormant wood—remove `~1/3` of oldest canes yearly to renew productive `2–4 yr` wood, open airflow, and check biennial bearing in [Establish and renewal-prune saskatoon](../procedures/establish-saskatoon.md) |
| Diagnostics / Investigate | Triage angular sunken spots starting on lower leaves + white 5-celled conidia (`Entomosporium mespili`) vs. black pycnidia in green leaf halos (`Microsphaeropsis`) vs. swollen spiked orange tubes on fruit/twigs (`Gymnosporangium` rust near junipers) vs. cloudy ooze & shepherd's crooks (`Erwinia amylovora` fire blight) vs. underside black soot (`Apiosporina`) vs. brown rot mummies (`Monilinia amelanchieris`) in [Net, harvest, diagnose, and preserve saskatoon](../procedures/harvest-saskatoon.md) |
| Harvest & Storage | Net trees early against birds; pick cool dry mornings once >=2/3 cluster fruit reaches uniform dark purple-blue; roll down a slanted towel to clean; chill promptly (1 wk home / 10–14 d max) or freeze at 0°F/-20°C up to 9–24 mo; note Penn State freezer-only vs. UAF Alaska tested canning split in [Net, harvest, diagnose, and preserve saskatoon](../procedures/harvest-saskatoon.md) |
| Safety / Livestock | Leaves contain cyanogenic glycosides toxic to browsing livestock; pass cooked sauces through a food mill to remove amygdalin/prunasin-bearing seeds |
| Sources & Gaps | [Source inspection](../sources/saskatoon-research.md) documents CAES/UMN/PSU disease diagnostics, USU pruning/cultivars, PSU vs. UAF canning disagreement, and missing commercial mechanical-shaker bruise thresholds |

No supplied firsthand garden report is attached to this draft profile.

[^ncsu-saskatoon]: [NCSU Extension Gardener Plant Toolbox — Amelanchier alnifolia](https://plants.ces.ncsu.edu/plants/amelanchier-alnifolia/).
[^usda-amal2]: [USDA NRCS Plant Guide — Saskatoon Serviceberry (Amelanchier alnifolia, AMAL2)](https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_amal2.pdf).
[^usu-serviceberry]: [USU Extension — How to Grow Serviceberries in Your Garden](https://extension.usu.edu/yardandgarden/research/serviceberry-in-the-garden).
[^psu-serviceberry]: [Penn State Extension — Serviceberry in the Garden and in the Kitchen](https://extension.psu.edu/serviceberry-in-the-garden-and-in-the-kitchen).
[^umn-serviceberry]: [UMN Extension — Serviceberry](https://extension.umn.edu/garden-and-home/yard-and-garden/lawns-and-landscapes-in-minnesota/trees-and-shrubs/serviceberry).
[^pmc-saskatoon]: [Li et al. 2025/2026 (PMC13022111) — Saskatoon berry (Amelanchier alnifolia) review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13022111/).
