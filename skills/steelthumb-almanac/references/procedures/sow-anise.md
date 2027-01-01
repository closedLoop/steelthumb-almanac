---
type: Procedure
title: Direct sow anise
description: Select a local season and retain supplier depth and thinning settings.
status: draft
sources:
- id: rhs-anise
  title: RHS — Pimpinella anisum plant profile; date unspecified
  resource: https://www.rhs.org.uk/plants/73715/pimpinella-anisum/details
- id: johnnys-anise
  title: 'Johnny’s Selected Seeds — Anise: Key Growing Information; date unspecified'
  resource: https://www.johnnyseeds.com/growers-library/herbs/anise/anise-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: RHS advises direct sowing after frost risk; Johnny’s describes early-spring direct sowing.
    applicability:
      conditions: RHS UK gardening advice compared with the separately cited supplier route.
    evidence:
    - source_id: rhs-anise
      relation: supports
      locator: Propagation
    - source_id: johnnys-anise
      relation: supports
      locator: 'SOWING, Direct seed: early spring'
  - id: sow
    kind: recommendation
    statement: Johnny’s recommends fresh seed, sown 1/4 inch deep at one to two seeds per inch.
    applicability:
      conditions: Johnny’s anise direct-seeding instructions; supplier route, no named cultivar or trial
        location specified.
    evidence:
    - source_id: johnnys-anise
      relation: supports
      locator: SOWING, Direct seed
    quantity:
      property: sowing_depth
      unit: inch
      value: 0.25
      basis: Supplier direct-sowing depth, not pot depth.
  - id: thin
    kind: recommendation
    statement: At a seedling height of 3 inches, thin to 6 inches between plants in rows 18 inches apart.
    applicability:
      conditions: Johnny’s anise direct-seeding instructions; supplier route, no named cultivar or trial
        location specified.
    evidence:
    - source_id: johnnys-anise
      relation: supports
      locator: SOWING, Direct seed
    quantity:
      property: final_plant_spacing
      unit: inch
      value: 6
      basis: Between plants after thinning; row spacing and thinning stage retained in statement.
  - id: emergence
    kind: recommendation
    statement: Johnny’s gives 6–14 days for germination at 70°F (21°C).
    applicability:
      conditions: Johnny’s anise direct-seeding instructions; supplier route, no named cultivar or trial
        location specified.
    evidence:
    - source_id: johnnys-anise
      relation: supports
      locator: DAYS TO GERMINATION
    quantity:
      property: germination_interval
      unit: days
      min: 6
      max: 14
      basis: Supplier interval at stated temperature; not a guarantee in cooler field soil.
  relations:
  - predicate: applies_to
    target: /crops/anise.md
---

# Direct sow anise

Start with labeled [anise](../crops/anise.md) seed and a prepared site meeting the [care requirements](tend-anise.md). Keep lot age and germination information. Resolve local frost risk and available ripening season before sowing; early spring is not a globally transferable date.

<a id="season"></a>
RHS advises direct sowing after frost risk; Johnny’s describes early-spring direct sowing.[^rhs-anise]

<a id="sow"></a>
Johnny’s recommends fresh seed, sown 1/4 inch deep at one to two seeds per inch.[^johnnys-anise]

<a id="thin"></a>
At a seedling height of 3 inches, thin to 6 inches between plants in rows 18 inches apart.[^johnnys-anise]

<a id="emergence"></a>
Johnny’s gives 6–14 days for germination at 70°F (21°C).[^johnnys-anise]

Editorial execution: mark rows, distribute and cover the seed to the selected depth, and settle the seedbed gently. Check surface moisture through emergence; an irrigation amount and frequency are not established here. Thin at the stated stage and record actual establishment. If seedlings fail, compare lot viability, depth, soil temperature, crusting and wet/dry patches before resowing.

RHS favours in-place sowing because root disturbance is poorly tolerated; its individual-pot under-glass alternative for short seasons allows for transplant losses. That alternative needs a separate nursery protocol before use.[^rhs-anise] The present task is direct sowing. UF/IFAS HS541 uses a different sowing depth; see [source notes](../sources/anise-research.md) rather than averaging depths.

Continue [care](tend-anise.md) and plan [harvest](harvest-anise.md). Pot dimensions, medium and feeding are unresolved.


[^rhs-anise]: [RHS — Pimpinella anisum plant profile; date unspecified](https://www.rhs.org.uk/plants/73715/pimpinella-anisum/details).
[^johnnys-anise]: [Johnny’s Selected Seeds — Anise: Key Growing Information; date unspecified](https://www.johnnyseeds.com/growers-library/herbs/anise/anise-key-growing-information.html).

For a separate commercial-field branch, see [Upper Austrian establishment planning](../guides/anise-upper-austria-establishment.md). Retain its seed-count and established-stand distinction; its density is not this supplier’s thinning layout.
