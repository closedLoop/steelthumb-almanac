---
type: Source
title: 'Rose Petals and Hips Research'
description: 'Primary extension, botanical, and food-safety evidence summary for culinary Rosa petals and rose hips, including unresolved cultivar and yield gaps.'
status: draft
sources:
  - id: rhs_edible_flowers
    title: 'Edible Flowers: Growing and Using | RHS Advice'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
  - id: uaf_wild_roses
    title: 'Wild Roses (FNH-00114) | UAF Cooperative Extension Service'
    resource: https://www.uaf.edu/ces/publications/database/food/wild-roses.php
  - id: mofga_rosa_rugosa
    title: 'Rosa rugosa | MOFGA Organic Fact Sheet'
    resource: https://www.mofga.org/resources/flowers/rosa-rugosa/
  - id: ncsu_rosa_rugosa
    title: 'Rosa rugosa | NC State Extension Gardener Plant Toolbox'
    resource: https://plants.ces.ncsu.edu/plants/rosa-rugosa/
  - id: rhs_roses_grow
    title: 'How to grow roses | RHS Growing Guide'
    resource: https://www.rhs.org.uk/plants/roses/growing-guide
  - id: rhs_shrub_prune
    title: 'Pruning shrub roses | RHS Gardening Advice'
    resource: https://www.rhs.org.uk/plants/roses/shrub/pruning-guide
  - id: rhs_rosa_gallica
    title: 'Rosa gallica (G) | French rose | RHS Plant Details'
    resource: https://www.rhs.org.uk/plants/40460/rosa-gallica-g/details
  - id: rhs_rosa_damascena
    title: 'Rosa x damascena (D) | damask rose | RHS Plant Details'
    resource: https://www.rhs.org.uk/plants/33926/rosa-%C3%97-damascena-d/details
  - id: isu_roses_select
    title: 'How to Select and Use Roses in the Garden | Iowa State University Extension'
    resource: https://yardandgarden.extension.iastate.edu/how-to/how-select-and-use-roses-garden
  - id: pmc_rosehip_anatomy
    title: 'Rapid characterization of hypanthium and seed in wild and cultivated rosehip | PMC8074960'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8074960/
  - id: thermofisher_rosehip
    title: 'f330 Rose hip Allergen Encyclopedia | Thermo Fisher Scientific'
    resource: https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/f330.html
  - id: grin_rosa_canina
    title: 'Rosa canina L. | USDA ARS GRIN-Global Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=5309
  - id: grin_rosa_rugosa
    title: 'Rosa rugosa Thunb. | USDA ARS GRIN-Global Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32156
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-rose-pruning-vs-hip-disagreement
      kind: descriptive
      statement: 'General ornamental rose guides prescribe deadheading through summer for continuous petals, whereas hip-production practice intentionally halts deadheading mid-summer so spent blooms set ripe autumn pseudo-fruits.'
      evidence:
        - source_id: rhs_roses_grow
          relation: qualifies
          locator: 'Deadheading section'
        - source_id: rhs_shrub_prune
          relation: supports
          locator: 'Hips and autumn retention'
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Hips seasonal timing'
    - id: source-rose-hip-ripeness-tradeoff
      kind: descriptive
      statement: 'Slightly underripe firm red hips are easiest to slit and de-seed cleanly by knife before drying, whereas post-frost soft hips are sweeter and suit simmered, sieved, or jelly-bag-strained preparations.'
      evidence:
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Hips & To Dry Rose Hips'
    - id: source-rose-open-research-gaps
      kind: hypothesis
      statement: 'Primary gaps remain in cultivar-level edible petal fresh-weight yield, postharvest ascorbic acid retention across drying temperatures, and low-sucker urban cultivars matching R. rugosa hip flesh thickness.'
      evidence:
        - source_id: ncsu_rosa_rugosa
          relation: qualifies
          locator: 'Cultivars / Varieties and invasiveness'
        - source_id: pmc_rosehip_anatomy
          relation: qualifies
          locator: 'Abiotic variation in hypanthium constituents'
---
# Rose Petals and Hips Research

Synthesis backing [Rose Petals and Hips](../crops/rose-petals-and-hips.md), [Establish Rose Petals and Hips](../procedures/establish-rose-petals-and-hips.md), and [Harvest and Prepare Rose Petals and Hips](../procedures/harvest-rose-petals-and-hips.md).

## Coverage map

