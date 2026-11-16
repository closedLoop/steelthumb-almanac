---
type: Source
title: Loquat Research Sources
status: draft
sources:
  - id: grin_loquat
    title: 'USDA ARS GRIN-Global Taxon: Eriobotrya japonica (Thunb.) Lindl.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=15602
  - id: uf_mg050
    title: 'UF/IFAS Extension MG050: Loquat Growing in the Florida Home Landscape'
    resource: https://ask.ifas.ufl.edu/publication/MG050/pdf
  - id: morton_loquat
    title: 'Purdue NewCROP / Morton: Fruits of Warm Climates - Loquat (Eriobotrya japonica)'
    resource: https://hort.purdue.edu/newcrop/morton/loquat.html
  - id: ncsu_loquat
    title: 'NC State Extension Gardener Plant Toolbox: Eriobotrya japonica'
    resource: https://plants.ces.ncsu.edu/plants/eriobotrya-japonica/
  - id: uf_nassau_fireblight
    title: 'UF/IFAS Nassau Extension: Loquat Fire Blight Diagnostics and Management'
    resource: https://blogs.ifas.ufl.edu/nassauco/2017/07/13/q-wrong-loquat/
  - id: lsu_fireblight
    title: 'LSU AgCenter Pub 3054: Fire Blight (Erwinia amylovora)'
    resource: https://www.lsuagcenter.com/profiles/bneely/articles/page1588789771065
  - id: ucipm_fireblight
    title: 'UC IPM: Fire Blight Management Guidelines'
    resource: https://ipm.ucanr.edu/home-and-landscape/fire-blight/
  - id: icraf_loquat
    title: 'CIFOR-ICRAF Agroforestree Database: Eriobotrya japonica'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Eriobotrya_japonica.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: loquat-source-synthesis
      kind: descriptive
      statement: Verified HTTP 200 germplasm, subtropical extension, pathology, and agroforestry sources establish loquat winter-bloom freeze disparity, cluster thinning (+25-100% size), fire blight pruning/IPM conflicts, non-climacteric tree-ripe clipping, and amygdalin seed/skin cautions.
      evidence:
        - source_id: grin_loquat
          relation: supports
          locator: GRIN 15602
        - source_id: uf_mg050
          relation: supports
          locator: UF/IFAS MG050
        - source_id: morton_loquat
          relation: supports
          locator: Morton Loquat
        - source_id: ncsu_loquat
          relation: supports
          locator: NCSU Eriobotrya japonica
        - source_id: uf_nassau_fireblight
          relation: supports
          locator: UF Nassau Fire Blight
        - source_id: lsu_fireblight
          relation: supports
          locator: LSU Pub 3054
        - source_id: ucipm_fireblight
          relation: supports
          locator: UC IPM Fire Blight
        - source_id: icraf_loquat
          relation: supports
          locator: ICRAF Agroforestree Database
---

# Loquat Research Sources

<a id="loquat-source-synthesis"></a>Verified HTTP 200 source base backing [Loquat](../crops/loquat.md), [Establish Loquat](../procedures/establish-loquat.md), [Thin and Manage Fire Blight on Loquat](../procedures/prune-thin-loquat.md), and [Harvest and Prepare Loquat](../procedures/harvest-loquat.md).

## Source inventory

