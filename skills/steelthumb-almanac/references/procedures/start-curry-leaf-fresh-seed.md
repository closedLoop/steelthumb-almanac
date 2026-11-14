---
type: Procedure
title: Start curry leaf from fresh seed
description: Fruit selection and prompt sowing, with nursery depth and care inputs still required.
status: draft
sources:
- id: dasd-curry2016
  title: 'N. Kumar — Planting material production technology in seed propagated perennial spices: Clove,
    allspice and curry leaf; in DASD National Seminar proceedings, April 2016, pp. 171–175'
  resource: https://dasd.kerala.gov.in/wp-content/uploads/2025/01/Souvenir_for-web_single-file_test.pdf
- id: cau-curry2023
  title: Talamarla Yeswanth Mahidar Gowd, V. Mounika, Chandra Deo and Manjunathagowda D.C. — Good Agricultural
    Practices for Curry Leaf; CAU Pasighat volume, 2023; author-uploaded chapter
  resource: https://www.researchgate.net/profile/Yeswanth-Gowd/publication/373629638_Good_Agricultural_Practices_for_Important_Spices_of_North_East_India_-_Curry_Leaf/links/64f3779f827074313ff24e7a/Good-Agricultural-Practices-for-Important-Spices-of-North-East-India-Curry-Leaf.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fruit
    kind: recommendation
    statement: Collect ripe curry-leaf fruits from healthy trees eight to ten years old in the DASD nursery
      route.
    applicability:
      conditions: N. Kumar, DASD 2016 Indian nursery guidance, curry leaf seed route; incomplete environmental
        settings.
    evidence:
    - source_id: dasd-curry2016
      relation: supports
      locator: Printed page 175, curry-leaf summary point 1
    quantity:
      property: source_tree_age
      unit: years
      min: 8
      max: 10
      basis: Source nursery-stock selection guidance; not age of seedling to transplant.
  - id: fresh
    kind: recommendation
    statement: Remove fruit pulp and sow the curry-leaf seeds in nursery beds or polybags within three
      or four days of fruit collection.
    applicability:
      conditions: N. Kumar, DASD 2016 Indian nursery guidance, curry leaf seed route; incomplete environmental
        settings.
    evidence:
    - source_id: dasd-curry2016
      relation: supports
      locator: Printed page 174, Curry Leaf, final nursery paragraph
    quantity:
      property: collection_to_sowing_interval
      unit: days
      min: 3
      max: 4
      basis: Source says within 3–4 days; not a demonstrated maximum storage life.
  - id: shade
    kind: descriptive
    statement: Curry-leaf seeds germinate under shade and retain viability for only a short period.
    applicability:
      conditions: N. Kumar, DASD 2016 Indian nursery guidance, curry leaf seed route; incomplete environmental
        settings.
    evidence:
    - source_id: dasd-curry2016
      relation: supports
      locator: Printed page 174, DWD-1 paragraph
  - id: bed-sowing
    kind: recommendation
    statement: The 2023 chapter specifies curry-leaf seed sowing 1 cm deep in nursery rows 10 cm apart.
    applicability:
      conditions: CAU Pasighat 2023 Northeast India spices chapter, nursery-bed seed route; expert guidance,
        not a reported controlled germination trial.
    evidence:
    - source_id: cau-curry2023
      relation: supports
      locator: 'PDF page 11, Cultivation: Propagation, opening paragraph'
    quantity:
      property: nursery_seed_depth
      unit: cm
      value: 1
      basis: Nursery-bed depth; 10 cm is row spacing, not final field spacing.
  - id: emergence
    kind: recommendation
    statement: The chapter reports germination in approximately three weeks and calls for nursery moisture
      maintenance and weed removal.
    applicability:
      conditions: CAU Pasighat 2023 Northeast India spices chapter, nursery-bed seed route; expert guidance,
        not a reported controlled germination trial.
    evidence:
    - source_id: cau-curry2023
      relation: supports
      locator: 'PDF page 11, Cultivation: Propagation, opening paragraph'
    quantity:
      property: approximate_germination_interval
      unit: weeks
      value: 3
      basis: Approximate report without stated temperature, percentage or trial design; not a failure
        cutoff.
  relations:
  - predicate: applies_to
    target: /crops/curry-leaf.md
