---
type: Crop
title: 'Cranberry (Vaccinium macrocarpon)'
description: 'Evergreen trailing Ericaceae bog vine grown in strongly acidic coarse sand or upland moisture-retentive beds; separates upland dry-rake fresh production from commercial wet-flood processing.'
status: draft
sources:
- id: ncsu-cranberry
  title: 'NCSU Extension Gardener Plant Toolbox — Vaccinium macrocarpon'
  resource: https://plants.ces.ncsu.edu/plants/vaccinium-macrocarpon/
- id: umass-homeowner
  title: 'UMass CAFE — Homeowners Guide to Cranberry Vine Propagation'
  resource: https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/homeowners-guide-to-cranberry-vine-propagation
- id: umass-cp08
  title: 'UMass Extension CP-08 — Cranberry Production: A Guide for Massachusetts'
  resource: https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf
- id: umass-diseases
  title: 'UMass CAFE — Cranberry Diseases'
  resource: https://www.umass.edu/agriculture-food-environment/services/pesticide-education/massachusetts-pesticide-certification-manual-cranberries-category-no-30/cranberry-diseases
- id: umaine-growing
  title: 'UMaine Cooperative Extension — How to Grow Cranberries'
  resource: https://extension.umaine.edu/cranberries/growing-cranberries/
- id: umaine-lookalike
  title: 'UMaine Cooperative Extension — Highbush Cranberry (not a true cranberry)'
  resource: https://extension.umaine.edu/cranberries/highbush-cranberry/
- id: cccga-dry-harvest
  title: 'Massachusetts Cranberries (CCCGA) — How Cranberries Grow: Dry Harvest'
  resource: https://www.cranberries.org/dry-harvest
- id: psu-preserving-cranberries
  title: 'Penn State Extension — Preserving Cranberries'
  resource: https://extension.psu.edu/preserving-cranberries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: 'Large or American cranberry (Vaccinium macrocarpon, Ericaceae; previously Oxycoccus macrocarpus) is a low-growing evergreen woody trailing vine native to North America that fruits on vertical upright shoots rising from horizontal runners rather than on erect Rosaceae or highbush canes.'
    applicability:
      conditions: Cultivated vines grown for tart four-chambered berries; exclude small-fruited highbush Viburnum lookalikes.
    evidence:
    - source_id: ncsu-cranberry
      relation: supports
      locator: Description / Attributes
    - source_id: umass-cp08
      relation: supports
      locator: Botany and Basic Farm Features
  - id: acid-sand-peat
    kind: recommendation
    statement: 'Maintain strongly acidic soil pH between 4.0 and 5.2 (under 5.0 ideal in home upland guidance) with steady non-alkaline freshwater moisture and good drainage; despite aquatic harvest imagery, cranberry roots lack root hairs and fail in stagnant waterlogged conditions.'
    quantity:
      property: soil_ph
      min: 4.0
      max: 5.2
      unit: pH
    applicability:
      conditions: Both upland home gardens and engineered commercial sand-over-peat beds.
    evidence:
    - source_id: ncsu-cranberry
      relation: supports
      locator: Description
    - source_id: umass-homeowner
      relation: supports
      locator: Is the soil ready to support cranberry growth? / Will I need to do any special preparation prior to planting?
  - id: harvest-split
    kind: descriptive
    statement: 'Production separates dry-harvested fresh fruit (roughly 5 percent of Massachusetts tonnage, picked when vines are completely dry with hand scoops or mechanical combs) from wet-harvested processing fruit (roughly 95 percent, dislodged in a 5-to-6-inch shallow flood with rotating water reels so buoyant berries float).'
    applicability:
      conditions: Commercial bogs versus upland home beds without containment dikes.
    evidence:
    - source_id: cccga-dry-harvest
      relation: supports
      locator: 'How Cranberries Grow: Dry Harvest'
    - source_id: umass-cp08
      relation: supports
      locator: Harvesting and Handling Cranberries
  - id: lookalike-distinction
    kind: descriptive
    statement: 'Highbush cranberry (Viburnum opulus var. americanum, Caprifoliaceae) is an 8-to-15-foot deciduous shrub with opposite three-lobed leaves and single-stoned drupes rather than a true creeping evergreen Vaccinium cranberry, and is frequently mislabeled in nurseries as the bitter European form (Viburnum opulus var. opulus).'
    applicability:
      conditions: Foraging, nursery purchasing, and common-name disambiguation.
    evidence:
    - source_id: umaine-lookalike
      relation: supports
      locator: Introduction / Plant Description / FAQs
---

# Cranberry (*Vaccinium macrocarpon*)

<a id="identity"></a>
Large or American cranberry (*Vaccinium macrocarpon*, Ericaceae; previously *Oxycoccus macrocarpus*) is a low-growing evergreen woody trailing vine native to North America that fruits on vertical upright shoots rising from horizontal runners rather than on erect highbush canes.[^ncsu-cranberry][^umass-cp08]

<a id="acid-sand-peat"></a>
Maintain strongly acidic soil pH between 4.0 and 5.2 (under 5.0 ideal in home upland guidance) with steady non-alkaline freshwater moisture and good drainage; despite aquatic harvest imagery, cranberry roots are tender and fail in stagnant waterlogged soils.[^ncsu-cranberry][^umass-homeowner] Cranberries differ fundamentally from broadleaf-tolerant Rosaceae berry shrubs (*Aronia*, *Amelanchier*): they require strongly acidic conditions, ammonium-based nitrogen, winter desiccation protection once frozen, and coarse sanding to anchor runners.[^umass-homeowner][^umaine-growing]

