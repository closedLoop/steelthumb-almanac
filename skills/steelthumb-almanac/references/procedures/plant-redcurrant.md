---
type: Procedure
title: Plant a redcurrant bush
description: Ontario ground establishment and limited UK container inputs, with regional layout differences.
status: draft
sources:
- id: ontario-currant
  title: OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: rhs-red
  title: RHS Advice Team — How to grow redcurrants
  resource: https://www.rhs.org.uk/fruit/redcurrants/grow-your-own
- id: rhs-red-prune
  title: 'RHS Advice Team — Redcurrants and whitecurrants: pruning and training'
  resource: https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose moist, well-drained ground; assess nearby valuable five-needle pines because currants
      host white pine blister rust.
    applicability:
      conditions: OMAFRA Ontario home-garden redcurrant guidance; ground-grown nursery plants.
    evidence:
    - source_id: ontario-currant
      relation: supports
      locator: Planting Site, PDF page 2
  - id: ground
    kind: recommendation
    statement: In Ontario, plant dormant nursery stock in workable early-spring soil, 1.0–1.25 m apart.
      Spread roots, place top roots at least 1 inch below soil, firm gently and water dry soil.
    applicability:
      conditions: OMAFRA Ontario home-garden redcurrant guidance; ground-grown nursery plants.
    evidence:
    - source_id: ontario-currant
      relation: supports
      locator: 'Planting: Time, Plants, Planting Distance, Setting Plants; PDF pages 2–3'
    quantity:
      property: within_row_spacing
      unit: m
      min: 1
      max: 1.25
      basis: Ontario redcurrant ground row; depth remains separately stated, not the blackcurrant extra-depth
        rule.
  - id: uk-spacing
    kind: recommendation
    statement: RHS gives bush spacing of 1.2–1.5 m in its growing guide but 1.5–1.8 m in its pruning guide;
      neither is presented here as universally optimal.
    applicability:
      conditions: RHS UK guidance for cultivated redcurrants; ordinary bush unless stated.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Planting
    - source_id: rhs-red-prune
      relation: qualifies
      locator: 'Bushes – initial pruning and training: spacing paragraph'
    quantity:
      property: bush_spacing_growing_guide
      unit: m
      min: 1.2
      max: 1.5
      basis: Growing-guide range; conflicting pruning-guide range retained in statement.
  - id: container
    kind: recommendation
    statement: RHS specifies a container at least 45 cm wide with soil-based peat-free compost such as
      John Innes No.3.
    applicability:
      conditions: RHS UK guidance for cultivated redcurrants; ordinary bush unless stated. Container branch.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_width
      unit: cm
      value: 45
      basis: Width only; depth is not supplied by this passage.
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
---

# Plant a redcurrant bush

Start with nursery-labeled redcurrant stock and a known intended training form. This task covers bushes; obtain a separate support and training plan for cordons, fans or grafted standards. Have a planting tool, water, the nursery instructions and a soil assessment. Choose one regional route before laying out the planting.

For the separately scoped Polish household method, use [bare-root ground planting](plant-redcurrant-polish-ground.md). Do not combine regional depth or initial-pruning instructions.

## Ground route and site decision

<a id="site"></a>
Choose moist, well-drained ground; assess nearby valuable five-needle pines because currants host white pine blister rust.[^ontario-currant]

<a id="ground"></a>
In Ontario, plant dormant nursery stock in workable early-spring soil, 1.0–1.25 m apart. Spread roots, place top roots at least 1 inch below soil, firm gently and water dry soil.[^ontario-currant]

Editorial sequence: obtain local cultivar/site advice before buying where pine disease or winter suitability is uncertain. Retain the original soil mark and do not let roots dry during handling. The source's top-root depth is not an instruction to bury the entire stem to an arbitrary extra depth. Soil-test interpretation and actual amendment labels are prerequisites for nutrient choices; this page supplies no universal fertilizer dose.

After planting, use the [Ontario initial cut](prune-redcurrant.md#ontario-initial) and [ground moisture branch](care-for-redcurrant.md#ground-water). Record stock identity, planting date and later bud growth. Failure to establish requires inspection of moisture, drainage and stock condition rather than repeated planting-depth changes without diagnosis.

## UK layout and partial container route

<a id="uk-spacing"></a>
RHS gives bush spacing of 1.2–1.5 m in its growing guide but 1.5–1.8 m in its pruning guide; neither is presented here as universally optimal.[^rhs-red][^rhs-red-prune]

<a id="container"></a>
RHS specifies a container at least 45 cm wide with soil-based peat-free compost such as John Innes No.3.[^rhs-red]

The spacing difference remains unresolved; choose a nursery-confirmed layout for the cultivar and form rather than average the ranges. Container width alone does not establish suitable depth, drainage arrangement, rootball fit or overwintering protection. Obtain those inputs before selecting a pot or fabric bag. One bush per pot would be an editorial layout, not a tested optimum. No blackcurrant pot-depth value is imported.

[Container maintenance](care-for-redcurrant.md#pot-care) is supported, but complete container setup and renewal remain partial. [Crop navigation](../crops/redcurrant.md).


[^ontario-currant]: [OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^rhs-red]: [RHS Advice Team — How to grow redcurrants](https://www.rhs.org.uk/fruit/redcurrants/grow-your-own).
[^rhs-red-prune]: [RHS Advice Team — Redcurrants and whitecurrants: pruning and training](https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training).