---

# Start curry leaf from fresh seed

Use correctly identified cultivated [curry-leaf tree](../crops/curry-leaf.md) fruit, labeled with its source and collection date. This partial nursery task combines the DASD stock-handling guidance with a separately attributed 2023 nursery-bed option below. Before sowing, obtain locally suitable medium and moisture instructions; bag size and a complete polybag route remain unresolved.

<a id="fruit"></a>
Collect ripe curry-leaf fruits from healthy trees eight to ten years old in the DASD nursery route.[^dasd-curry2016]

<a id="fresh"></a>
Remove fruit pulp and sow the curry-leaf seeds in nursery beds or polybags within three or four days of fruit collection.[^dasd-curry2016]

<a id="shade"></a>
Curry-leaf seeds germinate under shade and retain viability for only a short period.[^dasd-curry2016]

Editorial handling: separate seed from the fruit pulp without cutting the seed, label each lot and sow using the chosen bed option or a nursery-supplied bag protocol. Fruit here is propagation material, not a food recommendation. No numeric germination temperature, final emergence deadline or fertilizer recipe is supplied.

## Nursery-bed option from the 2023 chapter

<a id="bed-sowing"></a>
The 2023 chapter specifies curry-leaf seed sowing 1 cm deep in nursery rows 10 cm apart.[^cau-curry2023]

<a id="emergence"></a>
The chapter reports germination in approximately three weeks and calls for nursery moisture maintenance and weed removal.[^cau-curry2023]

These are a separate source's settings, not independent trial validation of the DASD method. Choose a bed medium and watering plan appropriate to the local nursery before using them. The source gives an equal-parts mixture but does not identify a mass or volume basis; no measured substrate recipe is inferred here. Within-row seed spacing is also unstated. The approximate emergence interval should trigger review of conditions, not automatic disposal of a seed lot.

Record emergence separately from later seedling survival. If emergence is poor, compare seed age, preparation, actual moisture and shade history before attributing failure to temperature or applying a treatment. Investigate wet collapsed seedlings through a nursery diagnosis rather than automatically watering more. Do not treat shoot emergence as readiness for field planting.

The existing [Tamil Nadu field route](establish-curry-leaf-tamil-nadu.md#stock) specifies seedling age; it does not supply this missing nursery-year management. Obtain acclimation and root-development advice before field transfer. For protected pots, use [protected-care context](tend-curry-leaf-under-cover.md), without importing field timing as indoor harvest readiness.

Keep seedling lots distinct from the named [DWD-1 clonal selection](../cultivars/curry-leaf-dwd1-suvasini.md). This task does not certify cultivar identity. [Sources](../sources/curry-leaf-research.md).


[^dasd-curry2016]: [N. Kumar — Planting material production technology in seed propagated perennial spices: Clove, allspice and curry leaf; in DASD National Seminar proceedings, April 2016, pp. 171–175](https://dasd.kerala.gov.in/wp-content/uploads/2025/01/Souvenir_for-web_single-file_test.pdf).

[^cau-curry2023]: [Talamarla Yeswanth Mahidar Gowd, V. Mounika, Chandra Deo and Manjunathagowda D.C. — Good Agricultural Practices for Curry Leaf; CAU Pasighat volume, 2023; author-uploaded chapter](https://www.researchgate.net/profile/Yeswanth-Gowd/publication/373629638_Good_Agricultural_Practices_for_Important_Spices_of_North_East_India_-_Curry_Leaf/links/64f3779f827074313ff24e7a/Good-Agricultural-Practices-for-Important-Spices-of-North-East-India-Curry-Leaf.pdf).