<a id="harvest-split"></a>
Production separates dry-harvested fresh fruit (roughly 5% of Massachusetts tonnage, picked when vines are completely dry with hand scoops or mechanical combs) from wet-harvested processing fruit (roughly 95%, dislodged in a 5-to-6-inch shallow flood with rotating water reels so buoyant berries float).[^cccga-dry-harvest][^umass-cp08] Home upland beds use the dry-rake or hand-picking route because standing floods bruise berries and introduce storage-rot spores through stem scars and punctures.[^umass-diseases]

<a id="lookalike-distinction"></a>
Do not confuse true *Vaccinium macrocarpon* with highbush cranberry (*Viburnum opulus* var. *americanum*, Caprifoliaceae), an 8-to-15-foot deciduous shrub with opposite three-lobed leaves and single-seeded drupes whose nursery stock is sometimes the bitter European *V. opulus* var. *opulus*.[^umaine-lookalike] True cranberries hold four internal air chambers that make sound fresh fruit bounce and float.[^psu-preserving-cranberries]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select rooted cuttings (`Early Black`, `Howes`, `Stevens`, `Crimson Queen`, `Pilgrim`, `Ben Lear`) matching harvest window and field-rot resistance rather than slow unverified seed; see [Establish cranberries](../procedures/establish-cranberry.md) |
| Site / Soil / pH | Full sun, Zone 3a–7b, ~3 months winter chill at 32–45°F; well-drained acidic sand/peat or amended bed at pH 4.0–5.2 fertilized with non-alkaline fresh water; see [Establish cranberries](../procedures/establish-cranberry.md) |
| Planting / Spacing | 1 rooted cutting per ft² (home bed) or 1–2 tons/A unrooted mowed vines commercial on 4–10 in coarse sand; spring May planting before summer heat in [Establish cranberries](../procedures/establish-cranberry.md) |
| Care / Sanding / Pruning | Expect ~0.5–2 acre-in/wk water during drought, ammonium-N (`25–40 lb/A/yr` mature), winter mulch or flood protection, `0.5–2 in` coarse sand every 2–5 yr, and knife-rake thinning on dense home vines in [Establish cranberries](../procedures/establish-cranberry.md) |
| Diagnostics / Investigate | Scrape underground runner bark in wet circular dieback patches (olive-green to dark brown necrosis = *Phytophthora* root rot) vs. mid-late summer scattered salt-and-pepper tip death (`Phomopsis` upright dieback) vs. expanding dry-spot rings (`Fairy ring`) vs. upward non-fruiting blossoms (`False blossom`) in [Harvest and diagnose cranberries](../procedures/harvest-cranberry.md) |
| Harvest & Postharvest | ~80 days post-bloom (Sept–Nov); dry-pick completely dew-free foliage in afternoon for 2–4 wk crisper or 2–3+ mo cool storage (`4` air chambers bounce check); water-reel berries go strictly to cooked/frozen processing; blot washed berries completely dry before freezing in [Harvest and diagnose cranberries](../procedures/harvest-cranberry.md) |
| Safety / Lookalikes | Avoid stagnant water, saline/alkaline irrigation, and misidentified bitter *Viburnum opulus*; cook or follow tested boiling-water recipes for canned cranberry sauce in [Harvest and diagnose cranberries](../procedures/harvest-cranberry.md) |
| Sources & Gaps | [Source inspection](../sources/cranberry-research.md) logs commercial UMass/UMaine/UW guides, home upland constraints, and regional Wisconsin wet-raking differences; cultivar yield trials across Pacific Northwest sandy bogs remain unassessed |

No supplied firsthand garden report is attached to this draft profile.

[^ncsu-cranberry]: [NCSU Extension Gardener Plant Toolbox — Vaccinium macrocarpon](https://plants.ces.ncsu.edu/plants/vaccinium-macrocarpon/).
[^umass-homeowner]: [UMass CAFE — Homeowners Guide to Cranberry Vine Propagation](https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/homeowners-guide-to-cranberry-vine-propagation).
[^umass-cp08]: [UMass Extension CP-08 — Cranberry Production: A Guide for Massachusetts](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf).
[^umass-diseases]: [UMass CAFE — Cranberry Diseases](https://www.umass.edu/agriculture-food-environment/services/pesticide-education/massachusetts-pesticide-certification-manual-cranberries-category-no-30/cranberry-diseases).
[^umaine-growing]: [UMaine Cooperative Extension — How to Grow Cranberries](https://extension.umaine.edu/cranberries/growing-cranberries/).
[^umaine-lookalike]: [UMaine Cooperative Extension — Highbush Cranberry (not a true cranberry)](https://extension.umaine.edu/cranberries/highbush-cranberry/).
[^cccga-dry-harvest]: [Massachusetts Cranberries (CCCGA) — How Cranberries Grow: Dry Harvest](https://www.cranberries.org/dry-harvest).
[^psu-preserving-cranberries]: [Penn State Extension — Preserving Cranberries](https://extension.psu.edu/preserving-cranberries).
