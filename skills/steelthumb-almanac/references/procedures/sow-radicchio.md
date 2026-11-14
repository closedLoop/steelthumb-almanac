---
type: Procedure
title: Sow heading radicchio
description: UK direct-sowing route with partial container geometry.
status: draft
sources:
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose sun or summer partial shade and prepare weed-free soil with compost or well-rotted
      manure.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Preparing The Ground
  - id: season
    kind: recommendation
    statement: Sow non-forcing chicory outdoors in June–July in the UK.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Sowing — When to sow
  - id: depth
    kind: recommendation
    statement: Sow 1 cm deep in rows 30 cm apart.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: UK outdoor route; rows 30 cm apart.
  - id: thin
    kind: recommendation
    statement: Thin heading non-forcing plants to 30 cm apart.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: final_plant_spacing
      unit: cm
      value: 30
      basis: Heading non-forcing branch, not baby leaves.
  - id: container
    kind: recommendation
    statement: Use a container at least 30 cm wide with peat-free multipurpose compost.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Sowing outdoors, container paragraph
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Width only; source does not supply numeric depth.
  relations:
  - predicate: applies_to
    target: /crops/radicchio.md
---

# Sow heading radicchio

Select seed for heading radicchio and the intended season. Have prepared soil, seed, water and row markers. This route uses RHS metric settings; its approximate imperial equivalents are not additional precise specifications.

<a id="site"></a>
Choose sun or summer partial shade and prepare weed-free soil with compost or well-rotted manure.[^rhs-chicory]

<a id="season"></a>
Sow non-forcing chicory outdoors in June–July in the UK.[^rhs-chicory]

<a id="depth"></a>
Sow 1 cm deep in rows 30 cm apart.[^rhs-chicory]

<a id="thin"></a>
Thin heading non-forcing plants to 30 cm apart.[^rhs-chicory]

<a id="container"></a>
Use a container at least 30 cm wide with peat-free multipurpose compost.[^rhs-chicory]

## Follow up

Editorial observation sequence: record sowing date, variety, moisture, emergence and thinning. Inspect missing patches for dryness and visible feeding damage before assuming failed seed. Use the [care reference](care-for-radicchio.md) for the germination-temperature disagreement and moisture checks. Continue to [harvest](harvest-radicchio.md) when heads meet the stated quality cue.

The pot instruction supports width and medium only. Choose final layout using the variety’s packet and established plant spacing; numeric depth and a tested plant count remain missing, so this is not a complete bag-selection recipe. Container feeding requires an actual product label. For a nursery route use [transplanting](transplant-radicchio.md), whose source and spacing differ; do not average the two layouts.

[Crop hub](../crops/radicchio.md).


[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).
