---
type: Procedure
title: Start Brussels sprouts for a Minnesota fall crop
description: Indoor sowing and transplanting with stage-specific instructions and fertility inputs.
status: draft
sources:
- id: umn-brussels2026
  title: Marissa Schuh and Jill MacKenzie, University of Minnesota Extension — Growing Brussels sprouts
    in home gardens; reviewed 2026
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-brussels-sprouts
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: For Minnesota fall production, sow indoors in June.
    applicability:
      conditions: Minnesota fall-crop guidance, reviewed 2026; cultivar unspecified, outdoor soil route.
    evidence:
    - source_id: umn-brussels2026
      relation: supports
      locator: Starting seeds indoors
  - id: sow
    kind: recommendation
    statement: Press seed ¼–½ inch deep into sterile soilless seedling mix.
    applicability:
      conditions: Minnesota fall-crop guidance, reviewed 2026; cultivar unspecified, outdoor soil route.
    evidence:
    - source_id: umn-brussels2026
      relation: supports
      locator: Starting seeds indoors, step 1
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Indoor seed starting, not transplant depth.
  - id: light
    kind: recommendation
    statement: Provide bright grow lights after emergence.
    applicability:
      conditions: Minnesota fall-crop guidance, reviewed 2026; cultivar unspecified, outdoor soil route.
    evidence:
    - source_id: umn-brussels2026
      relation: supports
      locator: Starting seeds indoors, step 3
  - id: harden
    kind: recommendation
    statement: At four or five true leaves, begin sheltered outdoor exposure and increase sunlight and
      wind exposure gradually over the next week.
    applicability:
      conditions: Minnesota fall-crop guidance, reviewed 2026; cultivar unspecified, outdoor soil route.
    evidence:
    - source_id: umn-brussels2026
      relation: supports
      locator: Starting seeds indoors, steps 5–6
    quantity:
      property: hardening_duration
      unit: week
      value: 1
      basis: Progressive exposure while keeping seedlings watered; true-leaf stage retained in statement.
  - id: place
    kind: recommendation
    statement: Space transplants 18 inches apart, retain their pot soil level, and water them in.
    applicability:
      conditions: Minnesota fall-crop guidance, reviewed 2026; cultivar unspecified, outdoor soil route.
    evidence:
    - source_id: umn-brussels2026
      relation: supports
      locator: Starting seeds indoors, steps 7–8
    quantity:
      property: transplant_spacing
      unit: in
      value: 18
      basis: Plant interval; source passage gives no row width.
  - id: soil
    kind: recommendation
    statement: Use a soil test to guide phosphorus and potassium additions.
    applicability:
      conditions: Minnesota fall-crop guidance, reviewed 2026; cultivar unspecified, outdoor soil route.
    evidence:
    - source_id: umn-brussels2026
      relation: supports
      locator: Preparing the soil
  relations:
  - predicate: applies_to
    target: /crops/brussels-sprouts.md
---

# Start Brussels sprouts for a Minnesota fall crop

Use labeled [Brussels sprout](../crops/brussels-sprouts.md) seed suited to the actual local season. This is Minnesota guidance; Maryland and UK schedules are not substituted. Prepare nursery cells, seedling mix, lighting, irrigation and a final garden site. Record cultivar and whether packet maturity is measured from sowing or transplanting.

## Sow and establish seedlings

<a id="timing"></a>
For Minnesota fall production, sow indoors in June.[^umn-brussels2026]

<a id="sow"></a>
Press seed ¼–½ inch deep into sterile soilless seedling mix.[^umn-brussels2026]

<a id="light"></a>
Provide bright grow lights after emergence.[^umn-brussels2026]

The source includes a starter-fertilizer schedule but does not identify the formulation used. Obtain product-specific seedling directions before treating the nursery plan as complete; no arbitrary product inherits a fractional-strength instruction.

## Harden and transplant

<a id="harden"></a>
At four or five true leaves, begin sheltered outdoor exposure and increase sunlight and wind exposure gradually over the next week.[^umn-brussels2026]

<a id="place"></a>
Space transplants 18 inches apart, retain their pot soil level, and water them in.[^umn-brussels2026]

<a id="soil"></a>
Use a soil test to guide phosphorus and potassium additions.[^umn-brussels2026]

The hardening step must not dry seedlings to wilting: reduce sheltered nursery dependence gradually while checking moisture. Resolve row layout and local soil amendments before planting. RHS describes a deeper transplant placement in a separate UK route; this procedure deliberately retains Minnesota's same-level method.

Record survival and new growth after moving plants. If plants wilt or fail to establish, inspect rootball moisture, heat/wind exposure and visible injury before assuming fertilizer deficiency. Seek local diagnosis for continuing decline. Follow [maintenance and investigation](tend-brussels-sprouts.md), then [physical harvest](harvest-brussels-sprouts.md). Those pages disclose cross-source additions.


[^umn-brussels2026]: [Marissa Schuh and Jill MacKenzie, University of Minnesota Extension — Growing Brussels sprouts in home gardens; reviewed 2026](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-brussels-sprouts).
