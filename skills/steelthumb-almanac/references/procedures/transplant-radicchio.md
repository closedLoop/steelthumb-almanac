---
type: Procedure
title: Raise and transplant radicchio
description: Supplier nursery and shallow field planting with disclosed RHS watering transfer.
status: draft
sources:
- id: johnny-radicchio
  title: Johnny’s Selected Seeds — Radicchio Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/radicchio-key-growing-information.html
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery
    kind: recommendation
    statement: Start flats 3–4 weeks before planting out, at 4 seeds per inch, barely covered with fine
      vermiculite.
    applicability:
      conditions: Johnny’s North American radicchio guidance; flat-sown seedlings for heading radicchio,
        locally suitable cultivar and planting date.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: nursery_lead_time
      unit: week
      min: 3
      max: 4
      basis: Before outdoor planting; linear sowing density 4 seeds/in.
  - id: shade
    kind: recommendation
    statement: Shade warm sunny flats as needed to keep the soil surface below 75°F until germination.
    applicability:
      conditions: Johnny’s North American radicchio guidance; flat-sown seedlings for heading radicchio,
        locally suitable cultivar and planting date.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: soil_surface_upper_threshold
      unit: degF
      value: 75
      basis: Below threshold until germination; not a settled optimum.
  - id: prick
    kind: recommendation
    statement: About two weeks later, move flat-sown seedlings 1–2 inches apart into flats, pots or cells.
    applicability:
      conditions: Johnny’s North American radicchio guidance; flat-sown seedlings for heading radicchio,
        locally suitable cultivar and planting date.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: nursery_spacing
      unit: in
      min: 1
      max: 2
      basis: Potting on after about two weeks; not field spacing.
  - id: harden
    kind: recommendation
    statement: Harden by reducing water and temperature for 2–3 days before planting outside.
    applicability:
      conditions: Johnny’s North American radicchio guidance; flat-sown seedlings for heading radicchio,
        locally suitable cultivar and planting date.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: hardening_duration
      unit: day
      min: 2
      max: 3
      basis: Exact reduced temperature and irrigation volume unspecified.
  - id: layout
    kind: recommendation
    statement: Plant 8 inches apart within rows, with rows 18 inches apart.
    applicability:
      conditions: Johnny’s North American radicchio guidance; flat-sown seedlings for heading radicchio,
        locally suitable cultivar and planting date.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: within_row_spacing
      unit: in
      value: 8
      basis: Transplant route; rows 18 inches apart.
  - id: depth
    kind: recommendation
    statement: Plant shallowly with the plant base slightly above the soil surface.
    applicability:
      conditions: Johnny’s North American radicchio guidance; flat-sown seedlings for heading radicchio,
        locally suitable cultivar and planting date.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: TRANSPLANTING
  - id: water-in
    kind: recommendation
    statement: Water thoroughly before and after planting.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Planting
  relations:
  - predicate: applies_to
    target: /crops/radicchio.md
---

# Raise and transplant radicchio

Choose a season-suited variety and local planting date before counting back to sowing. Have seed-starting medium, flats, fine vermiculite, water, temperature measurement and containers for potting on. Prepare the field using the maintained [site guidance](sow-radicchio.md#site). The nursery and layout below are Johnny’s route; watering-in is a disclosed addition from RHS UK advice. This combination has not been field tested here.

<a id="nursery"></a>
Start flats 3–4 weeks before planting out, at 4 seeds per inch, barely covered with fine vermiculite.[^johnny-radicchio]

<a id="shade"></a>
Shade warm sunny flats as needed to keep the soil surface below 75°F until germination.[^johnny-radicchio]

<a id="prick"></a>
About two weeks later, move flat-sown seedlings 1–2 inches apart into flats, pots or cells.[^johnny-radicchio]

<a id="harden"></a>
Harden by reducing water and temperature for 2–3 days before planting outside.[^johnny-radicchio]

<a id="layout"></a>
Plant 8 inches apart within rows, with rows 18 inches apart.[^johnny-radicchio]

<a id="depth"></a>
Plant shallowly with the plant base slightly above the soil surface.[^johnny-radicchio]

<a id="water-in"></a>
Water thoroughly before and after planting.[^rhs-chicory]

## Observe establishment

Record emergence, seedling condition at potting on, hardening conditions and field planting date. The source does not specify nursery light intensity, medium fertility or numeric irrigation doses; use the actual medium/product instructions. If emergence is poor, consult the unresolved [germination-temperature evidence](care-for-radicchio.md#temperature-disagreement). For post-planting wilt, compare root-zone moisture and visible basal damage before changing irrigation; persistent collapse needs local diagnosis.

Continue [care](care-for-radicchio.md) and [harvest](harvest-radicchio.md). The source’s hardiness statement is not used to promise survival in any particular winter. Outdoor soil placement does not specify an aquaponic net-pot or hydroponic channel height.

[Crop hub](../crops/radicchio.md).


[^johnny-radicchio]: [Johnny’s Selected Seeds — Radicchio Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/radicchio-key-growing-information.html).
[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).
