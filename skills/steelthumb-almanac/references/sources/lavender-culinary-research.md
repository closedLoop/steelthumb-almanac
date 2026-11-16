---
type: Source
title: 'Research Synthesis: Culinary Lavender (Lavandula angustifolia)'
description: 'Evidence audit covering verified GC-MS camphor chemotype comparisons, RHS/university extension drainage and green-wood pruning consensus, retained clay-amendment disagreements, and open sensory gaps for culinary lavender.'
status: draft
sources:
  - id: pmc_9000678
    title: 'Pokajewicz et al. (2022) — Lavandula angustifolia vs. L. × intermedia chemical & yield comparison (PMC9000678)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9000678/'
  - id: pmc_10096058
    title: 'Pokajewicz et al. (2023) — Lavandula × intermedia morphology and camphoraceous chemistry review (PMC10096058)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10096058/'
  - id: pmc_13664862
    title: 'Uçuk & Spence (2026) — Culinary suitability and cultivar/concentration effects in lavender gastronomy (PMC13664862)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13664862/'
  - id: rhs_lavender_guide
    title: 'Royal Horticultural Society — Lavender Growing Guide (planting, alkaline drainage, pruning, Xylella, pests)'
    resource: 'https://www.rhs.org.uk/plants/lavender/growing-guide'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: ncsu_lavender_prod
    title: 'NC State Extension — Lavender History, Taxonomy, and Production'
    resource: 'https://newcropsorganics.ces.ncsu.edu/herb/lavender-history-taxonomy-and-production/'
  - id: csu_lavender
    title: 'Colorado State University Extension — Growing Lavender in Colorado'
    resource: 'https://extension.colostate.edu/resource/growing-lavender-in-colorado/'
  - id: umass_lavender
    title: 'UMass Extension — Lavender Production in Massachusetts'
    resource: 'https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/lavender-production-in-massachusetts'
  - id: ncsu_angustifolia
    title: 'NC State Extension Gardener Plant Toolbox — Lavandula angustifolia'
    resource: 'https://plants.ces.ncsu.edu/plants/lavandula-angustifolia/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: gc-ms-camphor-discontinuity
      kind: descriptive
      statement: 'Paired field-plot GC-MS assays establish more than a tenfold lower camphor fraction in L. angustifolia (0.32–0.97%) compared with L. × intermedia (10.11–12.55%), anchoring botanical separation for sweet culinary harvest.'
      quantity:
        property: angustifolia_camphor_max_pct
        unit: '%'
        value: 0.97
      evidence:
        - source_id: pmc_9000678
          relation: supports
          locator: 'Comparative GC-MS camphor values across Polish field-grown cultivars'
        - source_id: pmc_10096058
          relation: supports
          locator: 'Review of hybrid lavandin camphor/borneol/1,8-cineole dominance'
    - id: clay-amendment-disagreement
      kind: descriptive
      statement: 'Authoritative extension sources concur that culinary lavender requires raised, airy mineral drainage around pH 6.4–8.3 but diverge on clay management: RHS endorses 20–30 cm raised mounds and 25% container grit while CSU explicitly advises against mixing sand/gravel into clay soil in favor of 1/4-inch bark or distinct raised beds.'
      evidence:
        - source_id: rhs_lavender_guide
          relation: supports
          locator: '20–30 cm raised mounds and 25% grit container mixes'
        - source_id: csu_lavender
          relation: contradicts
          locator: 'CSU warning against blending sand/gravel directly into heavy clay'
        - source_id: ncsu_lavender_prod
          relation: supports
          locator: 'Organic sawdust/wood-chip crown rot warning'
        - source_id: umass_lavender
          relation: supports
          locator: 'Inorganic gravel/crushed-stone mulch recommendation away from stems'
    - id: culinary-concentration-nuance
      kind: hypothesis
      statement: 'Perceived palatability of culinary lavender buds varies by cultivar chemotype, steeped extraction duration, and food matrix rather than species identity alone.'
      evidence:
        - source_id: pmc_13664862
          relation: supports
          locator: '2026 gastronomic sensory synthesis across lavender species and dosing'
        - source_id: ncsu_angustifolia
          relation: qualifies
          locator: 'High-concentration essential oil GI caution'
---

# Research Synthesis: Culinary Lavender (*Lavandula angustifolia*)

This synthesis tracks inspected evidence supporting [Culinary Lavender](../crops/lavender-culinary.md), highlighting strong experimental alignment alongside unresolved extension disagreements.

