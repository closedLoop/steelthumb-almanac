---
type: Procedure
title: Harvest and clean teff grain
description: Physical collection and small-batch cleaning; storage moisture and food processing remain
  separate research tasks.
status: draft
sources:
- id: adaptive-teff
  title: Teff, A. L. White — Adaptive Seeds
  resource: https://www.adaptiveseeds.com/product/grains/teff-a-l-white-organic/
- id: fao-teff
  title: 'TEF: Post-harvest Operations — Alemayehu Refera, IARO/FAO, reviewed May 2001'
  resource: https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_TEF.pdf
- id: adet-teff
  title: Sowing methods and seeding rates effects on yield and yield components of Tef at Adet — Mengie,
    Assefa and Jenber, Heliyon 7, e06519, 2021
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8020411/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: recommendation
    statement: For A. L. White, collect grain when dry seeds rub easily from the head.
    applicability:
      conditions: Adaptive Seeds A. L. White grain selection in the Pacific Northwest; supplier directions,
        not independent comparative trials.
    evidence:
    - source_id: adaptive-teff
      relation: supports
      locator: Harvest and Seed Saving
  - id: cut
    kind: descriptive
    statement: The Ethiopian account describes grasping plants and cutting near their base with a sickle.
    applicability:
      conditions: Alemayehu Refera, Ethiopian IARO/FAO historical account reviewed 2001; not a current
        national production prescription.
    evidence:
    - source_id: fao-teff
      relation: supports
      locator: Printed p. 30, section 2.1 Harvesting
  - id: clean
    kind: recommendation
    statement: Rub or flail seed free, screen it, then winnow using a fan or steady breeze.
    applicability:
      conditions: Adaptive Seeds A. L. White grain selection in the Pacific Northwest; supplier directions,
        not independent comparative trials.
    evidence:
    - source_id: adaptive-teff
      relation: supports
      locator: Harvest and Seed Saving
  - id: shattering
    kind: recommendation
    statement: Harvest before excessive drying to limit seed shattering.
    applicability:
      conditions: Alemayehu Refera, Ethiopian IARO/FAO historical account reviewed 2001; not a current
        national production prescription.
    evidence:
    - source_id: fao-teff
      relation: supports
      locator: Printed p. 30, section 2.1 Harvesting
  - id: adet-maturity
    kind: descriptive
    statement: The trial recorded physiological maturity when 90% of the stand became light yellow.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season on well-drained
        Nitisol; trial methods, not a universal growing prescription.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Section 2.4, maturity measurement
    quantity:
      property: maturity_observation_fraction
      unit: '%'
      value: 90
      basis: Trial plot criterion, not grain moisture or permission to store.
  relations:
  - predicate: applies_to
    target: /crops/teff.md
---

# Harvest and clean teff grain

## Prepare

Use correctly identified [grain teff](../crops/teff.md) from the recorded [planting](sow-teff-grain.md). Have cutting tools, a clean collection sheet or container, screens and a controllable fan or suitable breeze. Selecting clean collection surfaces and retaining a small test portion are editorial home-handling precautions. No screen aperture or airflow setting is supplied by the inspected supplier directions.

<a id="ripe"></a>
For A. L. White, collect grain when dry seeds rub easily from the head.[^adaptive-teff]

<a id="cut"></a>
The Ethiopian account describes grasping plants and cutting near their base with a sickle.[^fao-teff]

For the home pilot, place cut material on the prepared collection surface rather than assuming that every historical field-stacking practice is a household food-hygiene instruction. Inspect a small portion before processing the lot.

<a id="clean"></a>
Rub or flail seed free, screen it, then winnow using a fan or steady breeze.[^adaptive-teff]

<a id="shattering"></a>
Harvest before excessive drying to limit seed shattering.[^fao-teff]

Compare grain remaining with the chaff and grain lost beyond the collection area; reduce handling intensity or seek suitable equipment if losses are substantial. This is a proposed observation loop, not a demonstrated optimum. Record seed lot, date, ripeness and cleaning method. Separate weeds and suspect material and obtain advice on unexplained damage before food use.

## Drying and food-use boundary

The older compendium explicitly lacks a teff-specific moisture determination at harvest; its comparison with other cereals is not a teff storage target. Supplier visual readiness does not establish a measured shelf-stable endpoint. Drying conditions, representative moisture testing, calibrated equipment, packaging and storage life need their own evidence. For a lot already established as edible whole grain, [plain stovetop cooking](cook-whole-teff.md) is available separately. It does not resolve the drying/storage endpoint. Milling, injera fermentation, seed-saving isolation and germination testing remain outside this handling scope.

No yield, storage success or food safety outcome is asserted. [Source scope](../sources/teff-research.md) retains the historical and supplier contexts.


## Regional maturity observation

<a id="adet-maturity"></a>
The trial recorded physiological maturity when 90% of the stand became light yellow.[^adet-teff]

Use this as a documented observation convention when comparing regional trials. It does not establish grain dryness, a storage endpoint or the correct cutting date for every cultivar. Check the actual seed and use the cultivar-specific harvest route above; no counted maturity interval is inferred for A. L. White.

[^adaptive-teff]: [Teff, A. L. White — Adaptive Seeds](https://www.adaptiveseeds.com/product/grains/teff-a-l-white-organic/).
[^fao-teff]: [TEF: Post-harvest Operations — Alemayehu Refera, IARO/FAO, reviewed May 2001](https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_TEF.pdf).

[^adet-teff]: [Sowing methods and seeding rates effects on yield and yield components of Tef at Adet — Mengie, Assefa and Jenber, Heliyon 7, e06519, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8020411/).

The [Kenyan trial guide](../guides/teff-kenya-trial-methods.md#moisture) adds a post-threshing sample-count convention, not a moisture instrument method or storage threshold.

The [Dessie study’s second-harvest failure](../cultivars/teff-dessie.md#second-failure) shows why a scheduled repeat harvest must not be counted as grain output without its actual result.
