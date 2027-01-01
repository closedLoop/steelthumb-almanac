---
type: Procedure
title: Harvest and thresh common buckwheat
description: Judge seed maturity and shattering, cut, and separate grain from plants.
status: draft
sources:
- id: ontario-buck
  title: 'OMAFRA — Specialty Cropportunities: Buckwheat'
  resource: https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/buck.html
- id: poland-buck
  title: Teresa Giel, Śląski Ośrodek Doradztwa Rolniczego — Uprawa gryki
  resource: https://www.gov.pl/attachment/542a2edf-e6a6-4aa7-b0ca-1416f8a46a4d
- id: pnw-buck
  title: Breslauer, O’Dea, Bramwell and Murphy — Buckwheat Production West of the Cascades, PNW732 (2023)
  resource: https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-4763-sku-PNW732.pdf
- id: matsumoto-buck2024
  title: Matsumoto Agricultural and Rural Support Center — 夏まき そば栽培のポイント (Summer-sown buckwheat cultivation
    points), 19 July 2024
  resource: https://www.pref.nagano.lg.jp/matuchi/nosei-aec/kannai/documents/r6soba.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ontario-swath
    kind: recommendation
    statement: Ontario recommends swathing at 75% mature seed, in dew or damp conditions to reduce shattering.
    applicability:
      conditions: Ontario common buckwheat for grain; field guidance adapted explicitly where used in
        a garden plot.
    evidence:
    - source_id: ontario-buck
      relation: supports
      locator: Additional Harvest Notes
    quantity:
      property: mature_seed_fraction_at_swathing
      unit: '%'
      value: 75
      basis: Field swathing readiness; not an all-seed maturity requirement.
  - id: polish-harvest
    kind: recommendation
    statement: The Polish guide begins harvest when 60–70% of the seed is brown.
    applicability:
      conditions: Polish harvest guidance; operation context differs from the Ontario swathing cue.
    evidence:
    - source_id: poland-buck
      relation: supports
      locator: Zbiór, PDF page 4
    quantity:
      property: brown_seed_fraction_at_harvest
      unit: '%'
      min: 60
      max: 70
      basis: Do not average with other regional cues.
  - id: hand-cut
    kind: recommendation
    statement: For small harvests, PNW732 describes cutting with a hand scythe, bundling and drying sheaves,
      then using a stationary thresher.
    applicability:
      conditions: Common buckwheat grain west of the Cascades; PNW732 guidance, not universal equipment
        or climate settings.
    evidence:
    - source_id: pnw-buck
      relation: supports
      locator: Harvest, page 15
  - id: matsumoto-combine
    kind: recommendation
    statement: Matsumoto’s bulletin uses approximately 80% blackened seed as the cue for combine harvest.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 2, section 8 適期収穫
    quantity:
      property: blackened_seed_fraction_at_combine_harvest
      value: 80
      unit: '%'
      basis: Approximate combine-harvest cue; not swathing or hand cutting.
  relations:
  - predicate: applies_to
    target: /crops/buckwheat.md
---

# Harvest and thresh common buckwheat

Before cutting, arrange a dry curing area, a method to contain shed seed, a compatible thresher and the [drying setup](dry-buckwheat-grain.md). Retain cultivar/lot identity. Keep food-purpose harvest separate from cover-crop termination.

<a id="ontario-swath"></a>
Ontario recommends swathing at 75% mature seed, in dew or damp conditions to reduce shattering.[^ontario-buck]

<a id="polish-harvest"></a>
The Polish guide begins harvest when 60–70% of the seed is brown.[^poland-buck]

<a id="hand-cut"></a>
For small harvests, PNW732 describes cutting with a hand scythe, bundling and drying sheaves, then using a stationary thresher.[^pnw-buck]

<a id="matsumoto-combine"></a>Matsumoto’s bulletin uses approximately 80% blackened seed as the cue for combine harvest.[^matsumoto-buck2024]

Keep the [Matsumoto summer-sown branch](sow-buckwheat-matsumoto.md) distinct: its combine cue is not a substitute for Ontario swathing or Polish harvesting. It does not specify settings for a particular combine.

For a garden-scale attempt, applying a regional swathing maturity cue to hand-cut sheaves is an explicit editorial adaptation. Inspect seed across multiple plants rather than relying on the oldest seed head. Select the local operation and weather window; preserve the chosen cue in the record. The sources do not give one universally best percentage.

Cut and dry the sheaves, then thresh with the actual machine's instructions and settings. Check separated grain for breakage and unthreshed material and adjust using that equipment's manual. A stationary thresher is an entry requirement for the documented small-harvest route; a complete equipment-free hand-threshing recipe has not been established here. Access to shared equipment can be assessed before planting.

Record cut date, maturity, weather, shedding before/after handling and cleaned grain mass separately from whole-plant mass. Stop calling threshing complete food preparation: hull removal and further processing are separate. Follow [drying and storage decisions](dry-buckwheat-grain.md) promptly. [Crop](../crops/buckwheat.md) · [Processing boundary](../guides/buckwheat-grain-and-regions.md#processing).


[^ontario-buck]: [OMAFRA — Specialty Cropportunities: Buckwheat](https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/buck.html).
[^poland-buck]: [Teresa Giel, Śląski Ośrodek Doradztwa Rolniczego — Uprawa gryki](https://www.gov.pl/attachment/542a2edf-e6a6-4aa7-b0ca-1416f8a46a4d).
[^pnw-buck]: [Breslauer, O’Dea, Bramwell and Murphy — Buckwheat Production West of the Cascades, PNW732 (2023)](https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-4763-sku-PNW732.pdf).

[^matsumoto-buck2024]: [Matsumoto Agricultural and Rural Support Center — 夏まき そば栽培のポイント (Summer-sown buckwheat cultivation points), 19 July 2024](https://www.pref.nagano.lg.jp/matuchi/nosei-aec/kannai/documents/r6soba.pdf).