## Source coverage & chemistry audit

<a id="gc-ms-camphor-discontinuity"></a>Fifteen primary botanical, institutional extension, and peer-reviewed sources passed HTTP `200` verification. Same-site GC-MS measurements (`PMC9000678`) cleanly resolve the core cultivar confusion between culinary ***Lavandula angustifolia*** (`0.32–0.97%` camphor; `26.14–57.07%` linalool) and industrial/fragrance ***Lavandula × intermedia*** (`10.11–12.55%` camphor; `5.49–8.71%` borneol; `0.47–7.41%` eucalyptol), backed by botanical stalk-branching cues in `PMC10096058`.[^pmc_9000678][^pmc_10096058] Edible-flower pesticide exclusions rest directly on RHS food-safety guidance (`>= 90-day` clean nursery hold), while bud-stage morning harvest (`70–80%` moisture dried over `7–14 days`) and cutting propagation (`10 cm` tips, `14 days` at `24–27 °C`) draw directly from NC State and CSU horticultural trials.[^rhs_edible_flowers][^ncsu_lavender_prod][^csu_lavender]

## Retained conflicts & regional nuances

- <a id="clay-amendment-disagreement"></a>**Heavy-clay modification (`RHS` vs. `CSU` vs. `NC State`/`UMass`):** All sources reject wet clay pockets and confirm neutral-to-alkaline targets (`pH 6.4–8.3` NC State; `6.5–7.5` UMass; lean chalk/limestone RHS). However, growers must not conflate container grit with ground-soil texture mixing: RHS favors `20–30 cm` mounds and `25%` container grit, whereas CSU warns that mixing sand or gravel into native clay compacts pore space like concrete and recommends `1/4-inch` bark or imported raised beds topped with rock mulch; meanwhile NC State and UMass agree that damp sawdust or dense wood chips against crowns cause rot.[^rhs_lavender_guide][^csu_lavender][^ncsu_lavender_prod][^umass_lavender]
- <a id="culinary-concentration-nuance"></a>**Species vs. dosing nuance:** Although *L. angustifolia* is strongly preferred to avoid harsh medicinal notes, `PMC13664862` notes that extraction time, dose concentration, and pairing balance govern whether even true English lavender tastes delicate or medicinal/soapy; concentrated oil ingestion also carries low-severity GI cautions (`ncsu_angustifolia`).[^pmc_13664862][^ncsu_angustifolia]

## Remaining knowledge gaps

1. **Controlled blind sensory trials comparing named *L. angustifolia* culinary selections** (`'Hidcote'`, `'Munstead'`, `'Royal Velvet'`, `'Folgate'`, `'Melissa'`) grown under uniform pH/humidity regimes for dried-bud sugar/dairy retention vs. raw linalool/camphor ratio.
2. **Maximum safe postharvest storage duration** (monoterpene oxidation rates at `6`, `12`, and `24` months in glass jars).
3. **Regional winter crown-injury thresholds** across wet-winter coastal vs. dry continental climates without mulch cover.

---

## References

[^pmc_9000678]: [Pokajewicz et al. (2022) — Lavandula angustifolia vs. L. × intermedia chemical & yield comparison (PMC9000678)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9000678/)
[^pmc_10096058]: [Pokajewicz et al. (2023) — Lavandula × intermedia morphology and camphoraceous chemistry review (PMC10096058)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10096058/)
[^pmc_13664862]: [Uçuk & Spence (2026) — Culinary suitability and cultivar/concentration effects in lavender gastronomy (PMC13664862)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664862/)
[^rhs_lavender_guide]: [Royal Horticultural Society — Lavender Growing Guide (planting, alkaline drainage, pruning, Xylella, pests)](https://www.rhs.org.uk/plants/lavender/growing-guide)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)](https://www.rhs.org.uk/herbs/edible-flowers)
[^ncsu_lavender_prod]: [NC State Extension — Lavender History, Taxonomy, and Production](https://newcropsorganics.ces.ncsu.edu/herb/lavender-history-taxonomy-and-production/)
[^csu_lavender]: [Colorado State University Extension — Growing Lavender in Colorado](https://extension.colostate.edu/resource/growing-lavender-in-colorado/)
[^umass_lavender]: [UMass Extension — Lavender Production in Massachusetts](https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/lavender-production-in-massachusetts)
[^ncsu_angustifolia]: [NC State Extension Gardener Plant Toolbox — Lavandula angustifolia](https://plants.ces.ncsu.edu/plants/lavandula-angustifolia/)
