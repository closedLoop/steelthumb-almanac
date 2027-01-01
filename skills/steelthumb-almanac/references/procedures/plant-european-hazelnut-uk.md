---
type: Procedure
title: Plant cobnuts and filberts in a UK garden
description: Shared RHS establishment for nursery-prepared bare-root C. avellana and
  C. maxima nut stock.
status: draft
sources:
- id: rhs-hazel
  title: RHS Advice Team — Cobnuts and filberts
  resource: https://www.rhs.org.uk/nuts/cobnuts-filberts
- id: rhs-trees
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a sheltered, well-drained site in sun or light shade, outside frost
      pockets.
    applicability:
      conditions: UK nut-producing cobnut and filbert guidance; C. avellana and C.
        maxima.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Growing cobnuts and filberts
  - id: layout
    kind: recommendation
    statement: RHS groups trees 5 m apart and advises supplier-confirmed compatible
      cultivars.
    applicability:
      conditions: UK ground-grown cobnuts and filberts; not a compact-container layout.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Pollination
    quantity:
      property: tree_spacing
      unit: m
      value: 5
      basis: RHS grouped planting, not universal orchard density.
  - id: season
    kind: recommendation
    statement: Plant dormant stock between November and March in the UK.
    applicability:
      conditions: UK seasonal window; adjust using local dormancy and soil conditions.
    evidence:
    - source_id: rhs-hazel
      relation: supports
      locator: Growing cobnuts and filberts
  - id: soak
    kind: recommendation
    statement: Soak bare roots for about 30 minutes before planting.
    applicability:
      conditions: General RHS woody-plant method applied to nursery-prepared bare-root
        hazel.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Guide to planting
    quantity:
      property: preplant_soak_duration
      unit: min
      value: 30
      basis: Approximate bare-root soak immediately before planting.
  - id: position
    kind: recommendation
    statement: Spread roots in a fitting hole; leave the first root flare at final
      soil level.
    applicability:
      conditions: RHS general planting method; do not substitute Oregon top-root depth.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Guide to planting
  - id: finish
    kind: recommendation
    statement: Backfill with soil, firm gently and water; omit planting-time fertilizer.
    applicability:
      conditions: RHS ground establishment.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Site preparation; Guide to planting
  - id: water
    kind: recommendation
    statement: 'Check soil beside the roots before watering when uncertain: wet-root
      stress can resemble drought.'
    applicability:
      conditions: Newly planted ground-grown shrubs; no fixed water volume.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: Aftercare — Watering
  relations:
  - predicate: applies_to
    target: /crops/european-hazelnut.md
  - predicate: applies_to
    target: /crops/corylus-maxima.md
---

# Plant cobnuts and filberts in a UK garden

For [European hazelnut](../crops/european-hazelnut.md) and [Corylus maxima filbert](../crops/corylus-maxima.md). RHS explicitly includes both species; retain actual nursery identity and local suitability.

Before starting, resolve cultivar identity, pollen partners, mature space and local disease suitability. Have a spade, water and nursery instructions identifying the root flare and any graft. This route is for small, nursery-prepared bare-root plants; root surgery, graft burial and large-tree staking are not supplied here. If the flare is unclear, obtain nursery advice before setting depth. Avoid frozen or waterlogged ground under the RHS planting guidance.[^rhs-trees]

<a id="site"></a>
Use a sheltered, well-drained site in sun or light shade, outside frost pockets.[^rhs-hazel]

<a id="layout"></a>
RHS groups trees 5 m apart and advises supplier-confirmed compatible cultivars.[^rhs-hazel]

<a id="season"></a>
Plant dormant stock between November and March in the UK.[^rhs-hazel]

<a id="soak"></a>
Soak bare roots for about 30 minutes before planting.[^rhs-trees]

<a id="position"></a>
Spread roots in a fitting hole; leave the first root flare at final soil level.[^rhs-trees]

<a id="finish"></a>
Backfill with soil, firm gently and water; omit planting-time fertilizer.[^rhs-trees]

<a id="water"></a>
Check soil beside the roots before watering when uncertain: wet-root stress can resemble drought.[^rhs-trees]

## Follow-up and limits

Inspect moisture below the surface and record new growth. If foliage declines, compare root-zone wetness, planting depth and physical damage before adding water or nutrients. Seek nursery diagnosis when decline persists, and record subsequent growth after any advised correction. For suitable young own-root whips, continue with [formative training](train-young-cobnuts-filberts.md); obtain a different plan for other stock and a site-specific nutrient recommendation; this page does not provide a complete annual care calendar.

This is an editorial application of general RHS tree planting to its hazelnut site/season guidance. OSU's orchard method uses a different top-root depth plus a settling allowance; it is not blended into the flare-level method. See [source differences](../sources/european-hazelnut-research.md). [Crop hub](../crops/european-hazelnut.md).


[^rhs-hazel]: [RHS Advice Team — Cobnuts and filberts](https://www.rhs.org.uk/nuts/cobnuts-filberts).
[^rhs-trees]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).
