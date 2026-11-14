---
type: Procedure
title: Establish culantro from nursery plugs
description: Puerto Rican seedling and field branches, with explicit nursery inputs still to resolve.
status: draft
sources:
- id: upr-recao-2025
  title: 'Gustavo A. Rodríguez — Prácticas agrícolas: manejo del cultivo de recao en Puerto Rico, December
    2025'
  resource: https://www.uprm.edu/sea/wp-content/uploads/sites/351/2025/12/Practicas-agricolas-para-el-manejo-del-cultivo-de-recao-en-PR.pdf
- id: upr-recao-seed
  title: UPRM Agricultural Experiment Station, Semillas Selectas — Recao / Culantro
  resource: https://www.uprm.edu/eeastore/product/recao-culantro/
- id: upr-recao-2001
  title: Luis Reinaldo Santiago Santos — La producción de recao o culantro en Puerto Rico, Publication
    162, December 2001
  resource: https://www.uprm.edu/hortalizasygranosbasicos/wp-content/uploads/sites/330/2025/06/CONJUNTO-RECAO-162-copy.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Select culantro plugs with developed roots and no visible pest or disease symptoms.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-2025
      relation: supports
      locator: Selección y producción de plántulas, printed p. 11
  - id: depth
    kind: recommendation
    statement: The UPRM seed supplier specifies a nursery sowing depth of ⅛ inch.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-seed
      relation: supports
      locator: 'Description: Prof. de siembra'
    quantity:
      property: nursery_sowing_depth
      unit: in
      value: 0.125
      basis: Supplier nursery branch.
  - id: nursery
    kind: recommendation
    statement: The 2025 manual uses 98-cell trays with 10–15 seeds per cell in a peat/coir-based nursery
      medium, under 47–63% shade with mist or micro-sprinkler irrigation.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-2025
      relation: supports
      locator: Selección y producción de plántulas, printed p. 10
    quantity:
      property: seeds_per_cell
      unit: seed/cell
      min: 10
      max: 15
      basis: 98-cell tray, multicrop plug; shade percentage retained in statement.
  - id: spacing
    kind: recommendation
    statement: The 2001 Puerto Rican manual lists 6 inches between rows and 6 inches between planting
      positions as one field transplant layout.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-2001
      relation: supports
      locator: Siembra, printed p. 18 (PDF p. 25)
    quantity:
      property: row_and_position_spacing
      unit: in
      value: 6
      basis: One listed layout for field plugs, not thinning to one seedling per plug.
  - id: transplant-age
    kind: recommendation
    statement: The UPRM seed supplier lists transplanting at 30–45 days and 5–6 inches between plants.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-seed
      relation: supports
      locator: 'Description: Trasplante; Distancia de siembra'
    quantity:
      property: transplant_age
      unit: day
      min: 30
      max: 45
      basis: After nursery sowing; supplier guidance, not a guarantee of readiness.
  relations:
  - predicate: applies_to
    target: /crops/culantro.md
---

# Establish culantro from nursery plugs

Choose labeled Eryngium foetidum seed or buy rooted plugs. Keep origin, seed lot, sowing date and intended harvest purpose. For seed propagation have trays, nursery medium, suitable shade and gentle irrigation. Source tray size is a cell count; cell volume is not established.

<a id="stock"></a>
Select culantro plugs with developed roots and no visible pest or disease symptoms.[^upr-recao-2025]

<a id="depth"></a>
The UPRM seed supplier specifies a nursery sowing depth of ⅛ inch.[^upr-recao-seed]

<a id="nursery"></a>
The 2025 manual uses 98-cell trays with 10–15 seeds per cell in a peat/coir-based nursery medium, under 47–63% shade with mist or micro-sprinkler irrigation.[^upr-recao-2025]

<a id="spacing"></a>
The 2001 Puerto Rican manual lists 6 inches between rows and 6 inches between planting positions as one field transplant layout.[^upr-recao-2001]

<a id="transplant-age"></a>
The UPRM seed supplier lists transplanting at 30–45 days and 5–6 inches between plants.[^upr-recao-seed]

## Complete the selected route

The seed-depth instruction from the UPRM store is combined explicitly with the 2025 tray method; neither constitutes a replicated combined trial. Multiseed cells produce planting clumps. Do not automatically split or thin them to one plant. Keep the medium moist without excess as the older nursery guide advises.[^upr-recao-2001] Exact germination temperature, irrigation frequency and nursery fertilizer product/rate still require a complete local nursery protocol. A purchased plug bypasses those propagation gaps.

Use developed roots and active growth alongside age when selecting transplants. For the field route, use the six-inch square option above; the supplier's five-to-six-inch spacing is a separate description, not an extra thinning instruction. Place the intact plug at its nursery level, firm and water in as disclosed editorial implementation, since the inspected spacing passages do not prescribe insertion depth. Confirm drainage and shade through [care](care-for-culantro.md).

The store favors October–January sowing for germination while also listing tropical year-round zoning.[^upr-recao-seed] That calendar is Puerto Rican guidance, not a planting window for Ontario or Sweden. Container depth/count, bag overwintering and direct outdoor seed density remain incomplete. [Protected production](../guides/culantro-protected-production.md) distinguishes substrate benches from field soil. Inspect subsequent growth; investigate poor emergence by reviewing the actual seed lot, burial, moisture and temperature before changing multiple inputs.

[Crop](../crops/culantro.md) · [Sources](../sources/culantro-research.md).


[^upr-recao-2025]: [Gustavo A. Rodríguez — Prácticas agrícolas: manejo del cultivo de recao en Puerto Rico, December 2025](https://www.uprm.edu/sea/wp-content/uploads/sites/351/2025/12/Practicas-agricolas-para-el-manejo-del-cultivo-de-recao-en-PR.pdf).
[^upr-recao-seed]: [UPRM Agricultural Experiment Station, Semillas Selectas — Recao / Culantro](https://www.uprm.edu/eeastore/product/recao-culantro/).
[^upr-recao-2001]: [Luis Reinaldo Santiago Santos — La producción de recao o culantro en Puerto Rico, Publication 162, December 2001](https://www.uprm.edu/hortalizasygranosbasicos/wp-content/uploads/sites/330/2025/06/CONJUNTO-RECAO-162-copy.pdf).