| Source ID | Focus | Type |
| :--- | :--- | :--- |
| `grin_loquat` | *Eriobotrya japonica* nomenclature and Rosaceae taxonomy | Germplasm database[^grin_loquat] |
| `uf_mg050` | Subtropical home cultivation: 8–10°F tree vs <27°F flowers, 2–3 ft mounding, post-Aug N cutoff, 4–10 fruit thinning, two-step clipping | University extension[^uf_mg050] |
| `morton_loquat` | Chinese vs Japanese cultivars, Japanese flower/seed freeze temps, quince rootstock, ~90 d harvest, PE bag internal browning, amygdalin toxicity | Botanical/horticultural compendium[^morton_loquat] |
| `ncsu_loquat` | Southeast U.S. <28°F fruit failure boundary, alkaline/salt tolerance, *Erwinia amylovora*, cyanogenic glycosides | University extension plant toolbox[^ncsu_loquat] |
| `uf_nassau_fireblight` | Loquat fire blight symptoms >60°F, 12–18 in sanitation cut, 1:9 bleach shear dip | University extension[^uf_nassau_fireblight] |
| `lsu_fireblight` | *Erwinia amylovora* honeybee/rain dispersal, reddish internal bark streaks, excess-N risk on loquat | University extension[^lsu_fireblight] |
| `ucipm_fireblight` | Node-junction cuts 6–8+ in below internal bark flecking, seasonal tool sterilization nuance | University IPM guideline[^ucipm_fireblight] |
| `icraf_loquat` | Gametophytic self-incompatibility, recalcitrant seed storage (5°C moist), acid soil preference, seed removal before cooking | Agroforestry database[^icraf_loquat] |

## Key disagreements & anomalies preserved

- **Cold-storage plastic bags:** UF/IFAS advises refrigerating in plastic bags for several weeks[^uf_mg050], whereas Morton warns prolonged cool storage in sealed polyethylene bags causes off-flavors, internal browning, and fungal rot[^morton_loquat].
- **Fire blight pruning & tool sterilization:** Humid southeastern extensions (UF/LSU) specify cutting 12–18 in below visible symptoms with 10% bleach between every cut[^uf_nassau_fireblight][^lsu_fireblight], whereas UC IPM stresses cutting to clean branch junctions 6–8+ in below internal bark flecking and notes dry summer/dormant cuts rarely transmit bacteria without tool dips compared with active spring cuts[^ucipm_fireblight].
- **Soil pH preference:** UF/IFAS and NC State confirm tolerance of alkaline/oolitic limestone soils when drained[^uf_mg050][^ncsu_loquat], while ICRAF reports preference for acidic over alkaline soils[^icraf_loquat].
- **Self-fertility:** UF/IFAS classifies home cultivars broadly as self-compatible with cross-pollination bonuses[^uf_mg050]; Morton and ICRAF show strict cultivar differences with Japanese/Indian selections often self-infertile[^morton_loquat][^icraf_loquat].
- **Upstream typo filtered:** The CIFOR-ICRAF PDF (`icraf_loquat` p. 4) prints `"60-75 m above the ground"` for juvenile heading height—an unmistakable unit typo for `60–75 cm` (`~2–2.5 ft`); avoided in OKF claims in favor of UF/IFAS's unambiguous `2–3 ft` tipping height.

## References

[^grin_loquat]: USDA ARS GRIN-Global Taxon: *Eriobotrya japonica* (Thunb.) Lindl., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=15602
[^uf_mg050]: UF/IFAS Extension HS5/MG050 (rev. 2023): *Loquat Growing in the Florida Home Landscape*, https://ask.ifas.ufl.edu/publication/MG050/pdf
[^morton_loquat]: Purdue NewCROP / Julia F. Morton, *Fruits of Warm Climates* — Loquat, https://hort.purdue.edu/newcrop/morton/loquat.html
[^ncsu_loquat]: NC State Extension Gardener Plant Toolbox: *Eriobotrya japonica*, https://plants.ces.ncsu.edu/plants/eriobotrya-japonica/
[^uf_nassau_fireblight]: UF/IFAS Nassau Extension (2017): *Q: What is wrong with my loquat?* (Fire Blight), https://blogs.ifas.ufl.edu/nassauco/2017/07/13/q-wrong-loquat/
[^lsu_fireblight]: LSU AgCenter Pub 3054: *Fire Blight*, https://www.lsuagcenter.com/profiles/bneely/articles/page1588789771065
[^ucipm_fireblight]: UC IPM: *Fire Blight Management Guidelines*, https://ipm.ucanr.edu/home-and-landscape/fire-blight/
[^icraf_loquat]: CIFOR-ICRAF Agroforestree Database: *Eriobotrya japonica*, https://apps.worldagroforestry.org/treedb/AFTPDFS/Eriobotrya_japonica.PDF
