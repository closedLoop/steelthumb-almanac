---
type: Procedure
title: Plant common buckwheat for grain
description: Select a grain purpose, regional season and complete field layout before sowing.
status: draft
sources:
- id: mu-buck
  title: Rob Myers, University of Missouri Extension — Growing Buckwheat for Grain or Cover Crop Use,
    G4163
  resource: https://extension.missouri.edu/publications/g4163
- id: ontario-buck
  title: 'OMAFRA — Specialty Cropportunities: Buckwheat'
  resource: https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/buck.html
- id: poland-buck
  title: Teresa Giel, Śląski Ośrodek Doradztwa Rolniczego — Uprawa gryki
  resource: https://www.gov.pl/attachment/542a2edf-e6a6-4aa7-b0ca-1416f8a46a4d
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: For grain sales, settle buyer and cultivar requirements before selecting seed.
    applicability:
      conditions: Grain-purpose buckwheat; current buyer requirements must be obtained.
    evidence:
    - source_id: mu-buck
      relation: supports
      locator: Varieties; Markets and economics
  - id: season
    kind: recommendation
    statement: Ontario guidance sows after spring frost risk or in midsummer, avoiding hot flowering conditions
      and frost during the grain-production window.
    applicability:
      conditions: Ontario common buckwheat for grain; field guidance adapted explicitly where used in
        a garden plot.
    evidence:
    - source_id: ontario-buck
      relation: supports
      locator: Field Seeding Date; Temperature sensitivity
  - id: seedbed
    kind: recommendation
    statement: Begin with a weed-free field and light- to medium-textured soil in the Ontario route.
    applicability:
      conditions: Ontario common buckwheat for grain; field guidance adapted explicitly where used in
        a garden plot.
    evidence:
    - source_id: ontario-buck
      relation: supports
      locator: Soil type; Special requirements for growth habit
  - id: sow
    kind: recommendation
    statement: Ontario specifies 50–65 kg/ha seed, 4–6 cm deep, with rows 17–19 cm apart.
    applicability:
      conditions: Ontario common buckwheat for grain; field guidance adapted explicitly where used in
        a garden plot.
    evidence:
    - source_id: ontario-buck
      relation: supports
      locator: Propagation method; Between row spacing
    quantity:
      property: seed_mass_rate
      unit: kg/ha
      min: 50
      max: 65
      basis: Grain establishment; seed size and lot germination affect actual stand.
  - id: polish-layout
    kind: recommendation
    statement: The Polish guide uses 13–15 cm rows, with seed 2–3 cm deep in better, moister soils or
      4–5 cm in poorer, drier soils.
    applicability:
      conditions: Polish common buckwheat field guidance; alternative layout, not mixed with Ontario depth.
    evidence:
    - source_id: poland-buck
      relation: supports
      locator: Siew, PDF page 2
    quantity:
      property: row_spacing
      unit: cm
      min: 13
      max: 15
      basis: Depth changes with soil condition; retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/buckwheat.md
---

# Plant common buckwheat for grain

Have identified common-buckwheat planting seed, lot/germination information, a prepared site, local frost history, and access to harvesting, threshing and drying equipment. Read the [processing decisions](../guides/buckwheat-grain-and-regions.md#processing) before allocating a staple plot. The route ends in grain for processing, not a ready-to-eat crop.

<a id="material"></a>
For grain sales, settle buyer and cultivar requirements before selecting seed.[^mu-buck]

<a id="season"></a>
Ontario guidance sows after spring frost risk or in midsummer, avoiding hot flowering conditions and frost during the grain-production window.[^ontario-buck]

<a id="seedbed"></a>
Begin with a weed-free field and light- to medium-textured soil in the Ontario route.[^ontario-buck]

<a id="sow"></a>
Ontario specifies 50–65 kg/ha seed, 4–6 cm deep, with rows 17–19 cm apart.[^ontario-buck]

<a id="polish-layout"></a>
The Polish guide uses 13–15 cm rows, with seed 2–3 cm deep in better, moister soils or 4–5 cm in poorer, drier soils.[^poland-buck]

For a measured small plot, the Ontario mass rate converts arithmetically to 5–6.5 g/m² (1 ha = 10,000 m²). This is a scale conversion, not a tested hand-broadcast rate or a plants-per-pot count. Weigh the lot, mark the selected rows and keep the route's depth. Hand placement in rows is an editorial adaptation of field sowing. Do not substitute a cover-crop broadcast rate without evidence for that operation.

Editorial establishment check: record emergence and gaps. Compare failed positions with depth, crusting, wet spots and the seed-lot germination result before resowing. Avoid diagnosing every gap as low fertility. Obtain local advice if repeated failure remains unexplained. Continue with [care](care-for-buckwheat.md).

No optimal greenhouse or pot geometry, seedling transplant procedure, light-hour target or universal emergence interval is supplied. For the Japanese regional alternative see [summer sowing in Matsumoto](sow-buckwheat-matsumoto.md). Consult local cultivar guidance before moving these seasonal and soil settings to a new climate. [Crop](../crops/buckwheat.md).


[^mu-buck]: [Rob Myers, University of Missouri Extension — Growing Buckwheat for Grain or Cover Crop Use, G4163](https://extension.missouri.edu/publications/g4163).
[^ontario-buck]: [OMAFRA — Specialty Cropportunities: Buckwheat](https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/buck.html).
[^poland-buck]: [Teresa Giel, Śląski Ośrodek Doradztwa Rolniczego — Uprawa gryki](https://www.gov.pl/attachment/542a2edf-e6a6-4aa7-b0ca-1416f8a46a4d).