| Topic | Established from primary sources | Open gaps / next evidence |
| :--- | :--- | :--- |
| **Species & uses** | *R. rugosa*, *R. canina*, *R. gallica*, *R. × damascena*, *R. acicularis* verified via USDA GRIN, RHS, NC State, and UAF[^grin_rosa_rugosa][^grin_rosa_canina][^rhs_rosa_damascena][^uaf_wild_roses] | Standardized cultivar comparison of petal mass vs. hip pulp ratio |
| **Pesticide boundary** | Zero approved home pesticides for edible flowers; >=3-month clean hold for non-culinary stock; exhaust/herbicide exclusion[^rhs_edible_flowers][^uaf_wild_roses][^mofga_rosa_rugosa] | Wash-off vs. systemic persistence half-life benchmarks by rose fungicide |
| **Site & management** | Full sun, pH 5.5–7.0 (*R. rugosa*), basal watering, 10 cm stem mulch gap, Zone 3+ winter chill requirement[^mofga_rosa_rugosa][^rhs_roses_grow] | Low-sucker *R. rugosa* hybrid hip performance trials |
| **Hip irritant anatomy & cleaning** | Hypanthium encloses 20–120 hard two-pronged achenes + mechanical-irritant hairs; slitting/scraping vs. fine mesh or un-squeezed cheesecloth[^pmc_rosehip_anatomy][^thermofisher_rosehip][^uaf_wild_roses][^ncsu_rosa_rugosa] | Ascorbic acid retention curves comparing 45 C vs. 60 C dehydration |

## Retained disagreements and practical trade-offs

<a id="source-rose-pruning-vs-hip-disagreement"></a>
- **Deadheading vs. hip crop:** Standard ornamental rose guidance promotes continuous deadheading for extended summer blooms[^rhs_roses_grow], while shrub-rose hip guidance and food extension publications intentionally suspend deadheading after mid-summer so pollinated receptacles develop autumn hips[^rhs_shrub_prune][^uaf_wild_roses]. Both rules are preserved conditionally rather than flattened.

<a id="source-rose-hip-ripeness-tradeoff"></a>
- **Hip harvest ripeness:** Post-frost hips taste sweeter, yet slightly underripe firm hips slit and shed their internal achenes and hairs far more cleanly before drying or candying; mushy frost-softened hips are better routed to simmered, sieved, or un-squeezed jelly-bag extractions[^uaf_wild_roses].

<a id="source-rose-open-research-gaps"></a>
## Next-evidence queue

- **Missing:** Cultivar-specific culinary petal yield (`g/shrub`) and non-invasive *R. rugosa* hip pulp thickness trials. **Affected decision:** Selecting compact urban patio or non-invasive hedge cultivars for dual petal-plus-hip harvest. **Next evidence:** Search peer-reviewed breeding/POMOLOGY extension trials of *Rosa rugosa* hybrids and *Rosa villosa* ('Karpatia') orchards.
- **Missing:** Quantitative vitamin C loss at `45–60 °C` dehydrator schedules on cleaned rose hip shells. **Affected decision:** Optimizing drying temperature without browning or ascorbic degradation. **Next evidence:** Fetch open-access postharvest food-chemistry studies on *R. canina* dehydration curves.

[^rhs_edible_flowers]: [Edible Flowers: Growing and Using | RHS Advice](https://www.rhs.org.uk/herbs/edible-flowers)
[^uaf_wild_roses]: [Wild Roses (FNH-00114) | UAF Cooperative Extension Service](https://www.uaf.edu/ces/publications/database/food/wild-roses.php)
[^mofga_rosa_rugosa]: [Rosa rugosa | MOFGA Organic Fact Sheet](https://www.mofga.org/resources/flowers/rosa-rugosa/)
[^ncsu_rosa_rugosa]: [Rosa rugosa | NC State Extension Gardener Plant Toolbox](https://plants.ces.ncsu.edu/plants/rosa-rugosa/)
[^rhs_roses_grow]: [How to grow roses | RHS Growing Guide](https://www.rhs.org.uk/plants/roses/growing-guide)
[^rhs_shrub_prune]: [Pruning shrub roses | RHS Gardening Advice](https://www.rhs.org.uk/plants/roses/shrub/pruning-guide)
[^rhs_rosa_gallica]: [Rosa gallica (G) | French rose | RHS Plant Details](https://www.rhs.org.uk/plants/40460/rosa-gallica-g/details)
[^rhs_rosa_damascena]: [Rosa x damascena (D) | damask rose | RHS Plant Details](https://www.rhs.org.uk/plants/33926/rosa-%C3%97-damascena-d/details)
[^isu_roses_select]: [How to Select and Use Roses in the Garden | Iowa State University Extension](https://yardandgarden.extension.iastate.edu/how-to/how-select-and-use-roses-garden)
[^pmc_rosehip_anatomy]: [Rapid characterization of hypanthium and seed in wild and cultivated rosehip | PMC8074960](https://pmc.ncbi.nlm.nih.gov/articles/PMC8074960/)
[^thermofisher_rosehip]: [f330 Rose hip Allergen Encyclopedia | Thermo Fisher Scientific](https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/f330.html)
[^grin_rosa_canina]: [Rosa canina L. | USDA ARS GRIN-Global Taxonomy](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=5309)
[^grin_rosa_rugosa]: [Rosa rugosa Thunb. | USDA ARS GRIN-Global Taxonomy](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32156)
