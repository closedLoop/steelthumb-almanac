---
type: Procedure
title: Dry buckwheat grain and choose storage conditions
description: Monitor actual grain moisture and preserve differing regional storage recommendations.
status: draft
sources:
- id: pnw-buck
  title: Breslauer, O’Dea, Bramwell and Murphy — Buckwheat Production West of the Cascades, PNW732 (2023)
  resource: https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-4763-sku-PNW732.pdf
- id: mu-buck
  title: Rob Myers, University of Missouri Extension — Growing Buckwheat for Grain or Cover Crop Use,
    G4163
  resource: https://extension.missouri.edu/publications/g4163
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: thin-layer
    kind: recommendation
    statement: Spread grain evenly in thin layers for drying; wet green fragments can create spoilage
      pockets.
    applicability:
      conditions: Common buckwheat grain west of the Cascades; PNW732 guidance, not universal equipment
        or climate settings.
    evidence:
    - source_id: pnw-buck
      relation: supports
      locator: Postharvest Management, page 16
  - id: heat-limit
    kind: recommendation
    statement: PNW732 warns that heating buckwheat above 110 °F during drying can damage it.
    applicability:
      conditions: Common buckwheat grain west of the Cascades; PNW732 guidance, not universal equipment
        or climate settings.
    evidence:
    - source_id: pnw-buck
      relation: supports
      locator: Postharvest Management, page 16
    quantity:
      property: drying_temperature_damage_boundary
      unit: degF
      value: 110
      basis: Grain heating boundary; not an oven recipe or a recommended setpoint.
  - id: measure
    kind: recommendation
    statement: Use a grain-moisture meter with a buckwheat setting to monitor drying.
    applicability:
      conditions: Common buckwheat grain west of the Cascades; PNW732 guidance, not universal equipment
        or climate settings.
    evidence:
    - source_id: pnw-buck
      relation: supports
      locator: Postharvest Management, page 16
  - id: pnw-moisture
    kind: recommendation
    statement: PNW732 specifies seed moisture below 13% for storage.
    applicability:
      conditions: Common buckwheat grain west of the Cascades; PNW732 guidance, not universal equipment
        or climate settings.
    evidence:
    - source_id: pnw-buck
      relation: supports
      locator: Postharvest Management, page 16
    quantity:
      property: storage_moisture_upper_boundary
      unit: '%'
      value: 13
      basis: Strictly below 13%; moisture as fraction of wet mass, not ambient relative humidity.
  - id: mu-moisture
    kind: recommendation
    statement: Missouri guidance gives 13–16% moisture for food-grade grain and suggests below 15% for
      longer storage.
    applicability:
      conditions: Missouri food-grade storage; differs from the PNW guidance.
    evidence:
    - source_id: mu-buck
      relation: supports
      locator: Storage
    quantity:
      property: food_grain_moisture
      unit: '%'
      min: 13
      max: 16
      basis: Source range; below-15% long-storage qualification remains in statement.
  relations:
  - predicate: applies_to
    target: /crops/buckwheat.md
---

# Dry buckwheat grain and choose storage conditions

Entry: threshed food-purpose grain, a clean drying surface or dryer suitable for the batch, a buckwheat-capable moisture meter, temperature monitoring, and access to the machine/processor instructions. An unmeasured assumption that seed feels dry does not complete this task.

<a id="thin-layer"></a>
Spread grain evenly in thin layers for drying; wet green fragments can create spoilage pockets.[^pnw-buck]

<a id="heat-limit"></a>
PNW732 warns that heating buckwheat above 110 °F during drying can damage it.[^pnw-buck]

<a id="measure"></a>
Use a grain-moisture meter with a buckwheat setting to monitor drying.[^pnw-buck]

<a id="pnw-moisture"></a>
PNW732 specifies seed moisture below 13% for storage.[^pnw-buck]

<a id="mu-moisture"></a>
Missouri guidance gives 13–16% moisture for food-grade grain and suggests below 15% for longer storage.[^mu-buck]

## Select an applicable endpoint

The PNW and Missouri storage statements differ; they do not establish an interchangeable global band. For the PNW route use its endpoint and equipment guidance. For a contracted food lot obtain the processor’s moisture and quality requirements before drying; do not average the ranges or blindly dry far below the chosen target. The sources warn about quality as well as deterioration, and this collection has not resolved every storage-duration or processing tradeoff.

Editorial work sequence: remove obvious coarse debris, spread the batch, monitor temperature and take representative moisture readings using the meter's calibration and temperature-correction instructions. Keep damp material separate until the applicable endpoint is measured. If conditions cannot dry the batch or it heats, clumps, smells abnormal or shows mould, obtain grain-handling assessment rather than treating further drying as proof of food safety.

Use clean, rodent-proof drying and storage vessels.[^pnw-buck] Record moisture readings and storage conditions and recheck for moisture change and deterioration; no fixed shelf life is promised. Exact fan capacity, layer thickness, drying duration and a household dehulling method remain equipment/local inputs or research gaps. This procedure does not validate a sealed-container strategy in every climate.

[Harvest](harvest-buckwheat.md) · [Mill flour](mill-buckwheat-flour.md) · [Food-processing distinction](../guides/buckwheat-grain-and-regions.md#processing) · [Crop](../crops/buckwheat.md).


[^pnw-buck]: [Breslauer, O’Dea, Bramwell and Murphy — Buckwheat Production West of the Cascades, PNW732 (2023)](https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-4763-sku-PNW732.pdf).
[^mu-buck]: [Rob Myers, University of Missouri Extension — Growing Buckwheat for Grain or Cover Crop Use, G4163](https://extension.missouri.edu/publications/g4163).
